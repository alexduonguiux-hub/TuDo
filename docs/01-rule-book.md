# TUDO — rule book v0.1

Nguồn: Figma `Đìzai Serif - WIP`, frame **2496:1892** (Frame 10). Bản dựng: v0.100 Regular, 13/12/2026.

TUDO là chữ display sans **rất hẹp**, dựng hoàn toàn bằng hình học: thân đứng chữ nhật, vòng là elip
có lòng chữ nhật bo tròn, nét chéo là hình bình hành. Tương phản thấp: nét ngang chỉ mảnh hơn nét
đứng một chút (48 : 56). Chữ thường có x-height rất cao (0.75 cap) và **rộng bằng chữ hoa**.
Nhìn tổng thể, chữ là một chuỗi cột đen dày, khoảng trắng hẹp và đều.

Mọi số đo dưới đây viết dạng **px Figma → u font** (1 px = 2.5 u, UPM 1000).

---

## R1 · Lưới và đơn vị

| Đường | Figma (hàng 1) | px | u |
|---|---|---|---|
| Đường chân | y 423 | 0 | 0 |
| Chữ hoa (phẳng) | y 147 | 276 | **690** |
| Chữ hoa (tròn, overshoot) | y 144 / 426 | +3 / −3 | 697.5 / −7.5 |
| x-height (phẳng) | y 215 | 208 | **520** |
| x-height (tròn) | y 212 | 211 | 527.5 |
| Nét lên b d h k l | y 147 | 276 | 690 (= chữ hoa) |
| Đỉnh f | y 126 | 297 | 742.5 (cao hơn chữ hoa 21 px, xem R8) |
| Nét xuống g j p q y | y 494–497 | −71…−74 | −177.5…−185 |

- Hàng 2 (chữ có dấu, mẫu dấu) có đường chân y 808 và đường chữ hoa y 532.
- Toạ độ làm tròn về lưới 1 u sau khi gộp hình.
- Overshoot của nét tròn là **3 px (7.5 u)** ở cả trên lẫn dưới, chữ hoa và chữ thường như nhau.

## R2 · Nguồn hình

- Mỗi glyph là **union mọi hình trong một nhóm cấp 1** của frame. Hình học Figma giữ nguyên,
  build chỉ đổi đơn vị, lật trục y và gộp chồng hình.
- Hàng 1 được nhận **theo vị trí từ trái sang phải**: 26 chữ hoa, Đ, 10 số, rồi 26 chữ thường.
  Build không dựa vào ID layer, nên khi designer vẽ lại một chữ (layer có ID mới) build vẫn đúng.
  Nếu hàng 1 không đúng 63 nhóm, build dừng và báo lỗi.
- Hai chữ T ở cuối hàng 2 là bản thử, build bỏ qua.

## R3 · Nét

| Thành phần | px | u |
|---|---|---|
| Thân đứng (hoa, thường, số) | **56** | 140 |
| Nét ngang: thanh A E F H, tay T, chân L Z | **48** | 120 |
| Thanh f t, thanh Đ đ (vẽ lại 13/12) | **36** | 90 |
| Lòng tròn trong O C G Q U J 0…9 (rộng) | 38 | 95 |
| Bo đầu lòng tròn | r 19 | 47.5 (đầu lòng tròn hẳn) |
| Lòng H (giữa 2 thân) | 32 | 80 |
| Lòng n (giữa 2 thân) | 38 | 95 |
| Lòng m (mỗi lòng) | 34 | 85 |

- Tỉ lệ nét ngang so với nét đứng là 48 : 56 ≈ 0.86, tương phản thấp.
- Vòng đậm nhất ở hai bên (56). Đỉnh và đáy vòng dày 48 (O cao 282, lòng 186 → (282 − 186) / 2 = 48).

## R4 · Vòng (O C G Q S U J, số)

- Vòng ngoài của chữ hoa là siêu elip 150 × 282 (O). Điểm điều khiển nằm ở (13.58, 64.78) trong khung
  150 × 282. Mọi vòng chữ hoa và số dùng chung đường cong này.
