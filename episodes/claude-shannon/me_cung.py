"""Mê cung Theseus 5x5: lối đi, vách, đường chạy hai lượt và phép chiếu lên khung hình. Dùng chung cho Blender và phim."""
import math

N = 5
DUNG = [(0, 0), (1, 0), (1, 1), (1, 2), (2, 2), (2, 1), (3, 1), (3, 2), (3, 3), (4, 3), (4, 4)]      # đường đúng tới đích
NGO_CUT = [(1, 1), (0, 1), (0, 2)]
PHU = [[(1, 2), (1, 3), (0, 3), (0, 4), (1, 4)], [(2, 0), (3, 0), (4, 0), (4, 1), (4, 2)], [(3, 0), (3, 1)], [(2, 2), (2, 3), (2, 4), (3, 4)]]
MO = {frozenset(e) for L in (DUNG, NGO_CUT, *PHU) for e in zip(L, L[1:])}
LUOT1A = DUNG[:3]+NGO_CUT[1:]; LUOT1B = NGO_CUT[::-1]+DUNG[3:]; LUOT2 = DUNG
PITCH, XA, TAM, PXM = math.radians(54), 26., (0., 2.35, 0.), 64.      # góc nhìn xuống, khoảng cách, tâm nhìn, pixel mỗi ô


def vach():
    """[(x, y, dọc?)] các tấm vách trong, đặt trên cạnh giữa hai ô không thông nhau. x từ -2,5 tới 2,5, y từ 0 tới 5."""
    ra = []
    for x in range(N):
        for y in range(N):
            if x+1 < N and frozenset(((x, y), (x+1, y))) not in MO: ra.append((x+1-N/2, y+.5, True))
            if y+1 < N and frozenset(((x, y), (x, y+1))) not in MO: ra.append((x+.5-N/2, y+1., False))
    return ra


def may(): return (TAM[0], TAM[1]-XA*math.cos(PITCH), TAM[2]+XA*math.sin(PITCH))
def chieu(x, y, z=0.):
    """Tọa độ mê cung ra (px, py, độ sâu)."""
    c = may(); a, b, h = x-c[0], y-c[1], z-c[2]; sau = b*math.cos(PITCH)-h*math.sin(PITCH); len_ = b*math.sin(PITCH)+h*math.cos(PITCH)
    return 320+PXM*XA*a/sau, 166-PXM*XA*len_/sau, sau
def o(c): return c[0]+.5-N/2, c[1]+.5
