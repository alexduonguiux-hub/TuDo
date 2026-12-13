# TUDO — nghiên cứu kerning font display hẹp (13/12/2026)

Mục đích: lấy số đo thật từ các font display hẹp mã nguồn mở để chỉnh luật R16, thay vì đoán.

**Nguồn:** 12 font trên Google Fonts (repo `google/fonts`, giấy phép OFL): Anton, Antonio, Barlow Condensed Bold,
Bebas Neue, Big Shoulders Display, Fjalla One, League Gothic, Oswald, Pathway Gothic One, Saira Extra Condensed Bold,
Sofia Sans Extra Condensed, Sofia Sans Condensed. Font biến thiên dùng instance mặc định.

**Cách đo:** shape từng cặp bằng HarfBuzz với `kern` bật / tắt, lấy chênh lệch advance. Mọi số **chuẩn hoá về chiều cao
chữ hoa 690 u** như TUDO. Script: `tools/research/kern_compare.py`, `kern_ratio.py`, `kern_beta.py`.

## 1. Độ khít (khe mực giữa hai chữ, không kern)

| Font | x/cap | H rộng | HH | OO | nn |
|---|---|---|---|---|---|
| Anton | 0.85 | 401 | 61 | 50 | 55 |
| Antonio | 0.85 | 386 | 113 | 97 | 111 |
| BarlowCondensed | 0.73 | 473 | 87 | 67 | 71 |
| BebasNeue | 1.0 | 414 | 81 | 65 | 81 |
| BigShouldersDisplay | 0.75 | 259 | 104 | 90 | 102 |
| FjallaOne | 0.81 | 447 | 114 | 92 | 103 |
| LeagueGothic | 0.74 | 357 | 75 | 66 | 47 |
| Oswald | 0.71 | 478 | 108 | 82 | 89 |
| PathwayGothicOne | 0.77 | 430 | 124 | 97 | 117 |
| SairaExtraCondensed | 0.74 | 437 | 86 | 64 | 75 |
| SofiaSansExtraCondensed | 0.74 | 433 | 109 | 91 | 94 |
| SofiaSansCondensed | 0.74 | 535 | 137 | 114 | 116 |
| TUDO-Regular | 0.75 | 410 | 50 | 36 | 50 |

TUDO khít nhất nhóm (HH 50; kế đến Anton 61). Phần lớn font khác HH 75–137. Bebas Neue chỉ có chữ hoa (x/cap = 1).

## 2. Giá trị kern (u, chuẩn hoá cap 690; trống = font không có glyph)