- Lòng là **chữ nhật 38 × 186 bo tròn hai đầu** (r 19), thẳng đứng chứ không phải elip.
- Vòng chữ thường là siêu elip 150 × 214 với lòng 38 × 118, cùng nguyên tắc.
- Bụng b d p q a g là vòng 130 × 214. Thân 56 ghép vào phía mở bằng hai miếng nối
  (126 × 48, vát 26 px ở đầu).

## R5 · Nét chéo

- A V: hai chân là hình bình hành rộng 84 (A) / 87 (V) theo phương ngang, đáy chân rộng 54.
- Chỗ giao trong của A là khe tam giác. Thanh A dày 48, nằm ở y 186–234 trong khung 276.
- W: bốn nét, giao giữa ở độ cao 156.6/276 (hoa) và 118/208 (thường).
- X: hai nhánh giao ở giữa chiều cao, khe chữ V sâu 67.6.
- **Y (vẽ lại 13/12):** hai nhánh chéo thẳng xuống thân 56, gặp nhau ở y 89 (trên 276),
  thân bắt đầu từ y 186. Bản cũ có bậc khía 17 px ở chỗ nối, nay đã bỏ.
- **Q (sửa 13/12):** đuôi đi từ chỗ giao trong (y 159) ra góc dưới phải, chạy qua 170 × 279.

## R6 · Chữ hoa đặc biệt

- **M**: hai thân 56 và chữ V ở giữa xuống tới y 256.7 (gần đường chân), rộng 173.
- **N**: nét chéo đi từ đỉnh trái, gặp thân phải ở y 159.6 (trên 276).
- **K**: tay trên chéo thẳng, chân dưới chéo thẳng, hai nét nối nhau bằng một vai cong.
- **G**: cựa phải là ô vuông góc nhọn, có khía 22 × 13 ở chân phải (đặc trưng của TUDO).
- **B D**: vòng ghép vào thân 56. B có bụng trên nhỏ hơn bụng dưới (150 so với 158 rộng).

## R7 · Chữ thường

- x-height 208 (0.754 cap). Chữ thường **rộng như chữ hoa** (o = O = 150).
- Vai n m r: đỉnh thân trái phẳng ở x-height (rộng 32), sau đó vát lên vai vòng. Vai cao hơn x-height
  3 px (overshoot). **u** là n xoay 180°, chỗ vát nằm ở đáy phải.
- **i j (vẽ lại 13/12):** bỏ cựa trái. i chỉ còn một thân thẳng 56, j là thân 56 kèm móc ở đáy.
  Chấm i j là **thanh 56 × 17** (không phải chấm tròn), canh thẳng trên thân, cách x-height 20 px.
- **y (vẽ lại 13/12):** đuôi hẹp lại. Mép phải đuôi ở x 105 (trước là 123), đầu móc ở x 1.
- **f t (vẽ lại 13/12):** t là f lật dọc. Thanh ngang 108 × 36, nhô trái 20, mặt trên của thanh nằm ở
  x-height (f) / mặt dưới ở x-height + 36 (t). t cao 256 px (vượt x-height 48 px).
- **e**: thanh ngang 48 cắt ngang lòng. Vòng hở một khe ở bên phải, ngay dưới thanh.
- **s**: gai giữa nét chéo bo mềm, hai đầu cắt phẳng ở y 75 / 139.

## R8 · Ngoại lệ đã ghi nhận

- **f cao 297** (vượt chữ hoa 21 px). Nếu designer cố ý thì giữ nguyên, nếu không thì hạ về 276.
  Hiện build giữ đúng như Figma.
- **Ô Ê**: mũ cách đỉnh O chỉ 1 px vì O có overshoot 3 px, còn A E phẳng thì cách 4 px.
  Build giữ đúng vị trí designer đặt. Q3 vẫn đạt vì dấu không chạm chữ.

## R9 · Dấu tiếng Việt

