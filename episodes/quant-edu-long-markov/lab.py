"""HMM Gauss hai trạng thái, NumPy. Đơn vị r là điểm % lợi suất mở–đóng.
Mảng quan sát [chuỗi, phiên], xác suất [chuỗi, phiên, trạng thái].
"""
import csv
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent
N, WARM, STEP, RUNS, ITER = 200, 80, 20, 128, 6
CUT = 0.5
P = np.array([[.94, .06], [.10, .90]])
MU = np.array([.12, -.20])
SD = np.array([.55, 2.20])


def simulate(seed):
    rng = np.random.default_rng(seed)
    z = np.empty(N, dtype=int)
    z[0] = rng.integers(2)
    for i in range(1, N):
        z[i] = int(rng.random() >= P[z[i-1], 0])
    return rng.normal(MU[z], SD[z]), z


def likelihood(x, theta):
    _, m, s = theta
    return np.maximum(np.exp(-.5*((x[:, :, None]-m[:, None])/s[:, None])**2)
                      / (np.sqrt(2*np.pi)*s[:, None]), 1e-200)


def forward(L, A):
    # Xác suất đầu .5/.5, chuẩn hóa theo từng chuỗi tại từng bước.
    f = np.empty_like(L)
    for t in range(L.shape[1]):
        pred = .5 if t == 0 else np.einsum('bi,bij->bj', f[:, t-1], A)
        w = pred * L[:, t]
        f[:, t] = w / w.sum(1, keepdims=True)
    return f


def backward(L, A):
    b = np.ones_like(L)
    for t in range(L.shape[1]-2, -1, -1):
        w = np.einsum('bij,bj->bi', A, L[:, t+1]*b[:, t+1])
        b[:, t] = w / w.sum(1, keepdims=True)
    return b


def infer(x, theta):
    L = likelihood(x, theta)
    f, b = forward(L, theta[0]), backward(L, theta[0])
    g = f*b
    return f, g/g.sum(2, keepdims=True), L, b


def viterbi(x, theta):
    emit, trans = np.log(likelihood(x, theta)), np.log(theta[0])
    score = emit[:, 0] - np.log(2)
    path = np.empty(x.shape, dtype=int)
    prev = np.empty(emit.shape, dtype=int)
    for t in range(1, x.shape[1]):
        u = score[:, :, None] + trans
        prev[:, t] = u.argmax(1)
        score = u.max(1) + emit[:, t]
    path[:, -1] = score.argmax(1)
    for t in range(x.shape[1]-1, 0, -1):
        path[:, t-1] = prev[np.arange(len(x)), t, path[:, t]]
    return path


def fit(x):
    """Baum–Welch, cố định xác suất đầu, chặn phương sai và chuyển tiếp suy biến."""
    A = np.tile([[.9, .1], [.1, .9]], (len(x), 1, 1))
    m = np.zeros((len(x), 2))
    s = np.tile([.6, 2.], (len(x), 1))
    for _ in range(ITER):
        f, g, L, b = infer(x, (A, m, s))
        xi = f[:, :-1, :, None]*A[:, None]*(L[:, 1:]*b[:, 1:])[:, :, None, :]
        xi /= xi.sum((2, 3), keepdims=True)
        A = xi.sum(1).clip(min=1e-6)
        A /= A.sum(2, keepdims=True)
        w = g / g.sum(1, keepdims=True)
        m = (w*x[:, :, None]).sum(1)
        s = np.sqrt((w*(x[:, :, None]-m[:, None])**2).sum(1)).clip(min=.10)
    # Đổi cả hai trục chuyển tiếp khi đổi mã. Nhãn yên theo SD trên tập fit.
    idx = s.argsort(1)
    j = np.arange(len(x))
    A = A[j[:, None, None], idx[:, :, None], idx[:, None, :]]
    return A, m[j[:, None], idx], s[j[:, None], idx]


def walk(x):
    # stop là số phiên đã có khi fit. Dùng tín hiệu cuối phiên stop cho phiên stop+1.
    prob = np.full_like(x, np.nan)
    models = {}
    for stop in range(WARM, x.shape[1], STEP):
        end = min(stop+STEP, x.shape[1])
        th = fit(x[:, :stop])
        models[stop] = th
        f = forward(likelihood(x[:, :end-1], th), th[0])
        prob[:, stop-1:end-1] = f[:, stop-1:end-1, 0]
    return prob, models


def pnl(prob, x):
    # Một đơn vị vốn danh nghĩa cố định, trước phí, không lãi kép.
    signal = prob[:, WARM-1:-1] > CUT
    daily = signal*x[:, WARM:]
    assert daily.shape == x[:, WARM:].shape
    return daily


def write_csv(name, header, rows):
    with (ROOT/name).open('w', encoding='utf-8', newline='') as h:
        w = csv.writer(h)
        w.writerow(header.split())
        w.writerows(rows)


def one(theta, i=0):
    return tuple(v[i:i+1] for v in theta)


def main():
    x, z = simulate(0)
    yf = x[None, :]
    th = fit(yf[:, :WARM])
    f, g, *_ = infer(yf, th)
    v = viterbi(yf, th)
    # Thử cú sốc -5% ở phiên sau. Lấy lần đầu đổi phía với biên rõ.
    for j in range(WARM, N):
        alt = yf.copy()
        alt[0, j] = -5.
        ff, gg, *_ = infer(alt, th)
        if g[0,j-1,0] > .60 and gg[0,j-1,0] < .40:
            break
    else:
        raise AssertionError("Không có điểm minh họa")
    vv = viterbi(alt, th)
    assert np.array_equal(f[:, :j], ff[:, :j])
    assert np.allclose(f[:, -1], g[:, -1])
    assert np.array_equal(np.flatnonzero(yf != alt), [j])
    assert np.max(abs(g[:, :j]-gg[:, :j])) > .2
    # Chỉ thay tham số, vẫn cùng phép lọc.
    a, b = fit(yf), fit(alt)
    fa = forward(likelihood(yf,a),a[0])
    fb = forward(likelihood(alt,b),b[0])
    assert not np.allclose(fa[:, :j],fb[:, :j])
    # Đường hợp lệ không dùng tương lai ngay cả khi có tái ước lượng.
    wf, _ = walk(yf)
    wa, _ = walk(alt)
    assert np.array_equal(wf[:, :j],wa[:, :j],equal_nan=True)
    write_csv('quan-sat.csv','day return_pct edited_pct hidden_sim',
              ((i+1,round(x[i],9),round(alt[0,i],9),z[i]) for i in range(N)))
    write_csv('trang-thai.csv','day filter filter_edit smooth smooth_edit viterbi viterbi_edit full_filter full_filter_edit',
              ((t+1,*(round(float(a[0,t,0]),10) for a in (f,ff,g,gg)),
                v[0,t],vv[0,t],round(fa[0,t,0],10),round(fb[0,t,0],10)) for t in range(N)))
    return dict(day=j, tomorrow=j+1, original=float(x[j]), edit=float(alt[0,j]),
                filtered=float(f[0,j-1,0]), smooth=float(g[0,j-1,0]),
                changed=float(gg[0,j-1,0]), path=int(v[0,j-1]), path_edit=int(vv[0,j-1]),
                refit_delta=float(abs(fa[0,j-1,0]-fb[0,j-1,0])),
                transition=th[0][0].tolist(), mu=th[1][0].tolist(), sd=th[2][0].tolist())


if __name__ == '__main__':
    print(main())