| Cặp | Anton | Antonio | BarlowCon | BebasNeue | BigShould | FjallaOne | LeagueGot | Oswald | PathwayGo | SairaExtr | SofiaSans | SofiaSans | TUDO-Regu |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `AV` | -17 | -20 | -75 | -28 | -9 | -20 | -38 | -33 | -22 | -29 | -25 | -31 | -20 |
| `AT` | -10 | 0 | -58 | -45 | -9 | -35 | -47 | -35 | -29 | -38 | -35 | -43 | -40 |
| `To` | -18 | -12 | -68 | -4 | -26 | -54 | -47 | -54 | -29 | -30 | -59 | -70 | -70 |
| `Ta` | -15 | -12 | -49 | -45 | -14 | -48 | -47 | -55 | -29 | 0 | -59 | -70 | -65 |
| `Ty` | 0 | 0 | -30 | 4 | -13 | -39 | -5 | -51 | 0 | -20 | -37 | -43 | -75 |
| `Tr` | 0 | 0 | -29 | 0 | -30 | -48 | -24 | -49 | -22 | 0 | -66 | -78 | -60 |
| `Tô` | 0 | -12 | -68 | -4 | -26 | -12 | 0 | -54 | -29 | -19 | -59 | -70 | -45 |
| `Tố` | 0 |  | -68 |  | -26 | -17 | 0 | -54 |  | 0 |  |  | -45 |
| `Yo` | 0 | -16 | -58 | -18 | -24 | -44 | 0 | -51 | -42 | -48 | -44 | -54 | -55 |
| `Vo` | 0 | -8 | -48 | -2 | -8 | -17 | 0 | -34 | -22 | -30 | -26 | -33 | -25 |
| `WA` | -11 | -20 | -74 | -14 | -9 | -13 | -38 | -23 | -14 | -26 | -20 | -24 | -25 |
| `LT` | -25 | -20 | -81 | -77 | -22 | -48 | -47 | -66 | -42 | 0 | -59 | -68 | -80 |
| `LY` | -25 | -24 | -34 | -87 | -22 | -58 | -19 | -76 | -49 | -65 | -55 | -65 | -80 |
| `PA` | -12 | -24 | -34 | -34 | -2 | -21 | 0 | -38 | -22 | -35 | -20 | -24 | -40 |
| `FA` | -7 | -16 | -40 | -32 | -22 | -31 | 0 | -32 | -22 | -45 | -19 | -22 | -10 |
| `P.` | 0 | -94 | -17 | -92 | -52 | -99 | 0 | -95 | 0 | 0 | -122 | -146 | -120 |
| `F.` | 0 | -71 | 0 | -72 | -34 | -79 | 0 | -54 | 0 | -50 | -76 | -88 | -90 |
| `T.` | 0 | -20 | -42 | -72 | -17 | -48 | 0 | -45 | -42 | -70 | -73 | -85 | -60 |
| `Y.` | 0 | -47 | -74 | -92 | -47 | -61 | 0 | -56 | -35 | -62 | -81 | -98 | -60 |
| `r.` | 0 | -47 | 0 | 5 | -43 | -77 | 0 | -62 | 0 | -60 | -52 | -60 | -120 |
| `y.` | 0 | -47 | -22 | -92 | -34 | -40 | 0 | -25 | 0 | 0 | -52 | -62 | -40 |
| `f.` | 0 | -24 | 0 | -72 | -39 | -22 | 0 | -11 | 0 | -50 | -42 | -51 | -45 |
| `OA` | 0 | 0 | -10 | -2 | 0 | -2 | 0 | -4 | 0 | 0 | 0 | -5 | -15 |
| `KO` | 0 | 0 | -21 | -16 | 0 | -16 | 0 | -15 | 0 | -20 | -14 | -17 | -30 |
| `ov` | 0 | 0 | -16 | -2 | 0 | -2 | 0 | 0 | 0 | -10 | -6 | -8 | 0 |
| `nv` | 0 | 0 | -7 | 0 | 0 | -10 | 0 | 0 | 0 | 0 | -2 | -3 | 0 |
| `nT` | 0 | 0 | 0 | 0 | 0 | -54 | 0 | -49 | 0 | 0 | 0 | 0 | 0 |
| `aT` | 0 | -8 | 0 | -45 | 0 | -54 | 0 | -49 | 0 | 0 | 0 | 0 | 0 |
| `"A` | 0 | -24 | -48 | -52 | 0 | -84 | 0 | -54 | -49 | 0 | 0 | 0 | -15 |
| `‘A` | 0 | -24 | -34 | -47 | -30 | -76 | 0 | -49 | -49 | -48 | -75 | -87 | -25 |
| `74` | 0 | 0 | 0 | 0 | -17 | -61 | -11 | -28 | 0 | 0 | -44 | -55 | 0 |

## 3. Phần khoảng trắng thừa bị xoá (β)

Đo bằng chính thước khoảng trắng của `tools/kern.py`: β = kern / (khoảng trắng cặp − khoảng trắng HH). β = 1 nghĩa
là kern xoá hết phần thừa (cặp trông khít như HH); β = 0 là không kern. Trung vị trên 12 font:

```
AV   beta= 0.66  raw_excess/HH= 0.44  n=11
AT   beta= 0.52  raw_excess/HH= 0.68  n=12
TA   beta= 0.53  raw_excess/HH= 0.66  n=12
To   beta= 0.66  raw_excess/HH= 0.68  n=12
Ta   beta= 0.55  raw_excess/HH= 0.80  n=12
Tr   beta= 0.45  raw_excess/HH= 0.57  n=12
Yo   beta= 0.70  raw_excess/HH= 0.54  n=12
Ya   beta= 0.57  raw_excess/HH= 0.61  n=12
Vo   beta= 0.77  raw_excess/HH= 0.29  n=9
Va   beta= 0.48  raw_excess/HH= 0.40  n=10
Wo   beta= 0.67  raw_excess/HH= 0.30  n=7
WA   beta= 0.70  raw_excess/HH= 0.40  n=10
LT   beta= 0.60  raw_excess/HH= 0.86  n=12
LV   beta= 0.52  raw_excess/HH= 0.83  n=12
LY   beta= 0.54  raw_excess/HH= 1.02  n=12
PA   beta= 0.61  raw_excess/HH= 0.44  n=11
FA   beta= 0.39  raw_excess/HH= 0.54  n=12
P.   beta= 0.49  raw_excess/HH= 1.69  n=12
F.   beta= 0.46  raw_excess/HH= 1.30  n=12
T.   beta= 0.85  raw_excess/HH= 0.68  n=11
V.   beta= 0.58  raw_excess/HH= 0.74  n=11
Y.   beta= 0.66  raw_excess/HH= 0.80  n=12
r.   beta= 0.71  raw_excess/HH= 0.67  n=11
y.   beta= 0.72  raw_excess/HH= 0.49  n=10
v.   beta= 0.57  raw_excess/HH= 0.45  n=11
KO   beta= 0.61  raw_excess/HH= 0.23  n=9
ov   beta= 0.04  raw_excess/HH= 0.35  n=6
vo   beta= 0.04  raw_excess/HH= 0.43  n=4
nv   beta=-0.00  raw_excess/HH= 0.40  n=6
yo   beta= 0.13  raw_excess/HH= 0.42  n=6
ry   beta=-0.00  raw_excess/HH= 0.33  n=5
ty   beta=-0.00  raw_excess/HH= 0.32  n=5
"A   beta= 0.31  raw_excess/HH= 0.47  n=12
‘A   beta= 0.70  raw_excess/HH= 0.64  n=12
A’   beta= 0.75  raw_excess/HH= 0.67  n=12
L’   beta= 0.47  raw_excess/HH= 1.15  n=12
74   beta= 0.11  raw_excess/HH= 0.61  n=12
TJ   beta=-0.00  raw_excess/HH= 0.55  n=11
AY   beta= 0.50  raw_excess/HH= 0.65  n=12
Av   beta= 0.43  raw_excess/HH= 0.45  n=6
Ay   beta= 0.48  raw_excess/HH= 0.44  n=6
Fo   beta= 0.67  raw_excess/HH= 0.27  n=11
Po   beta=-0.00  raw_excess/HH= 0.28  n=3
Te   beta= 0.60  raw_excess/HH= 0.67  n=12
Tu   beta= 0.59  raw_excess/HH= 0.55  n=12
ky   beta=-0.00  raw_excess/HH= 0.63  n=5
ko   beta= 0.46  raw_excess/HH= 0.42  n=7
XO   beta= 0.26  raw_excess/HH= 0.41  n=6
xo   beta= 0.54  raw_excess/HH= 0.35  n=8
kv   beta=-0.00  raw_excess/HH= 0.78  n=4
oy   beta= 0.13  raw_excess/HH= 0.41  n=6
yy   beta=-0.00  raw_excess/HH= 0.58  n=3
Ty   beta= 0.30  raw_excess/HH= 0.71  n=10
f.   beta= 0.48  raw_excess/HH= 0.44  n=7
ALL median 0.506184459051833 quartiles -0.0 0.7165753474198057
```

## 4. Kết luận áp vào R16

1. **Không xoá hết khoảng trắng thừa.** Các font display giữ cặp kern thoáng hơn HH: β trung vị 0.5–0.7 ở cặp chữ hoa,
   0.45–0.7 ở cặp có dấu chấm phẩy. TUDO dùng β = 0.6. Bản đầu (β = 1) làm To −115, gấp đôi các font này.
2. **Cặp có nháy kern nhẹ hơn**: "A β 0.31, ‘A 0.70, A’ 0.75 → TUDO dùng β = 0.5.
3. **Chữ thường + chữ thường gần như không kern** (ov vo nv ry ty ky kv yy β ≈ 0; chỉ xo ko ~0.5). Font display
   để nhịp chữ thường cho spacing lo. TUDO bỏ hẳn nhóm này.
4. **Số + số không kern** (74 β 0.1, 11 17 ≈ 0): giữ số đều nhịp, nhất là khi dùng làm bảng.
5. **Chữ thường đứng trước chữ hoa** (nT aT): 10/12 font không kern. TUDO bỏ.
6. **Cặp tròn** (OA AO OV): 0 … −10. TUDO −15 vì lề tròn hẹp (7 px) — nằm trong ngưỡng chấp nhận.
7. **Chữ có dấu:** đa số font chỉ kern theo lớp và để dấu tự chịu (Oswald, Barlow: Tố = To). Fjalla One giảm riêng
   (To −54, Tố −17). TUDO theo cách của Fjalla: chặn va chạm 2D, dấu cách chữ ≥ 60 u (Tố −45, To −70).