**Mẫu dấu chữ hoa lấy từ hàng chữ A có dấu ở hàng 2** (designer đã vẽ 13 chữ):

| Mẫu | Nguồn |
|---|---|
| huyền, sắc | À Á (sắc = huyền lật ngang) |
| hỏi, ngã | Ả Ã |
| mũ, trăng | Ẩ, Ă |
| mũ + huyền / sắc | Ầ Ấ (một hình gộp) |
| mũ + hỏi / ngã | Ẩ Ẫ |
| trăng + huyền / sắc / hỏi / ngã | Ằ Ắ Ẳ Ẵ |
| nặng | Ệ: thanh 56 × 17, cách đường chân 16 px |
| râu | Ơ (mép phải râu = mép phải O − 1) · Ư (mép trái râu = mép phải U − 30), đỉnh râu cách đường chữ hoa 28 px |

**Mẫu dấu chữ thường (R9f, designer vẽ 13/12)** nằm ở hàng 2, đường chân y 808, x-height y 600:
à á ầ ấ ả ắ ơ ư ỵ. Với các dấu này, build lấy **đúng vị trí trong mẫu** so với tâm chữ a và x-height.
Mình đã đo lại sau khi build: font trùng mẫu từng px.

Luật đặt dấu:

- **R9a ngang:** giữ đúng độ lệch giữa dấu và tâm chữ A trong mẫu, sau đó canh theo tâm khung thân của
  chữ gốc. Khi tính tâm, khung thân không gồm râu.
- **R9b dọc:** chữ hoa giữ đúng độ cao so với đường chữ hoa như trong mẫu. Chữ thường dùng mẫu
  chữ thường (R9f) nếu có. Nếu không có mẫu, dấu lấy theo mẫu chữ hoa rồi hạ **65 px** = 68 (276 − 208) − 3,
  tức là cách x-height **xa hơn 3 px** so với khoảng cách tới đường chữ hoa. Con số 3 px đo từ mẫu designer:
  huyền, sắc, trăng và mũ ghép đều cao hơn 3 px. Riêng dấu hỏi trong mẫu ả không nâng (0 px).
  Luật này áp dụng cho ã, ẫ, ẩ, ằ, ẳ, ẵ, â, ê, ô và các chữ e, i, o, u, y. Râu ơ ư và dấu nặng giữ nguyên.
- **R9c i:** khi có dấu phía trên, dấu đặt lên ı (i bỏ chấm), canh tâm thân. Khi chỉ có dấu nặng
  (ị), i giữ chấm.
- **R9d nặng:** đỉnh dấu cách đường chân 16 px với mọi chữ. Riêng **ỵ** theo mẫu designer: dấu nằm
  **bên phải đuôi y**, x 110–166 trong khung y rộng 156 (cách mép phải đuôi mới 5 px), nên thò ra ngoài
  khung 10 px ở dưới đường chân. Advance của ỵ vẫn bằng y. Ỵ hoa không có đuôi nên dấu vẫn canh giữa.
- **R9e râu:** ơ ư dùng luật của Ơ Ư, đặt theo x-height. Râu được phép dính thân. Khi tính spacing,
  khung chữ gồm cả râu.

Trong Figma đã có mẫu cho 13 chữ A hoa, Ô Ở Ỡ Ệ Ư, và 9 chữ thường à á ầ ấ ả ắ ơ ư ỵ. **Các nguyên âm có dấu
còn lại được dựng theo R9** và cần designer duyệt bằng mắt (xem `proof/specimen.png`).

## R10 · Spacing

Lề tính theo **loại cạnh**, đơn vị px Figma (× 2.5 = u):

| Loại | px | Dùng cho |
|---|---|---|
| S thẳng | 10 | cạnh là thân đứng: H I M N, trái B D E F K L P R, n m h l u … |
| R tròn | 7 | cạnh là vòng: O Q, trái C G, phải B D P, o c e … |
| D chéo | 2.5 | A V W X Y v w x y, phải K R Q k |
| O mở | 4 | phải L, hai bên Z z |
| riêng | 3–9 | T t f r (3), U (9), S s (6), C E F e c phải (5), G phải (8), J trái (5) |
| j trái | −28 | móc j thò sang trái dưới đường chân. Lề trái −28 để thân j cách chữ trước 10 px như thân thẳng |

