"""Bước 1: render cảnh 3D.  python render.py <tệp cảnh .py> <thư mục render> <mẫu> [nơi hoặc sprite ...]

Chạy bằng Python có gói bpy. Tệp cảnh khai NOI, và nếu cần thì PHOI, MAY, SPRITE. Mẫu: assets/canh_mau.py.
Nháp 8 đến 10 mẫu để soát bố cục, bản đẹp 64 mẫu. Số luồng đặt bằng biến LUONG, mặc định 4.
"""
import importlib.util, json, math, os, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy, do_nghe as D


def ve(s, f, m): s.cycles.samples = m; s.render.threads_mode = "FIXED"; s.render.threads = int(os.environ.get("LUONG", 4)); s.render.filepath = str(f); bpy.ops.render.render(write_still=True)
def don(): [d.clear() for d in (D.MAN, D.LED, D._VL)]; D.R.seed(7)


def main():
    tep, ra, mau_ = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), int(sys.argv[3]); ra.mkdir(parents=True, exist_ok=True); sys.path.insert(0, str(tep.parent))
    sp = importlib.util.spec_from_file_location("canh", tep); C = importlib.util.module_from_spec(sp); sp.loader.exec_module(C)
    NOI, PHOI, MAY, SPRITE = C.NOI, getattr(C, "PHOI", {}), getattr(C, "MAY", {}), getattr(C, "SPRITE", {}); f = lambda x, y, z: (320+x*D.PX*D.XA/(D.XA+y), 180-(z-D.CAO)*D.PX*D.XA/(D.XA+y))
    for ten in sys.argv[4:] or [*NOI, *SPRITE]:
        t = time.time(); don()
        if ten in SPRITE:                                        # quay vật quanh trục đứng, mỗi hướng một khung nền trong
            q = SPRITE[ten]; may = MAY[q["may"]]; (ra/ten).mkdir(exist_ok=True)
            for k in range(q["huong"]):
                don(); s = D.moi(); may.dat(); q["den"](); s.render.film_transparent = True; g = bpy.data.objects.new("g", None); s.collection.objects.link(g)
                for o in q["vat"](): o.parent = g
                g.location = may.tam; g.rotation_euler = (0, 0, k*math.tau/q["huong"]); s.render.image_settings.color_mode = "RGBA"; ve(s, ra/ten/f"{k:02}.png", max(16, mau_//2))
            (ra/ten/"sprite.json").write_text(json.dumps(dict(huong=q["huong"], o=q["o"], day=may.day)))
        else:
            s = NOI[ten]()
            if ten in MAY: MAY[ten].dat()
            s.view_settings.exposure = PHOI.get(ten, 0.); s.render.image_settings.color_mode = "RGB"; ve(s, ra/f"{ten}.png", mau_)
            (ra/f"{ten}.json").write_text(json.dumps(dict(man=[[*f(x-w/2, y, z+h/2), *f(x+w/2, y, z-h/2), k] for x, y, z, w, h, k in D.MAN], led=[[*f(x, y, z), c] for x, y, z, c in D.LED], may=MAY[ten].json() if ten in MAY else None))); D.phu(s, str(ra), ten)
        print("OK", ten, round(time.time()-t), "s", flush=True)


if __name__ == "__main__": main()