- Hai chữ H đứng cạnh nhau cách 20 px, ít hơn lòng H (32). Nhịp này hợp với chữ display hẹp,
  khớp với khoảng cách designer đặt trong Figma (16–18 px giữa hai chữ).
- Dấu cách: 180 u (72 px).
- **Chưa có kerning.** Các cặp cần làm trước: T/A, T/o, V/A, W/A, Y/A, L/T, L/V, L/Y, r/., P/A, F/A.

## R11 · Đ đ

- **Đ (designer vẽ 13/12, hàng 1 sau Z):** thanh dày **36** ở y 120–156 (trong khung 276), nhô trái
  20 px và chỉ thò vào lòng D 20 px, nên không chạm bụng. Bản dựng tạm trước đó (thanh 48 dài 116)
  chạm bụng và đã bỏ.
- **đ (dựng theo luật của Đ, chờ designer vẽ):** thanh 36 nhô 20 px ra hai phía thân phải của d,
  nằm giữa x-height và đỉnh nét lên: y 163–199, cách đỉnh nét lên 16 px và cách x-height 16 px
  (cách đỉnh bụng có overshoot 13 px).

## R12 · Dấu câu (tạm, chờ vẽ)

`. , : -` được dựng từ module 56: chấm là ô vuông 56 × 56, phẩy là ô vuông có đuôi xiên 44 px,
gạch nối là 80 × 48 nằm giữa x-height. Phần này chỉ để thử chữ. Còn thiếu ! ? " ' ( ) / & @ % và
các dấu khác.

## R13 · Chữ ghép ft tt tf (designer vẽ 13/12)

- Ba glyph `f_t`, `t_t`, `t_f` lấy nguyên từ hàng 2 (đường chân y 808). Hai chữ đứng sát nhau, thân
  chữ trước chạm thân chữ sau, thanh ngang nối liền.
- Bật bằng tính năng **`liga`** (mặc định bật trong trình duyệt và phần mềm dàn trang). Advance 535 u,
  hẹp hơn hai chữ rời (600 u) 65 u. Lề trái theo chữ đầu, lề phải theo chữ sau.

---

## QA (chạy `python3 tools/qa.py` sau mỗi lần build)

| Mã | Kiểm tra |
|---|---|
| Q1 | Có đủ 134 nguyên âm tiếng Việt có dấu, Đ đ, A–Z, a–z và 0–9 |
| Q2 | Cap 690, x-height 520, đường chân 0, overshoot tròn trong khoảng 0–8 u |
| Q3 | Dấu không chạm chữ gốc, các dấu chồng không chạm nhau (giao diện tích = 0) |
| Q4 | Contour đúng chiều TrueType, đã gộp hết chồng hình |
| Q5 | Advance > 0, không glyph nào có lề âm quá 30 u (trừ râu, thanh Đ đ, dấu nặng ỵ và móc j) |

Ngoài các kiểm tra tự động, cần nhìn tận mắt `proof/specimen.png`: nhịp HOH / non, cụm dấu chồng
trên chữ thường, ơ ư ở cỡ nhỏ, và ỵ.

## Việc còn mở

1. Duyệt 134 chữ có dấu dựng theo R9, nhất là dấu chồng trên chữ thường.
2. Vẽ đ trong Figma (hiện dựng theo R11) và quyết độ cao f (R8).
3. Vẽ dấu câu (R12) và ký hiệu.
4. Kerning (R10).
5. Thêm GPOS mark / ccmp để gõ dấu tổ hợp (NFD) cũng ra chữ dựng sẵn.
6. Họ chữ (weight khác) nếu cần. Hiện chỉ có Regular.
