# TUDO — rule book v0.1

Nguồn: Figma `Đìzai Serif - WIP`, frame **2496:1892** (Frame 10); từ 13/12 theo bản sao mới **2501:8157** (ID mới — source giữ ID cũ cho nhóm không đổi, nhóm đổi giữ khoá cũ: i 2499:3078 ← 2501:8923, j 2499:3122 ← 2501:8926, v 2501:3985 ← 2501:8342, & 2501:8034 ← 2501:9003; ? mới 2516:9086–9088. Lần 2 (13/12): h 2499:3081 ← 2501:8770, m 2499:3199 ← 2501:8780, n 2499:3200 ← 2501:8797, u 2500:3287 ← 2501:8807 — vai vòm đầy hơn; ù ú ủ ũ ụ ư ừ ứ ử ữ ự dựng lại theo). Lần 3 (13/12, frame **2516:9090**): a b d e g h m n p q u, đ, mẫu dấu chữ thường hàng 2 theo bản vẽ mới (râu giữ bản cũ — R9h) (khoá / leaf cũ giữ nguyên, ghép theo vị trí). Lần 4 (13/12): **g** — lòng dưới đuôi khoét sâu hơn (viền ngoài, bề rộng 418 giữ nguyên). Lần 5 (13/12, frame 2496:1892): **r** — lấy hình cuối của Subtract 2516:11775 (r 2499:3221 trừ khối 68 × 164): đầu nét cắt dọc ở x 111, vòm trong r 37.5, bề rộng 149.5 → 111 px. Đồng bộ bằng `tools/figma_sync.py <export> --only g --apply`. Bản dựng: v0.100, Figma = Bold 700, variable 300–700 (R19), 13/12/2026.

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

- **2 (vẽ lại 13/12):** vai phải thẳng đứng tới y 97 (trước là 105) rồi bẻ vào cổ chéo. Cổ dốc hơn,
  khoảng 40° so với phương ngang (trước là 37°), dày đều, nối vai và chân bằng cung mềm. Chân phẳng 148 × 48.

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

- **T (vẽ lại 13/12):** rộng 136 (trước là 152), thanh 136 × 48, thân 56 nằm giữa (40–96), tay mỗi bên 40.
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
  Chấm i j là **thanh 56 × 36** (designer vẽ lại 13/12; bản đầu 56 × 17), canh thẳng trên thân, cách x-height 20 px (đỉnh chấm 264 px trên chân = 660 u, dưới cap). Chữ có dấu trên dùng ı (bỏ contour cao < 100 px).
- **y (vẽ lại 13/12, lần 2):** đuôi thẳng. y rộng 166 như v (chéo 54, đáy chữ V phẳng 80), đuôi là
  thanh đứng 54 từ đáy V xuống 71 px dưới đường chân, mép trái đuôi lệch phải 14 px so với mép trái đáy V.
- **x (vẽ lại 13/12):** hai nửa chữ V đối đỉnh, gặp nhau ở thanh ngang phẳng 58 tại giữa x-height.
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
- **R9h (13/12):** râu ơ ư / Ơ Ư giữ **bản cũ 58 × 48** (designer thử râu 47 × 45 và râu chữ thường riêng, rồi chọn lại bản cũ). Chữ thường dùng râu chữ hoa hạ chênh lệch cap → x-height. Bản thử không dùng: Figma 2516:10305 / 10314 / 10316.
- **R9g (13/12):** mọi dấu TRÊN chữ hoa (thanh, mũ, trăng, chồng dấu) nâng thêm **5 px (12.5 u)** so với mẫu hàng 2 → khe dấu–chữ hoa rộng hơn. Không áp cho râu Ơ Ư, dấu nặng, dấu chữ thường. Chồng cao nhất Ẳ đỉnh 880 = trần ascent (typo / hhea / win 880): nâng thêm nữa phải nâng trần.
- **R9b dọc:** chữ hoa giữ đúng độ cao so với đường chữ hoa như trong mẫu. Chữ thường dùng mẫu
  chữ thường (R9f) nếu có. Nếu không có mẫu, dấu lấy theo mẫu chữ hoa rồi hạ **65 px** = 68 (276 − 208) − 3,
  tức là cách x-height **xa hơn 3 px** so với khoảng cách tới đường chữ hoa. Con số 3 px đo từ mẫu designer:
  huyền, sắc, trăng và mũ ghép đều cao hơn 3 px. Riêng dấu hỏi trong mẫu ả không nâng (0 px).
  Luật này áp dụng cho ã, ẫ, ẩ, ằ, ẳ, ẵ, â, ê, ô và các chữ e, i, o, u, y. Râu ơ ư và dấu nặng giữ nguyên.
- **R9c i:** khi có dấu phía trên, dấu đặt lên ı (i bỏ chấm), canh tâm thân. Khi chỉ có dấu nặng
  (ị), i giữ chấm.
- **R9d nặng:** đỉnh dấu cách đường chân 16 px với mọi chữ (mẫu Ệ). Riêng **ỵ** theo mẫu designer
  (y mẫu 2501:7940 + chấm 2501:7949): mép trái dấu cách mép trái y **135 px**, tức dấu nằm sát bên phải đuôi
  và thò ra ngoài khung y 25 px. Dấu cùng độ cao như các chữ khác. Advance của ỵ vẫn bằng y.
  Ỵ hoa không có đuôi nên dấu canh giữa.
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
- Kerning xem R16.

## R11 · Đ đ

- **Đ (designer vẽ 13/12, hàng 1 sau Z):** thanh dày **36** ở y 120–156 (trong khung 276), nhô trái
  20 px và chỉ thò vào lòng D 20 px, nên không chạm bụng. Bản dựng tạm trước đó (thanh 48 dài 116)
  chạm bụng và đã bỏ.
- **đ (designer vẽ 13/12, hàng 2, nhóm 2501:7742):** lấy nguyên hình. Thanh **48 × 36** chỉ nhô sang
  **trái** thân (nằm trên bụng, không thò ra phải), mép trên cách đỉnh thân 16 px. Lề như d.
  Bản dựng theo luật trước đó (thanh nhô 20 px hai phía) đã bỏ.
- **₫ (R14):** đ mới + gạch dưới 36 px, dài đúng bề ngang đ, cách đường chân 28 px. Lề trái 7, phải 10.

## R12 · Dấu câu (dựng theo luật, chờ designer vẽ)

Code: `tools/symbols.py`. Mọi số đo dưới đây là px, tính từ đường chân, y hướng lên.

| Module | Số đo |
|---|---|
| Chấm `.` (cũng là chấm của `: ; … ! ?`) | ô vuông **56 × 56**, cùng thân 56 |
| Phẩy `,` | ô chấm + đuôi xiên xuống 44 px, lệch trái 8 px |
| Khe chấm – nét (`! ?`) và chấm – chấm (`…`) | **32** |
| `: ;` | chấm dưới ở đường chân, chấm trên có đỉnh ở x-height (152–208) |
| `?` | **R12c** (designer vẽ 13/12, Figma 2516:9086–9088): vòng 150 × 190 (đầu nét trái cắt ngang ở y 93 như 2), lòng con nhộng 38 rộng; đuôi vòng dừng ở **đường đứng tại tâm** (x 75) và cắm vào đỉnh thân 56 × 61 → mép trái thân gặp lòng thành góc vuông, mép phải gặp viền ngoài gần vuông góc: không bậc, không khấc. Chấm 56 × 56 cách thân 20 (như chấm i). ¿ = ? xoay 180°, đỉnh ở x-height. (Bản dựng theo luật trước đó lấy vòng + chéo số 2 — thay bằng bản vẽ.) |
| `¡ ¿` | `! ?` xoay 180°, đỉnh ở x-height, thò xuống dưới đường chân 68–71 px |
| `' " ’ ”` | **nêm** (R12b, designer vẽ 13/12, Figma 2501:8116 / 8118): mép phải đứng, mép trái vát; **cao 92** (1/3 chữ hoa; bản vẽ 120 dài quá), **đầu trên 64, đáy 48**: dày trung bình bằng nét thân 56, đáy bằng thanh ngang 48 (bản 68 / 53 nặng hơn thân 8–21%). Cặp đôi cách nhau 19, đỉnh ở đường chữ hoa |
| `‘ “` | nêm `’` xoay 180° |
| `‚ „` | nêm `’` hạ xuống, đáy −44 như dấu phẩy |
| `- – —` | dày 48, **tâm ở giữa x-height (104)**, dài 80 / 150 / 300 |
| `_` | 150 × 48 ở đường nét xuống (−72) |
| `( ) [ ] { }` | cao −48 … 284 (tâm 118), nét 56, tay 48. `(` là nửa vòng O (R4), rộng 92, đầu cắt đứng 48. `{` là `[` thêm mấu nhọn vát 45° |
| `/ \ | ¦` | `/` rộng ngang 58 (≈ 56 đo vuông góc), −24 … 284; `|` 56 × 362 |
| `‹ › « »` | chéo dày 48 đo vuông góc, tâm ở 104, cao 170; `«` hai mũi cách 16 |
| `· •` | ô 56 / 88, tâm ở 104 |

## R14 · Ký hiệu

**Designer đã vẽ 13/12** (lấy nguyên từ hàng 1, đè lên bản dựng theo luật): `$ ¢ & § @ € £`.

- `€` = C hẹp (đầu cắt đứng, lòng chữ nhật bo r 60) + hai thanh 147 × 36 khe 20, xuyên qua lòng.
- `£` = thân 56 có móc trên (bán kính ngoài 78) + thanh ngang 158 × 36 + chân 211 × 48 nằm trên đường chân.

- `$` = S hạ 20 px + hai mấu đứng 31 trên / dưới. `¢` = c + hai mấu 31 × 36.
- `&` = vòng trên nhỏ (lòng con nhộng 38) + chéo xuống chân phải + bụng dưới cong hở phải.
- `§` = vòng giữa (lòng tròn) kẹp giữa hai móc, móc dưới là móc trên xoay 180°.
- `@` = vòng tròn ngoài nét 32, đường kính 282 (cao hơn chữ hoa), chữ a nhỏ bên trong.

**R14b · © ® ™ (dựng lại 13/12 theo @):** vòng ngoài là **vòng tròn thật** đường kính 282, nét 32, tâm ở
giữa chữ hoa như @. Chữ bên trong cao 140, canh tâm vòng, **nét đứng 40, nét ngang 32** (cùng tỉ lệ
đứng / ngang của chữ), không thu nhỏ từ chữ gốc để nét khỏi mảnh. c có lòng con nhộng rộng 38, khe phải cao 32.
R có thân 40, bụng nửa siêu elip, chân chéo. `™`: T và M cao 140 treo ở đường chữ hoa, cùng hệ nét 40 / 32.
  M của ™ (sửa 13/12, trước bị dính nét) **rút đúng cấu trúc M designer vẽ**: thân 40, V trong sâu 61% chiều cao,
  đáy V phẳng ở 93%, khấc chân ở 55%, rộng 150. T rộng 100, cách M 18 (28 nhìn rời quá).

Các ký hiệu còn lại dựng theo luật, chờ designer vẽ:


- **Toán** nằm trên **trục 138** (giữa chữ hoa, giữa bộ số), rộng 150 như số. Nét ngang 48, nét đứng 56:
  `+ − = × ÷ ± < > ¬`. `=` có khe 32, `÷` có chấm 56 cách thanh 24, `×` là hai thanh 160 × 48 xoay ±45°.
  `< >` là chéo dày 48 (đo vuông góc), đầu cắt đứng 54.
- `^` giống đỉnh A (hai chéo song song, lòng tam giác), từ 156 tới đường chữ hoa. `~` là dấu ngã ×1.9.
  `` ` `` `´` là dấu huyền / sắc chữ hoa.
- `#`: hai đứng và hai ngang dày 40, rộng 156. `*`: ba thanh 140 × 40 xoay 90° / 30° / 150°, đỉnh ở đường chữ hoa.
  `°`: vòng 92 × 96.
- `% ‰`: vòng nhỏ 84 × 128 (hai bên 28, đỉnh / đáy 30, lòng con nhộng), xiên rộng ngang 46.
- **Ghép từ chữ có sẵn**: `¥` = Y + hai thanh 36;
  `₫` = đ (designer vẽ) + gạch dưới 36 cách đường chân 28, xem R11.
- `¶`: bụng đặc (nửa siêu elip) + hai thân 40, xuống −48.
- Ký tự không hình: U+00A0 (dấu cách không ngắt) dùng glyph `space`, U+00AD (gạch mềm) dùng `hyphen`.

**Chưa có:** số trên / dưới (¹ ² ³ ½), ª º, µ, dấu tổ hợp rời (U+0300…), số đều bề ngang (tnum). Kerning cho dấu câu chưa làm.

## R15 · Bản chữ hoa (.case) và tự đổi theo ngữ cảnh

Mặc định, dấu câu canh theo **chữ thường** (tâm x-height 104). Khi đứng với chữ hoa, dấu phải canh theo
**tâm chữ hoa 138**. TUDO có 23 bản `.case`:

| Dấu | Nâng |
|---|---|
| `: ; - – — · • ‹ › « »` | **34 px** = (276 − 208) / 2, dời tâm 104 → 138 |
| `( ) [ ] { } / \` | 20 px, dời tâm 118 → 138 |
| `| ¦` | 32 px |
| `¡ ¿` | 68 / 71 px: nằm trọn trên đường chân, cao bằng chữ hoa |

`@` của designer đã cao bằng chữ hoa nên không có bản `.case`.

- **`case`** (người dùng bật, hoặc InDesign / Figma tự bật khi chọn All Caps): đổi mọi dấu trên sang `.case`.
- **`calt`** (mặc định bật): tự đổi khi dấu **đứng sát** chữ hoa hoặc số, ở bên trái hoặc bên phải, kể cả khi bên
  cạnh là một dấu `.case` khác. Ví dụ `(XIN-CHÀO):` và `10:30` tự nâng, còn `(ghi chú)` và `a – b` giữ nguyên.
  `¡ ¿` không tự đổi vì chúng thường đứng đầu câu viết thường.

### R15b · Contextual alternates mở rộng (14/12)

Designer: "bổ sung các dạng contextual alternates". `calt` (bật sẵn) có hai lookup, cùng bỏ qua dấu tổ hợp
(IgnoreMarks) nên `Ộ` gõ dạng NFD vẫn tính là chữ hoa:

| Lookup | Luật | Ví dụ |
|---|---|---|
| `calt_fwd` (trái → phải) | dấu đứng **sau** chữ hoa / số / dấu `.case` → `.case` | `HÀ)` `12:30` `VIỆT»)` |
| | gạch `- – —` **có khoảng trắng hai bên**, hai phía đều là chữ hoa / số → `.case` | `HÀ NỘI – SÀI GÒN`, `1990 – 2000` |
| `calt_rev` (rsub, phải → trái) | dấu đứng **trước** chữ hoa / số / dấu `.case` → `.case`; đọc ngược nên lan qua cả chuỗi mở | `(«VIỆT` → cả `(` và `«` đều nâng |
| | `¡ ¿` nâng khi theo sau là **ít nhất hai chữ hoa** (từ viết hoa toàn bộ) | `¿QUÉ?` nâng, `¿Qué?` giữ nguyên |

Trước R15b, chuỗi `(«` chỉ nâng dấu sát chữ, gạch có khoảng trắng và `¡ ¿` không bao giờ tự nâng.

## R13 · Chữ ghép ft tt tf TT (designer vẽ 13/12)

- Ba glyph `f_t`, `t_t`, `t_f` lấy nguyên từ hàng 2 (đường chân y 808). Hai chữ đứng sát nhau, thân
  chữ trước chạm thân chữ sau, thanh ngang nối liền.
- **`T_T`** lấy từ chữ mẫu LATTE ở hàng 2: hai T cách nhau 96 nên hai thanh nối thành một thanh 232,
  hai thân cách nhau 40. Lề trái và phải theo T. **TT nằm trong `dlig`** (chữ ghép tuỳ chọn), không tự bật:
  người dùng bật Discretionary Ligatures trong InDesign / Illustrator / Figma, hoặc CSS `font-variant-ligatures: discretionary-ligatures`.
- Bật bằng tính năng **`liga`** (mặc định bật trong trình duyệt và phần mềm dàn trang). Advance 535 u,
  hẹp hơn hai chữ rời (600 u) 65 u. Lề trái theo chữ đầu, lề phải theo chữ sau.

## R16 · Kerning (13/12, chỉnh theo nghiên cứu font display)

Code: `tools/kern.py`, chạy trong `build.py`. Kết quả: `out/kern.json`, `out/kern.fea`. Nghiên cứu: `docs/02-kerning-research.md`.

- **Đo:** cắt mỗi glyph thành lát ngang 10 u. Ở mỗi lát mà cả hai chữ đều có mực, khe = trắng phải chữ trước
  + trắng trái chữ sau. Khe bị chặn ở (khe nhỏ nhất của cặp + 60 u). Khoảng trắng của cặp = trung bình khe.
  Chuẩn: HH (50 u) cho cặp có chữ hoa / số / dấu; nn (60 u) cho chữ thường + chữ thường.
- **Chỉ xoá một phần khoảng trắng thừa:** kern = −β × (đo − chuẩn), **β = 0.6**, cặp có dấu nháy **β = 0.5**.
  β đo từ 12 font display hẹp (Anton, Bebas Neue, Oswald, League Gothic …): trung vị 0.55–0.66 ở cặp chữ hoa.
  Bản đầu (β = 1, xoá hết) kern sâu gần gấp đôi các font này (To −115 so với −50 … −70).
- **Không kern:** chữ thường + chữ thường (các font tham chiếu: ov vo ry ky yy gần như 0), số + số (74 ≈ 0),
  chữ thường đứng trước chữ hoa / số, dấu câu + dấu câu.
- Chỉ kéo vào, |kern| ≥ 10 u, tối đa 120 u, làm tròn bội số 5 về phía rộng.
- **Chặn va chạm (đo 2D):** sau kern, mực cách nhau ≥ 36 u, và ≥ 60 u nếu một bên là dấu thanh / dấu mũ.
  Vì vậy Tố −45 trong khi To −70.
- **R16b ươ / ƯƠ (designer 13/12):** râu không đẩy chữ sau ra xa. kern ư→ơ = advance u − advance ư (−70 u), nên
  khoảng thân ư → ơ bằng u → o. Chỉ nới lại nếu mực chạm nhau (< 20 u); hiện không cặp nào phải nới.
- **R16c TT (designer 13/12):** khi không bật `dlig`, hai thanh T chỉ cách 15 u nên trông dính. Cặp TT kern **+15 u**
  (hai thanh cách 30 u).
- **Lớp:** theo chữ gốc (À Á … chung lớp A); Ơ Ư ơ ư, Đ đ là lớp riêng; ngoại lệ glyph–glyph cho chữ có dấu.
- Hiện có **2059 cặp theo lớp, 339 ngoại lệ**. Ví dụ (u), so với dải của font tham chiếu (chuẩn hoá về cap 690):

| Cặp | TUDO | Font tham chiếu |
|---|---|---|
| AV | −20 | −9 … −38 (Barlow −75) |
| To | −70 | −12 … −70 |
| LT | −80 | −20 … −81 |
| LY | −80 | −19 … −87 |
| PA | −40 | −2 … −38 |
| P. | −120 | −52 … −146 |
| T. | −60 | −17 … −85 |
| Yo | −55 | −16 … −58 |
| KO | −30 | −14 … −21 |
| OA AO | −15 | 0 … −19 |

## R17 — Latin mở rộng (tools/latin.py)

- Dấu Latin lấy từ dấu Việt đã dựng: mũ (W 83 px), sắc 57 × 38, trăng, ngã; caron = mũ lật dọc; macron W × 17;
  hai chấm 36 × 36 cách 16; vòng ring nét 17; dblac hai nêm 28 × 41 cách 12; chấm trên 56 × 36 (thường: đúng độ cao chấm i).
- Móc dưới cùng ngôn ngữ đuôi j: góc ngoài bo r 17–18, góc trong vuông, nhát cắt phẳng, nét 18 / 17.
  Ogonek: mép phải = mép mực phải của chữ ở chân (A: giữa chân phải), đuôi quẹo trái. Cedilla: dưới tâm thân t / T
  (đo ở y 90–110), không thì tâm chữ. Phẩy dưới cùng chỗ. ď ľ ť Ľ: phẩy trên cách thân 14 px.
- Æ (bản designer vẽ): chân trái dày 134 u, nghiêng 149 / 690 (dốc hơn A); thân E từ 239 u, mép phải 544 u; lòng tam giác giữa mép trong chân và thân E, đỉnh ở 486 u (= đỉnh lòng A); thanh phần A = thanh A 105–225 u.
- œ: o nguyên + e ở 94 px; vách phải o và vách trái e chồng nhau → khấc chữ V đối xứng ở đỉnh / chân (bản cũ cắt o thẳng đứng ở 94.5 px để lại vách dựng cao 216 u, o đọc thành c). Proof: `proof/AE-oe.png`.
- æ (theo Paytone One): ɑ giữ thân phải thẳng; e dời phải, cực trái e đặt ở giữa thân a → vòng cong e lộ từ mép phải thân, khấc ở đỉnh và chân. (Đã thử ə xoay 180° theo Montserrat Alternates / Urbanist, không dùng.) Proof: `proof/ae-research.png`, `proof/ae-lc.png`.
- Chữ mới: ı ȷ Æ Œ æ œ Ø ø Ł ł Ħ ħ Ŧ ŧ Ŋ ŋ ĸ Þ þ ð Ð Ŀ ŀ Ĳ ĳ ſ µ ß ¤, dấu rời ¨ ¯ ˆ ˇ ˘ ˙ ˚ ˜ ˝ ¸ ˛,
  dấu tổ hợp U+0300–030C, 0323 0326 0327 0328 (rộng 0, lớp mark trong GDEF).

## R18 — Làm gọn outline (tools/simplify.py)

Chạy sau phép hợp pathops, trước khi làm tròn về lưới 1 u; mục đích: ít điểm, không điểm thừa, để các master
variable tương thích và nội suy không gãy.

| Bước | Luật |
|---|---|
| contour vụn | bỏ nếu diện tích < 60 u² |
| đoạn cực ngắn | < 3.5 u: bỏ, điểm nối mới là giao hai tiếp tuyến kề (cạnh thẳng / nhát cắt giữ hướng) |
| cong phẳng | tay cầm lệch dây cung < 0.5 u → đoạn thẳng |
| thẳng hàng | hai đoạn thẳng lệch < 0.5 u → một đoạn |
| hai cong nối trơn | lệch tiếp tuyến < 4°, điểm nối không phải điểm cực → một cong (giữ hướng tay cầm hai đầu), chỉ nhận nếu sai lệch ≤ 1 u |
| giữ lại | điểm cực ngang / đứng, mọi góc sắc có chủ ý, điểm nối thẳng–cong |

Kết quả lần đầu: 12 474 → 12 049 điểm; 0 đoạn < 4 u, 0 cong phẳng, 0 điểm thẳng hàng, 0 tự cắt;
sai lệch hình lớn nhất 143 u² (bậc 1–2 u cũ ở J £ e được làm phẳng). Proof: `proof/simplify-r18.png`.

---

## R19 — Variable weight Light 300 → Bold 700 (tools/weight.py, tools/variable.py, 13/12)

Bản vẽ Figma là **Bold 700** (đổi tên từ Regular). Master **Light 300** sinh từ chính outline Bold, giữ
nguyên cấu trúc điểm (master tương thích). Mẫu của designer: à Light ≈ nét bụng 65 u, thân 70 u.

| Luật | Số đo |
|---|---|
| Độ dày đích | F(t) = min(t, 70·√(t/140)): thân 140 → 70, thanh 120 → 65, chéo 182 → 80, dấu 42.5 → 39 |
| Đo nét | đĩa nội tiếp (EDT trên lưới 1 u), trung vị 5 mẫu mỗi đoạn |
| Chiều cao | cap 690, x 520, chân 0, overshoot, descender cố định: viền nằm trên đường kẻ không dời; nét ngang có đối diện là đường kẻ thì lùi cả phần t − F |
| Dời viền | mỗi phía (t − F)/2, theo pháp tuyến; chỉ dời điểm trên đường, tay cầm giữ hướng, co giãn theo hộp đoạn |
| Nhát cắt đầu nét | đoạn thẳng hai đầu góc lồi, t ≥ 0.6 L, cạnh kề dài hơn → đứng yên (tầm với đuôi / tay / dấu cố định) |
| Khấc | đoạn < 70 u có một đầu lõm → giữ nguyên vectơ khấc Bold (sâu cố định mọi weight), neo ở đầu nằm trên cạnh ghim |
| Góc lõm nhọn (nách R K, đỉnh lòng A V) | chỉ đi tới khi còn cách viền khác độ lùi của viền đó + 36 u; mọi góc ≤ 3·d |
| Chống tự cắt | đoạn cắt nhau (không kề) → đỉnh hai đầu kéo về Bold × 0.6 mỗi vòng, tối đa 8 vòng (mũi { }, lòng f_t) |
| Spacing | sidebearing Light = Bold + 8; chữ ghép lấy dịch / advance của chữ gốc NFD; dấu rộng 0 căn giữa |
| Trục | wght 300–700, mặc định 700; avar theo thân H: 300 → 70, 400 → 87, 500 → 105, 600 → 122, 700 → 140 |
| Static | Light, Regular, Medium, SemiBold (instancer) + Bold (build.py) |

QA `tools/qa_weight.py` (W1 tự cắt, W2 chiều contour, W3 diện tích mực tăng đơn điệu, W4 chiều cao, W5 thân H
theo bảng): 21 đạt · 0 lỗi. Proof: `proof/weights.png`. Còn để ngỏ: N V W ở Light còn hơi nặng (nách giới
hạn), master Light chưa đưa lên Figma để designer chỉnh tay.

---

## QA (chạy `python3 tools/qa.py` sau mỗi lần build)

| Mã | Kiểm tra |
|---|---|
| Q1 | Có đủ 134 nguyên âm tiếng Việt có dấu, Đ đ, A–Z, a–z và 0–9 |
| Q2 | Cap 690, x-height 520, đường chân 0, overshoot tròn trong khoảng 0–8 u |
| Q3 | Dấu không chạm chữ gốc, các dấu chồng không chạm nhau (giao diện tích = 0) |
| Q4 | Contour đúng chiều TrueType, đã gộp hết chồng hình |
| Q6 | Đủ 68 dấu câu và ký hiệu của R12 R14, có U+00A0 U+00AD |
| Q7 | Mọi bản `.case` có trong `case`; `liga` có f_t t_t t_f; `dlig` có T_T (và `liga` không có); có `calt` |
| Q8 | Kerning: 14 cặp kinh điển có kern; chữ có dấu sau T Y V W P F L A " ‘ “ ( [ / không chạm (R16) |
| Q5 | Advance > 0, không glyph nào có lề âm quá 30 u (trừ râu, thanh Đ đ, dấu nặng ỵ và móc j) |

Ngoài các kiểm tra tự động, cần nhìn tận mắt `proof/specimen.png`: nhịp HOH / non, cụm dấu chồng
trên chữ thường, ơ ư ở cỡ nhỏ, và ỵ.

## Việc còn mở

1. Duyệt 134 chữ có dấu dựng theo R9, nhất là dấu chồng trên chữ thường.
2. Vẽ đ trong Figma (hiện dựng theo R11) và quyết độ cao f (R8).
3. Duyệt hoặc vẽ lại các dấu câu và ký hiệu còn dựng theo luật (R12 R14), nhất là `? ~ ¥ ¶`. Phần còn thiếu ghi ở cuối R14.
4. Duyệt kerning (R16) bằng mắt, nhất là T / Y / V / W với chữ thường có dấu.
5. Thêm GPOS mark / ccmp để gõ dấu tổ hợp (NFD) cũng ra chữ dựng sẵn.
6. Họ chữ (weight khác) nếu cần. Hiện chỉ có Regular.

## R21 — Weight dựng lại theo luật (13/12, thay R19 gọt viền / R20 co cây)

Designer: "nếu tìm ra [nguyên lý vẽ] thì vẽ lại các weight khác sẽ chính xác hơn". Cách làm như Dinh Tuong:
mỗi weight được DỰNG LẠI từ phép dựng có tham số (`tools/construct.py`), không gọt từ Bold.

| Bảng nét (u) | 300 | 400 | 500 | 600 | 700 |
|---|---|---|---|---|---|
| Thân V | 70 | 87 | 105 | 122 | 140 |
| Thanh / nóc–đáy vòng B (Bold 120) | 63 | 77 | 92 | 106 | 120 |
| Thanh e E (Bold 90) | 52 | 61 | 71 | 81 | 90 |

- R21a: mọi nét t → F(t) = t·(thân/140)^√(t/140); thân giảm đúng tỉ lệ, nét mảnh giảm chậm hơn, mọi nét giảm đơn điệu.
- R21b: phép dựng Bold (từ cây Figma 2516:10349): thân 56 px; vòng = elip (kx 0.819, o 0.685, vòm n/a 0.845;
  ky 0.540) LOẠI TRỪ viên thuốc thụt V hai bên, B trên dưới; khấc = mảnh thân rộng 0.73 V, đầu vát 0.57 V → 0.73 V
  sau 0.47 V.
- R21c: đường tâm nét đứng yên, nên chữ hẹp lại đúng phần nét mất đi (chữ hai thân rộng 94 + V px).
  Cạnh trên đường kẻ đứng yên. Khoảng mở e (24 px) cố định.
- R21d: chữ nét cong tự do (s, 2): mỗi điểm neo dời theo nét nó thuộc về: (−d, 0) + (t − F(t))/2 · pháp tuyến vào trong.
  Chỗ nối trơn của Bold giữ trơn.
- Kiểm: ở 700 phép dựng trùng bản Figma (lệch ≤ 12 px² do làm tròn). Bộ chữ kiểm tra n o H O a e s 2 k ×
  5 weight: `proof/control_set.png`.

### R21i–l (2026-12-13)

- **R21i — Bộ dấu weight:** bỏ Light 300 theo yêu cầu designer. Họ chữ còn 400 / 500 / 600 / 700, thân V = 87 / 105 / 122 / 140 u.
- **R21j — Vòng nét đều, lòng giữ hình Figma.** Lòng chữ luôn là viên thuốc như Figma (cạnh thẳng, hai đầu tròn đầy).
  - Vòng ngoài là elip 4 hệ số tay nắm (kx / ky nửa trên, nửa dưới). Ở mỗi weight, máy dò hệ số sao cho độ dày tại mọi điểm quanh vòng (khoảng cách tới lòng) bằng F(độ dày Bold tại điểm đó), với lệch lớn nhất nhỏ nhất (`kfit`).
  - Vòng dựng bằng đường tự do (D, B) chỉnh độ dài tay nắm theo cùng tiêu chí (`hfit`). B chỉ chỉnh vai trên-phải, vai dưới-phải và đáy; eo và mẩu nối chân giữ nguyên.
  - Ở 700 giữ đúng Figma.
  - Lý do: cách cũ giữ elip Bold làm vai vòng thắt lại khi chữ mảnh (O ở 300: vai 19 so với nóc 25 và thân 28).
- **R21k — Khớp giữa của 3:** eo nét phải (từ mép lòng x 94 ra ngoài) = F(33). Đáy vòng trên và nóc vòng dưới chồng thêm cho tới khi đủ eo. Đầu phải thanh = 94 + 0.85 eo.
- **R21l — Chéo 4:** chéo chạm mép trên thanh ở mọi weight. Đầu trái thanh bằng góc dưới-trái của chéo (như Z).
- **R21m — Góc bo co theo độ dày nét:** bán kính mọi góc bo (fillet) = bán kính Bold × V/56.
  - Bụng cong nối khối tay với chân k / K: 34 × 33. Góc bo trong ở nách chân: 3.3–4.2.
  - Góc bo bụng số 5: ngoài 70, trong 20.
  - Ở weight mảnh, nóc khối nối có thêm đoạn phẳng giữa tay và bụng cong.
- **R21n — Đuôi Q:** mép trái đuôi đi từ góc thành trái lòng (V, 159) xuống thành phải (x 94) ở đáy lòng (y = 279 − B − 2.9). Lòng giữ nguyên như O, không tô thêm. Độ xéo đuôi đổi theo bề rộng lòng, nên ở weight mảnh có một khe trắng nhọn giữa đuôi và thành phải (designer đã duyệt). Độ dày vuông góc = F(42.1).
- **R21o — Chữ thường:** dựng theo khung dựng hình 2516:10349.
  - **Thân:** mép trái mỗi thân đứng yên (m: 0 / 90 / 180).
  - **Bụng b d p q g, vòm h m u r:** dùng R21j. Cạnh vòng chìm 20k (b p d q g m n u) hoặc 24k (h r) trong thân.
  - **Khấc:** như n / a. Khấc dưới của g rộng 48, miệng 37.5.
  - **Chấm i, j:** rộng V, cao F(36); khe chấm–x-height 20 cố định.
  - **Móc f, t, j:** đầu nét vát (dày 52 ở đầu, 32 ở thân) thành F. Góc bo móc co theo V/56 (R21m).
  - **Móc g:** đáy móc dày F(36) neo descender, lòng móc tròn đầy.
  - **Thanh t, f:** dày F(36), mặt trên ở x-height; thò 20 bên trái, 32 bên phải.
  - **Chéo:** v chồng đáy 28k. w giữ mép chung 94 / 130. x như X. y = v + đuôi. z như Z.
  - **Ngoại lệ nguồn:** f g j t trong khung dựng hình khác nguồn build `figma_2496-1892.json` (bản cũ): g có thêm khấc dưới, góc bo móc khác.

### R21p — ký hiệu theo khung dựng hình (2516:10349)
- **$** = S + hai mẩu thanh dọc F(31) ở tâm lòng (74.5 − d), thò 20 ngoài overshoot.
- **¢** = c (đặt trên chân) + hai mẩu thanh F(31) ở 73.5 − d, thò 20.
- **€** = vòng C rộng 28..268, có chỉnh tay nắm (R21j), cắt ở 192 − d.
  - Hai thanh dày E, khe 20 cố định quanh trục 138.
  - Thanh thò 28 về trái, vào lòng 63.
- **£**: móc là vòng tròn (κ compa) cắt ngang ở 76, lòng viên thuốc.
  - Thân V chạy tới 264; thanh giữa E, tâm 138; chân B.
- **?**: vòng như 8, bỏ góc dưới-trái (dưới 90, trái 75 − d, tức tâm lòng).
  - Thân V từ đáy lòng, khe 20 tới chấm V × V.
  - **¿** = ? xoay 180°, đỉnh ở x-height.
- **§**: vòng giữa (cạnh 48, đỉnh / đáy 40, lòng tròn).
  - Móc trên dùng eo chéo 28.8, cắm vào nóc vòng; móc dưới = móc trên xoay 180° quanh tâm vòng.
  - Mép nét theo đường tâm ± (t − F(t)) / 2.
- **&**: vòng trên (cạnh 48, đỉnh / đáy 40) và chéo \ ngang 52 (đo vuông góc rồi co theo F).
  - Bụng dưới: cạnh 48, đáy 40, tay phải 48.
  - Tay trên mọc từ đáy vòng: mép trên tay = đáy lòng vòng, để khớp không hở ở weight mảnh.
- **@**: vòng tròn ngoài r 141 cố định ở mọi weight, nét F(32) thu vào trong.
  - a nhỏ ở giữa (cạnh 40, đỉnh / đáy / thân 28); đường tâm nét đứng yên.
  - Đuôi là thanh đáy 209 dày F(32); vết cắt vòng cố định.
- Kiểm ở 700: XOR với khung 0–26 px² (trên ~30 000).

### R21q — dấu câu, ngoặc, toán (trước ở symbols.py với số Bold cố định)
- **Nét theo bảng:** thân V, thanh B, thanh mảnh E, chấm V × V. Nét chéo đo vuông góc rồi co theo F.
- **Cố định ở mọi weight:** mọi khe (chấm–thân !, 32; chấm ÷, 24; =, 32; nháy đôi, 19), phần thò, chiều cao nêm nháy 92.
- **Toán:** rộng như số (94 + V), trục 138.
- **© ®:** vòng như @. Chữ nhỏ bên trong: nét đứng F(40), nét ngang F(32) / F(28).
- **Chưa dựng** (đi cùng dấu và chữ Latin mở rộng): ~ ` ´ ₫.

### R21r — { } và # (designer góp ý)
- **{ }:** dấu cũ là ngoặc vuông gắn mấu vát 45°, lệch hệ dựng hình. Dựng lại thành một nét liền:
  - Thân V, đường tâm 68. Tay và mấu dày B.
  - Mọi khúc uốn là cung compa, bán kính ngoài 72 (κ 0.5523); lòng uốn 72 − V / 72 − B.
  - Đầu tay cắt đứng, thò 8 sau cung. Mấu giữa cắt đứng ở x 0.
  - Mép phải ở trục 158 là góc nhọn chủ ý, nơi hai cung ngoài gặp nhau.
- **#:** hai nét đứng nghiêng 13.3° (lệch 56 trên cao 236), dày vuông góc F(40).
  - Thanh ngang F(40), tâm 96 / 180, thò 22 ra ngoài mép nét nghiêng.

### R21s — đ dựng từ d
- đ = g_d giữ nguyên vẹn, cộng thêm một thanh ngang. Mọi thay đổi của d tự đi theo vào đ.
- Thanh: dày E, tâm y −31 (cố định, khe 13 tới nóc bụng ở Bold).
- Thanh chỉ thò sang trái thân: từ x 46 tới mép trái thân x 94, dài 48. Chôn thêm 1 vào thân để không có cạnh trùng khít.
- Khung 2516:11496 lệch 92 px² ở khấc chân, vì bản đ trong khung chưa cập nhật theo d. Lấy d làm chuẩn.

### R21t — dấu tiếng Việt theo khung dựng hình (hàng 2)
- **Một bộ hình dấu** dùng chung cho chữ hoa và chữ thường; khung vẽ dấu hai loại giống hệt nhau.
- **Nét dấu:** dày 17 đo vuông góc ở Bold (sắc / huyền / mũ đo được 16.1–16.2), co theo F(17).
  - Hai mép mỗi nét dời đối xứng về đường tâm.
  - Vết cắt cố định: huyền / sắc cắt đứng ở x 0 / 57; mũ ở x 0 / 83; hỏi cắt ngang ở y 39.
- **Kích thước ở Bold:**
  - huyền / sắc 57 × 38, dốc 20°;
  - mũ 83 × 32.4, đỉnh ở x 42;
  - hỏi 48 × 39;
  - ngã 79.5 × 28.5;
  - trăng 79.2 × 31.8;
  - nặng V × F(17), Bold 56 × 17.
- **Móc ơ / ư:** thân F(28), đường tâm 44; tay F(20). Mép dưới 48 cố định, là chỗ chôn vào chữ.
- **Dấu chồng (vị trí cố định ở mọi weight):**
  - Dấu thanh nằm trên dấu mũ / trăng.
  - Huyền và hỏi trên mũ lệch phải (x 26 / 49); sắc trên mũ lệch trái (x 0); ngã giữa.
  - Mũ đặt ở y 35 dưới huyền / sắc / hỏi, ở y 30.6 dưới ngã.
  - Trên trăng: sắc ở x 25, huyền ở x −3 (so với trăng), hỏi giữa, ngã ở x −3.
  - Nguồn vị trí: ầ ấ ắ lấy từ khung; các tổ hợp còn lại lấy từ mẫu cũ, đổi theo kích thước dấu mới.
- **Kiểm ở 700:** XOR với khung 0–6 px² cho dấu đơn. Tổ hợp ấ lệch 36 px² vì đỉnh mũ trong khung ở x 41; chuẩn giữ x 42.
- **Ký hiệu ASCII:** ` ´ dùng chính dấu huyền / sắc. ~ là sóng dấu ngã phóng 1.9 lần, nét F(32.3), tâm ở trục toán 138.
- **Vị trí móc** (`horn_place`, designer 13/12: "dấu ư luôn bám sát mép u như bản bold, không lệch xuống; ư và ơ cao bằng nhau"):
  - Ư / ư: mép trái thân móc trùng mép phải chữ ở mọi weight.
  - Ơ / ơ: mép phải thân móc cách mép phải chữ 1.
  - Đáy móc = đường chữ hoa / x-height + 20, cố định ở mọi weight, nên móc của ơ và ư (Ơ và Ư) luôn cao bằng nhau.

### R21u — logomark (khung 2516:14769) → U+E000
- **Hình:** hai cung vành khăn đối xứng (nửa dưới = nửa trên xoay 180°).
  - Nét ở giữa dày 56.6, xấp xỉ thân V Bold; khe giữa hai cung 11.3; tổng 193.5 × 172.
- **Vị trí:** đỉnh 82.5 dưới đường chữ hoa, đáy 21.5 trên chân, tức tâm ≈ tâm x-height.
- **Bản thường U+E000:** 193.5 × 172, tâm ≈ tâm x-height (khung, trước khi đổi cỡ).
- **Bản hoa U+E001:** 265 × 235 = bản thường × 1.366 (khung 2516:14769 sau khi đổi cỡ).
  - Canh giữa chữ hoa: đỉnh 21 dưới đường chữ hoa, đáy 20 trên chân.
  - Tính năng `case` đổi E000 → E001.
- **Weight:** logo KHÔNG mỏng theo weight; giữ một hình ở 400–700 để giữ nhận diện thương hiệu (designer quyết, 13/12).

### R21v — Đồng bộ khung dựng hình (tải lại 2516:10349)

- **Nút mới thay nút cũ:** a b e g ¢ § thành một outline; f t, & £ € giữ cấu trúc.
  - XOR ở 700 so với khung: a 0.2, b 0, e 0, f 0, t 0, ¢ 0.5, & 4.4, € 0, £ 26.5 (không đổi).
- **g:** lòng móc là nửa vòng tròn r 19, đối xứng (56..94, từ 230 xuống đáy 249). Vai ngoài vào móc từ 211.
  - XOR 12.1: vai được giữ thẳng đứng ở x 150, khung lệch 0.54.
- **§:** góc ngoài hai móc là cung compa κ 0.5523 (r 58.6 bên phải, r 55 bên trái). Lòng móc là nửa vòng r 19, đỉnh 37. XOR 0.4.
- **Sừng ơ ư Ư:** góc ngoài là cung tròn r 30 (κ 0.5523). XOR 0.

### R21w — Chữ ghép ft tt tf TT

Nguồn: khung 2516:10349. ft tt tf ở hàng 2; TT ở chữ mẫu LATTE, nút 11376 / 11380. XOR ở 700 = 0 cho cả bốn chữ.

- **ft, tt, tf: hai chữ đơn, không vẽ lại.**
  - Mép trái thân chữ sau trùng mũi cờ chữ trước, gốc cách nhau 94 − 2d.
  - Hai thanh ngang chồng nhau 14, liền thành một dải.
  - ft và tf có một lòng kín nhỏ giữa hai thân, giống khung.
- **ft ở weight nhẹ:**
  - Cờ f mỏng đi (dày F(52)), nên đáy cờ lên cao hơn đỉnh t (−45).
  - Thân t vươn lên cho đoạn chồng với cờ giữ 11 như Bold: đỉnh thân t = min(−45, −86 + F(52) − 11).
- **TT:**
  - Mép trái thanh T2 trùng mép phải thân T1, gốc cách V + 40.
  - Khe giữa hai thân cố định 40; thanh liền một dải.
  - TT là chữ ghép tuỳ chọn (dlig), theo R13.

### R21s (bổ sung) — đ

Trong khung, đ (11496) nay cùng cấu trúc với d (10876): cùng thân, cùng nhóm bụng, thêm thanh 48 × 36 ở x 46..94.

- **Luật dựng:** đ = d ∪ thanh (rộng 48, dày E, tâm ở −31).
- **Kiểm tra:**
  - Ở 400–700, đ − d đúng bằng diện tích thanh, còn d − đ = 0.
  - XOR với khung = 0.

### R22b — dấu phẩy: đuôi mỏng (13/12)
Góp ý: "đoạn nét mỏng hơi dày làm không nhìn rõ được nét". Đuôi `,` (và `;`) vẫn là
hình bình hành dốc 22/44 từ góc phải chấm xuống −44, nhưng bề ngang ở Bold 42 → **28 px
(½ V)**, các weight khác theo `slant_w`. Dày vuông góc ≈ 0,45 V (trước 0,67 V).
Dấu phẩy dưới (Ș Ț Ģ Ķ…) vẫn dựng từ nêm `’` thu 0,56 — không đổi.

### R22c — cedilla / ogonek dựng từ dấu hỏi (13/12, khung 2541:14794 ţ · 2541:14805 ų)
Góp ý: "Nó phải giống dấu hỏi chứ ta?" → "dấu hỏi có thêm đoạn nối" → "2 mẩu mới". Bỏ móc cũ (giống số 5).
Gốc chung: dấu hỏi (HOOK_M, nét 17 theo weight), đoạn chéo kéo dài từ vết cắt y 39 tới **y 48**.
- `¸` Ç ç Ş ş Ţ ţ, `̧` — **lật dọc** + **đoạn nối gập chữ V**: hai mép song song, dốc dx/dy 0,87
  (≈ đối xứng đoạn chéo), cao 20,4 → tổng cao 68,4. Vết cắt ngang **cắm vào chữ 2 px** như ogonek (khung đặt dưới chân 2,67 — designer: "cho móc dính vào chữ").
  Tâm vết cắt = tâm mực 40 px chân chữ + 2,9. Ở 700: ţ XOR 7,0 px².
- `˛` Ą ą Ę ę Į į Ų ų, `̨` — **xoay 180°**, không gập: vết cắt ngang ở y 48, cắm vào chữ 2 px.
  Đầu nét vượt mép phải mực ở đường chân 4,15 (Ą: giữa chân phải + 9), không vượt mép phải thân chữ
  quá 4,15 (Ę dời trái). Ở 700: ų XOR 4,3 px².
- interp_qa còn báo ˛ / ̨ (tỉ lệ 3–4) — render 400…700 từng 50: nội suy mượt; cờ giả do hình mảnh dời chỗ.

### R22d — phẩy dưới / phẩy ngược = dấu phẩy mới (13/12)
Góp ý: "Chưa đổi dấu mới?". Ș ș Ț ț Ģ Ķ ķ Ļ ļ Ņ ņ Ŗ ŗ và `̦` dùng **chính dấu `,` (R22b: chấm vuông + đuôi
½ V)** thu nhỏ đều theo tỉ lệ F(36) / V (chấm rộng F(36)), đỉnh chấm dưới đường chân 16 px, chấm canh tâm thân.
ģ: dấu phẩy đó xoay 180° trên đầu. (Thay cho nêm `’` thu 0,56 trước đây; ď ľ ť Ľ vẫn dùng nêm `’`.)
Cedilla R22c: vết cắt cắm vào chữ 2 px (designer: "cho móc dính vào chữ").

### R22e — locl Romania / Moldova (13/12)
`languagesystem latn ROM / MOL`, `feature locl`: Ş ş Ţ ţ (móc, kiểu cũ) → **Ș ș Ț ț** (phẩy dưới).
S / T + U+0327 được HarfBuzz ghép NFC thành Ş Ţ rồi đổi theo luật trên. Tiếng Thổ (tr), Gagauz và mặc định giữ móc.
Kiểm: HarfBuzz ro / mo → uni0218 uni0219 uni021A uni021B; tr / dflt → Scedilla scedilla uni0162 uni0163
(TTF tĩnh và variable); trang review có dòng so `lang="tr"` / `lang="ro"`.

### R22f — cedilla / ogonek cập nhật (13/12, khung 2541:14794 ţ · 2541:14812 ų) — ghi đè hình R22c
Móc = dấu hỏi nét 22 (đậm hơn dấu hỏi trên), **xoay ~14,4°** để đầu nét cắt đứng, đáy ngang.
- `¸` (Ç ç Ş ş Ţ ţ, `̧`): có đoạn nối; vết cắt ngang cắm vào chữ 6,7 px; tâm vết cắt = tâm mực 40 px chân + 7,7.
- `˛` (Ą ą Ę ę Į į Ų ų, `̨`): không đoạn nối; vết cắt ngang cắm 1,5 px; đầu nét vượt mép phải mực ở chân 1,4
  (Ą: giữa chân phải + 9); không vượt mép phải thân quá 1,4 (Ę dời trái).
- Toạ độ Bold lấy nguyên từ khung (CED_M / OGO_M trong glyphset); weight khác: cặp điểm hai mép nét dời về nhau
  theo F(22) / 22 (cedilla: (0,7) (1,6) (2,3) (8,9), điểm gập trong theo vết cắt; ogonek: (0,4) (1,2) (5,6)).
- Ở 700: ţ XOR 2,8 px², ų XOR 0,1 px².

### R22g — móc nối liền vào chữ, không hở / khấc (13/12)
Góp ý: "móc dưới chữ u và U có hở nét", "kiểm tra lại các móc có bị khấc khi nối vào không".
1. Vết cắt móc phải nằm gọn trong mực chữ ở hàng trên cùng: lòi khỏi thân thì dời ngang vào (Ţ 400: thân hẹp hơn).
2. Chưa chìm hết thì kéo dài hai mép móc lên (đúng hướng mép) từng 0,5 px tới khi vết cắt chìm trong chữ.
3. Phần móc nằm **trên đường chân mà ở ngoài mực chữ thì cắt bỏ**: khấc chân thân u / a giữ nguyên, móc bắt đầu
   ngay đường chân — không còn mẩu móc chen vào khấc (gãy ở 400–600). Ở 700 góc móc trùng chân khấc như khung.
Kiểm: phóng 14× chỗ nối Ç ç Ş ş Ţ ţ Ą ą Ę ę Į į Ų ų ở 400 / 500 / 700.

### R22i — lấp khe nhọn ở chỗ nối móc dưới (19/12)
Góp ý (ảnh Ų): "lỗi glyph". Móc ˛ / ¸ cắm vào đáy tròn (U u, bụng e, c, s …) để lại hai khe trắng nhọn giữa mép móc và
đường cong đáy chữ — chỗ nối thắt lại như dính một điểm.
1. Ở chỗ nối, lấy **bao lồi** của phần móc và phần mực chữ ngay trên nó (x trong bề ngang đầu móc ± 0,45 bề ngang đó),
   trong dải từ 12 px trên đường chân tới đáy mực chữ ở vùng đó; hợp dải này vào glyph. Hai khe nhọn thành một mặt
   vát liền từ đường cong đáy chữ xuống móc. Chữ đáy phẳng (E I A …) không đổi: dải dừng đúng ở đáy mực.
2. Chữ có khấc chân thân có chủ ý (u a — R22g): chỉ lấp phần dưới đường chân, khấc giữ nguyên.
3. Áp cho cả hai family, mọi weight, thẳng và nghiêng (móc dựng trước khi xiên).
Kiểm: render phóng to Ą ą Ę ę Į į Ų ų Ç ç Ş ş Ţ ţ ở 400 / 700; số contour mỗi glyph = 1 (không mẩu rời).

### R22h — dấu xa chữ thêm 4 px (13/12)
Góp ý: "cho dấu xa chữ thêm 1 chút". R22a ghi đè: dấu hoa cách đường hoa **13 px** (trước 9), dấu thường cách
đỉnh vượt x **8 px** (trước 4). Áp cho mọi dấu trên (Việt + Latin: ¨ ˚ ˇ ¯ ˝ ˙, ģ). Dấu dưới không đổi.
usWin tính lại từ chồng dấu cao nhất sau build.

### R16d — ư ơ Ư Ơ + chữ sau = như u o U O (13/12)
Góp ý: "kerning ư ơ với chữ sau hơi xa — giữ như u và o". Mọi chữ có râu (kể cả có dấu) + mọi chữ / dấu câu sau:
kern = kern(gốc, sau) + (advance gốc − advance chữ râu) → khoảng thân → chữ sau bằng u / o. Chỉ nới khi râu / dấu cách
mực chữ sau < 20 u (HORN_GAP, như R16b ươ). Còn nới (râu chạm đầu thân): ưn ưm ưi ưl ưh ưk ưb ưr +20 (400) … +40 (700);
ưt ưy ưv ưx +35…55; ƯT ƯV ƯY ƯỪ+dấu câu +40…70. ơ / Ơ gần như trùng o / O (trừ ơ? ơ) ƠY).

## R23 — hai family: ZenDS Display · ZenDS Sans (13/12)
Góp ý: "thử thêm bộ dấu mới. Đặt tên là ZenDS Sans. Bộ hiện tại đặt tên là ZenDS Display" (khung **2541:14824**).
- Chữ dùng chung; chỉ khác bộ dấu. `python3 tools/build_r21.py display|sans` → `ZenDSDisplay-*` / `ZenDSSans-*`,
  `ZenDSDisplay[wght]` / `ZenDSSans[wght]` (version 0.300). Tên cũ TUDO bỏ. `construct.set_style()` đổi bộ dấu.
- Dấu Sans: nét **27** (vuông góc) ở Bold → F(27); hai mép mỗi nét dời đối xứng về đường tâm như R21t.
  Sắc / huyền: thanh dốc 20,1°, cắt đứng, hộp 57 × 48. Mũ: chữ V ngược 83 × 42,4, hai đầu cắt đứng. Trăng: cung
  94,5 × 38,7, đầu cắt vuông góc. Ngã: sóng 100,3 × 38,9. Hỏi: móc 56,4 × 57,6 cắt ngang chân. Nặng: V × F(27).
  Râu giữ như Display. Ngang ¯ / ˝: nét F(27). ¨ ˚ ˙ giữ như Display.
- Tổ hợp (theo khung, gốc trên-trái hộp dấu): Ấ sắc (0, 0) mũ (0, 43) · Ầ huyền (26, 0) mũ (0, 43) · Ẩ hỏi (61, 0)
  mũ (0, 48) · Ẫ ngã (0, 0) mũ (9, 40) · Ắ sắc (18,75, 0) trăng (0, 46) · Ằ huyền (19, 0) trăng (0, 46) ·
  Ẳ hỏi (19, 0) trăng (0, 51) · Ẵ ngã (0, 0) trăng (3, 43). Chữ thường dùng cùng tổ hợp.
- Khe dấu–chữ theo từng dấu (px, khung): hoa sắc / huyền 4 · mũ 4,6 · trăng 5,3 · ngã 11,5 · hỏi 12,4;
  thường mũ (và sắc / huyền / trăng) 10,6 · hỏi 10,4 · ngã 14,1.
- Móc dưới Sans: đường tâm nét F(27), hai đầu cắt bằng, nối góc vát nhọn (khung 2541:15773 ţ · 2541:15772 ų).
  Đầu trên chìm trong chữ, tâm 9 px trên đường chân; cedilla x = tâm mực 40 px chân + 5,46; ogonek x = mép phải mực
  ở chân − 12,62 (Ą: giữa chân phải + 9 − 12,62). Phần trên đường chân ngoài mực chữ cắt bỏ (như R22g).
- R14: dấu thò ra lề tối đa 11,8 px (trước 12) để làm tròn không vượt 30 u (Ể Sans: hỏi lệch phải).

### R23b — số 7 theo khung 2541:15059 (13/12)
Chéo 7: tâm (118, B) → **(58, 276)** (trước 68): chân chéo dời trái 10 px, chéo dốc hơn; góc trên-phải chéo vẫn
trùng đầu phải thanh. Áp cho cả hai family. Ở 700 trùng khít khung.

### R23c — tổ hợp dấu Display đo lại theo khung 2516:10349 (13/12)
Góp ý: "ở dấu ẳ, dấu hỏi nên dời qua trái 1 chút" → "phải giống với figma". Ẳ ẳ: hỏi (9, 0) trăng (0, 34)
(trước 15,55 — mẫu cũ). Ẫ ẫ: ngã (1, 0) mũ (0, 32) (trước 1,75 / 30,6). Ẵ ẵ: trăng (3, 31) (trước 29,6).
Sans giữ đúng khung 2541:14824 (Ẳ hỏi 19).

### R16e — kerning: chữ thường, số, dấu câu bản hoa, khe 26 u (13/12)
Góp ý: "QA QC lại hết kerning số, tham khảo kerning số các font khác", "kerning BA hơi xa", "ko, ke, ka… hơi xa".
Đo 6 font tham chiếu (Inter Display, Big Shoulders, Bricolage Grotesque, Instrument Sans, Work Sans, Outfit — Bold,
đơn vị /1000): BA 0…−25 · ko −10…−38 · xo −13…−43 · vo 0…−18 · 74 −32…−95 · 47 −18…−50 · 41 −18…−52 · 70 −9…−26 ·
7. −60…−142 · .1 −20…−108 · -7 −28…−129 · 7/ −70…−117. Big Shoulders (hẹp như ZenDS) gần như không kern số.
1. Thường + thường và số + số được kern như mọi cặp (β 0,6, chỉ kéo vào) — trước đây bỏ hẳn.
2. Dấu câu bản hoa (- – — ( ) [ ] / : ; « » … .case, do calt đổi cạnh chữ hoa / số) có profile riêng → -7 (1) 7/4
   được kern (trước đây 0 vì kerning chỉ có cho bản thường, không bao giờ gặp cạnh số).
3. Khe mực tối thiểu sau kern 36 → **26 u** (tiền lệ ≥ 26); BA bị chặn ở 36 → giờ kéo vào được.
4. Font chưa có tnum: số mặc định là số tỉ lệ nên kern số không làm lệch cột (nếu cần bảng số thì thêm tnum sau).

### R23d — dấu Sans xa chữ thêm 4 px (13/12)
Góp ý: "dời dấu của sans xa chữ ra". Mọi khe dấu trên của Sans (R23) + 4 px, giữ chênh lệch giữa các dấu:
hoa sắc / huyền 8 · mũ 8,6 · trăng 9,3 · ngã 15,5 · hỏi 16,4; thường mũ / sắc / huyền / trăng 14,6 · hỏi 14,4 ·
ngã 18,1. Dấu dưới không đổi. usWin tính lại sau build.

### R23e — Sans: hỏi xa trăng hơn, hỏi trên mũ cao bằng hỏi trên trăng (13/12)
Góp ý: "cho dấu hỏi xa dấu ă ra một chút, nâng dấu hỏi ở dấu ô cao bằng nó luôn". Ẳ ẳ: trăng (0, **55**) (trước 51)
→ khe hỏi–lòng trăng 7,3 → 11,3 px. Ẩ ẩ Ổ ổ Ể ể: mũ (0, **51,65**) (trước 48) → đỉnh hỏi bằng đỉnh hỏi trên trăng
(lệch ≤ 0,4 px: khe hoa trăng 9,3 / mũ 8,6).
"Dời cho cả sans và display" — Display: Ẳ ẳ trăng (0, **38**) (trước 34, +4 px); Ẩ ẩ Ổ ổ Ể ể mũ (0, **37,45**)
(trước 35) → đỉnh hỏi trên mũ bằng đỉnh hỏi trên trăng (trăng cao 31,83, mũ 32,38).

### R23f — dấu Sans: +4 → +2 px (13/12)
Góp ý: "giờ dấu của sans lại xa chữ quá". R23d ghi đè: khe dấu trên Sans = khung + **2 px**: hoa sắc / huyền 6 ·
mũ 6,6 · trăng 7,3 · ngã 13,5 · hỏi 14,4; thường mũ / sắc / huyền / trăng 12,6 · hỏi 12,4 · ngã 16,1.

### R23g — Sans: dấu mũ thấp xuống 2 px (13/12)
Góp ý: "cho dấu ô thấp xuống 1 chút". Khe mũ Sans: hoa 6,6 → **4,6**, thường 12,6 → **10,6** (px, đã gồm +2 R23f).
Ấ Ầ Ẫ (và thường) thấp theo mũ. Ẩ Ổ Ể: mũ (0, **53,65**) → dấu hỏi giữ nguyên độ cao, vẫn bằng hỏi trên trăng (R23e).
Display không đổi.

### R23h — Sans: dấu mũ chữ thường thấp thêm 2 px (13/12)
Góp ý: "dấu ô sans chữ thường thấp xuống". Khe mũ thường 10,6 → **8,6** px (hoa giữ 4,6). ấ ầ ẫ thấp theo.
ẩ ổ ể: tổ hợp riêng cho chữ thường `circ+hook.lc` mũ (0, **55,65**) → hỏi giữ độ cao, vẫn bằng hỏi trên trăng.

### R23i — Sans: sắc trên trăng sang phải, huyền sang trái 4 px (13/12)
Góp ý: "dời dấu sắc trên dấu ă qua phải 1 chút, dấu huyền thì qua trái". Ắ ắ: sắc (**22,75**, 0) (trước 18,75);
Ằ ằ: huyền (**15**, 0) (trước 19). Trăng giữ nguyên.

### R24 — Cyrillic dựng thử theo luật (13/12) — chờ duyệt
Yêu cầu: "dựng thử toàn bộ Cyrillic theo luật đi". Code: `tools/cyrillic.py`, gọi trong `glyphset.latin()`. Cả hai family,
mọi weight. Phủ U+0400–045F + Ґ ґ (98 ký tự). Không có nét tay: mọi phần lấy từ module Latin sẵn có.
- **Dùng lại chữ Latin** (cùng outline): А В Е К М Н О Р С Т Х Ѕ І Ј, а е о р с у х ѕ і ј; ћ = ħ.
- **Dấu** qua `accent()` như tiếng Việt: Ё Й Ѓ Ќ Ў Ї Ѐ Ѝ (và thường; ї dùng ı).
- **Thân + thanh** (V, B như H / E): Г Ґ (cờ lên trên ascender / x-height) П Ц Ш Щ Џ Н-họ; Ц Щ Д Џ đuôi xuống dày V, sâu 50.
- **И** = N lật; **Я** = R lật (thường dựng lại: thân + bụng + chân chéo, chéo theo `slant_w`); **Ж** = K + K lật quanh tâm thân.
- **Bụng mềm** (Ь Ъ Ы Б Љ Њ в): một module bụng = nửa phải `ell4` κ (0,6851; 0,552) + lòng pill bo 60, thân V; Ы thêm thân V.
- **З**: hai bụng không thân, đầu nét cắt đứng ở x 34, bụng trên hẹp hơn 10; eo cắt lùi 24 (khe cắt cao B + 80 để không sót mảnh).
- **Э Є**: vòng C / c, thanh giữa dày B. **Ю**: thân + thanh + O. **Ч**: U cắt + thân.
- **Ф**: thân suốt (thường lên ascender, xuống descender) + vòng hai lòng (lòng pill rộng 30).
- **У**: chéo phải suốt tới chân; chéo trái gặp ở 0,64 chiều cao, cắt theo mép phải chéo phải (không lòi gai).
- **Ћ Ђ ђ**: h / ħ + thanh; Ђ ђ móc = phần dưới j.
- Spacing: sidebearing theo họ (thẳng / tròn / chéo) như Latin; kerning tự sinh theo R16e (chưa tinh chỉnh riêng Cyrillic).
- Còn để ngỏ: hình chữ thường kiểu Nga (б в г д к л … đang theo dáng hoa thu nhỏ — kiểu "small-cap" như Latin của bộ), Л dạng Bulgaria hay dạng chéo, locl BGR/SRB.

### R24a — З dùng số 3 (13/12)
Góp ý: "sao không dùng số 3 đang có". **З = số 3** (cùng outline). **з** = công thức g_3 dựng ở vùng x-height (65 → 279):
vị trí vòng / thanh co theo chiều cao, nét V B và eo F(33) giữ bảng nét; nhát cắt đầu nét neo theo lòng
(trên = tâm lòng − 0,35 r, dưới = tâm lòng + 0,34 r — đúng tỉ lệ ở số 3) để không có bậc ở lòng nhỏ.
У: tay trái cắt theo mép phải chéo phải (bỏ gai ở khớp). ј nằm trong ngoại lệ Q5 như j.

### R24b — Chữ thường Cyrillic theo module chữ thường (13/12)
Góp ý: "làm chữ thường kiểu Nga đi". Chữ thường Nga đứng (không phải dạng Bulgaria / nghiêng) giữ cấu trúc
б в г д ж з и к л м н п т ш щ ь…, nhưng nay dựng bằng **module chữ thường Latin** thay vì hoa thu nhỏ:
- **ь ъ ы љ њ**: thân từ x-height tới 183 + **khấc chân** (như b); bụng = vòng b (`_bowl_l`: elip 20k…W, κ 0,8446 / 0,5402,
  lòng viên thuốc) hạ nóc xuống 0,384 x-height. ы: bụng hẹp hơn 12, thân thứ hai cách bụng 26.
- **в**: b hai tầng: thân 53…183 + khấc nóc + khấc chân; tầng trên hẹp hơn 12, eo ở 0,46 x-height, nét giữa dày B.
- **я** = p lật: thân từ 31 + khấc nóc, bụng vòng b tới 0,58 x-height, chân chéo theo `slant_w`.
- Đã theo module từ trước: **ч** (u dời lên), **к ж** (k), **з** (số 3, R24a), **є э** (c), **ю** (o), **б** (o), **у** (y), **ћ ђ** (h).
- Chữ hoa không đổi.

### R24c — л д kiểu chữ thường Nga (13/12)
Góp ý: "làm л và д kiểu chữ thường Nga luôn".
- **л**: chân trái = **j** (thân + móc + đầu cắt) hạ lên cho đáy móc ở overshoot 279, cắt ở x-height; thanh trên dày B;
  thân phải cách chân một lòng n (94 − V), mép phải 188.
- **д**: chân trái **chéo** (chéo của л hoa thu về x-height, `slant_w`), thanh trên, thân phải; đứng trên **đáy dày B thò 20 hai bên**,
  hai đuôi xuống dày V sâu 50 ở hai đầu đáy. (Thử chân móc j cho д: đáy che mất móc, chỉ còn gai đầu móc → bỏ.)
- Chữ hoa Л Д không đổi (Д thẳng hai thân, Л chéo).

### R16f — chữ sau E (13/12)
Góp ý: "kerning của các chữ sau E hơi sát". Lề phải E 5 → **7 px** (bằng lề chữ tròn; H 10, F giữ 5).
E (và Е Cyrillic, mọi chữ có dấu gốc E) + chữ / số: **không kern** (trước: En Er Eu Em Ev Ey −10, EJ −15).
E + dấu câu giữ kern cũ.

### R24d — locl Bulgaria (BGR) (13/12)
Yêu cầu: "làm locl cho tiếng Bulgaria và Serbia". `feature locl` · `script cyrl` · `language BGR exclude_dflt`;
glyph `uniXXXX.loclBGR`. Chữ thường Bulgaria theo nét viết tay → mượn thẳng module Latin, không vẽ mới:
- **и й ѝ** = u ŭ ù · **п** = n · **т** = m · **к** = k (thân lên ascender) · **д** = g (một tầng, móc xuống).
- **ш** = m xoay 180° (ɯ; đáy vòm overshoot như u) · **щ** = ш + thân phải xuống descender 50 · **ц** = u + thân phải xuống 50.
- **л** = v lật dọc (ʌ) · **ж** = k + k lật quanh thân (thân lên ascender).
- Hoa: **Л** = Λ (A bỏ thanh, cùng chéo / đỉnh R21h) · **Д** = Λ trên đáy thò 20 + hai đuôi (dày V sâu 50).
- Chưa làm (chờ duyệt / tư liệu): в г з ч ь ъ ю dạng Bulgaria. Glyph locl chưa có kerning riêng (dùng lề của glyph Latin gốc).
- **Serbia / Macedonia (SRB / MKD)**: khác biệt chủ yếu ở chữ nghiêng (б г д п т); bộ chữ chưa có nghiêng nên chưa thêm locl SRB / MKD.

### R24e — в г ю dạng Bulgaria (13/12)
Yêu cầu: "làm thêm в г ю dạng Bulgaria luôn". Thêm vào locl BGR:
- **в** = b (thân lên ascender + khấc chân + vòng b) + **tầng trên** vòng b từ ascender (overshoot −68) xuống nóc vòng dưới, hẹp hơn 16 (ϐ).
- **г** = s lật ngang (ƨ), cùng lề s.
- **ю** = thân lên ascender + thanh B + o (như ю thường, thân cao).
Chưa đối chiếu được tư liệu ảnh (mạng chặn localfonts.eu / myfonts / type.today / ảnh Wikimedia) → chờ designer duyệt hình.

### R23k — nét dấu Sans mỏng đi (13/12)
Góp ý: "giảm độ dày của các dấu sans lại 1 chút (trừ ư ơ)". Mọi dấu Sans (sắc huyền mũ trăng ngã hỏi, nặng, móc dưới
cedilla / ogonek, ngang / dblac) × **24/27** (Bold 27 → 24 px, các weight theo F). Râu ư ơ giữ nguyên. Vị trí / khe dấu giữ nguyên.

### R24f — в я: liền mạch như B / R (2026-12-14)

Lời designer:
- "chữ B trong tiếng nga nên dựng giống phần negative của B" (в);
- "я này cũng vậy";
- "các chữ này độ dày hơi có vấn đề";
- "яв không có khấc ở cạnh, liền mạch như B và R".

Luật mới:
- **Thân:** thẳng 3..211, bỏ khấc nóc / chân (trước đây kiểu b / p).
- **Bụng (blobe):** cạnh trái thẳng, nằm trong thân.
  - Lòng: V..xo−V, y0+B..y1−B. Cạnh sát thân thẳng, góc vuông; phía ngoài hai góc ¼ tròn r = min(bề rộng lòng, ½ chiều cao lòng).
  - Vòng ngoài đồng tâm với lòng: góc ¼ elip rx = r + V, ry = r + B (κ 0.5523). Nét quanh bụng chuyển đều V → B, không dày ở vai như elip b cũ.
- **в:** hai bụng; tầng trên hẹp hơn 12; eo dày B ở tâm ym = 3 + 0.46·208.
- **я:** R lật. Bụng 3..3 + 0.58·208, chân chéo giữ nguyên.
- Bản locl в (R24e, ϐ) chưa đổi.

## R17h — ß: lòng bụng trên cong theo nét ngoài (2026-12-14)

Lời designer: "ß khoét bụng trên nên vẽ lại cong theo nét ngoài".

- Trước đây góc trên-trái của ß được bo bằng elip tâm (70, 76), nhưng lòng bụng trên vẫn là lòng B với góc vuông ở thân, nên vai trái dày.
- Nay nóc lòng bụng trên là nửa elip (κ 0.5523), tâm x = 70 như góc ngoài. Nó đi từ thân, qua đỉnh (70, nóc lòng), tới thành phải ở ngang giữa lòng; hai đầu tiếp tuyến đứng, nối trơn với thân và với nửa dưới lòng B (giữ nguyên).
- Nóc ngoài (designer: "phần đỉnh dư nét nhọn"): phần trên y = yo (điểm rộng nhất bụng trên của B) thay bằng MỘT nửa elip. Cung trái là ¼ tròn tâm x = 70 (κ 0.5523), đi từ thân trái qua đỉnh (70, 0). Cung phải dùng tay nắm vai B (0.685 / 0.448), đi tới (xm, yo). Không còn mấu chỗ góc bo gặp vai B.
- Phần còn lại của ß không đổi.

## R17i — æ: e xoay + e (2026-12-14, Figma 2570:16946)

Lời designer: "thử như này xem" (khung 2570:16946).

- æ = e xoay 180° (đóng vai a hai tầng: móc trên, bụng dưới khoét như e) ∪ e.
- e thứ hai dời 94, nên hai vòng chồng đúng một nét V ở mọi weight. Không có khấc chân.
- Bold khớp khung Figma (rộng 244).
- Thay cho bản cũ (a một tầng + e dời aw − V/2).

Figma: khung **2573:2** "Sans · æ ß в я Ф ф (R17h R17i R24c R24f, 400–700, build 14/12)" ở (21010, −35534), bên phải khung t f j 2569:2.

## R25e — số 0 nhỏ không gạch (2026-12-14)

Lời designer: "các số 0 nhỏ thì có thể bỏ gạch xéo".

- Mọi số 0 thu nhỏ dùng 0 không gạch (g_0plain, như số khoanh R25d): ⁰ ₀, tử và mẫu phân số (↉ ⅒ …), số khoanh.
- Số 0 cỡ thường vẫn có gạch.

## R25f — gạch số 0 mỏng hơn (2026-12-14, Figma 2572:16947)

Lời designer: "giảm độ dày gạch xéo số 0".

- Gạch chéo trong lòng 0 giữ đường tâm (55, 128) → (94, 148). Độ dày đo đứng giảm từ 48 xuống **40** ở Bold.
- Các weight khác co theo F như mọi nét chéo (slant_w): 400 từ 31.7 xuống 27.4.

## R25g — № (U+2116, 2026-12-14)

Designer: "chưa có ký tự này" (ảnh №). № = **N hoa của weight + º** (R25: o nhỏ + gạch dưới, nằm trên đường
chân chữ nhỏ). Hai phần dàn theo lề thật: lề phải N + lề trái º, không ép riêng. º giữ nguyên cỡ và độ cao nên
đỉnh o nhỏ ngang đỉnh chữ hoa. Lề ngoài: trái theo N, phải theo º.

## R21z — ff; chữ ghép trong font variable (2026-12-14)

Lời designer: "cặp ff đâu nè?", và báo lỗi proof "after": ft bị đậm.

- **ff:** dựng như ft / tt / tf. Hai f giữ đúng kích thước chữ rời, gốc f sau cách 94 − 2d. liga: `sub f f by f_f`.
- **Lỗi proof:**
  - Nguyên nhân: ở Bold, cờ f chạm góc thân t tạo thêm một lòng, nên f_t có số contour khác giữa các weight. Bản variable khi đó dùng hình Bold cho mọi weight, và "ft" in đậm trong chữ mảnh.
  - Sửa: trong font variable, chữ ghép giữ hai chữ thành các contour riêng chồng nhau (bật cờ OVERLAP_SIMPLE). Mỗi chữ tự khớp giữa các master, chiều contour lấy theo từng chữ.
  - Font tĩnh vẫn gộp outline như cũ.

## R16h — kerning chữ ghép (2026-12-14)

Lời designer (proof "affsfafd"): sau ff, chữ s chưa được kern như fa.

- Trước đây chữ ghép (ff ft tt tf TT) không thuộc lớp kern nào, nên chữ ngay sau / trước nó không được kern.
- Nay chữ ghép x_y kern **bên phải như y** (ff + s = f + s, ft + o = t + o) và **bên trái như x** (o + ff = o + f). Các cặp này viết dạng glyph–lớp, trước cặp lớp–lớp.

## R26 — License: All rights reserved (2026-12-14)

Designer: "ghi all rights reserved trước đi". Trước mắt font giữ toàn quyền. Khi phát hành sẽ chọn OFL hoặc EULA.

- name ID 0 (copyright): `© 2026 Đìzai Studio. All rights reserved.`
- name ID 13 (license): `© 2026 Đìzai Studio. All rights reserved. This font software is not licensed for use,
  copying, modification or distribution without prior written permission from Đìzai Studio.`
- fsType giữ 0 (nhúng được), để studio tự dùng font trong PDF / app không bị chặn.

## R27 — Mũi tên ← ↑ → ↓ ↔ ↕ ↖ ↗ ↘ ↙ và gõ -> (2026-12-14)

Designer: "dựng bộ mũi tên, -> tự đổi luôn". Mũi tên thuộc họ ký hiệu toán (R-math), dựng từ thanh `−`:

| Phần | Số đo |
|---|---|
| Thân | thanh `−`: dày B, trục 138 (giữa chữ hoa) |
| Đầu | chữ V nằm, tay 45°, dày B đo vuông góc nét (đứng B·√2), cao 150 (= `< >`, từ 63 đến 213), cắt đứng như tay `< >` |
| Dài `→ ←` | A = (94 + V) + 100: 229 ở Regular, 250 ở Bold, tăng theo nét như ký hiệu toán |
| `↔` | dài A + 60, hai đầu |
| `↑ ↓ ↕` | xoay mũi tên ngang 90° quanh (A/2, 138): cao A, nằm trong chữ hoa |
| Chéo `↖ ↗ ↘ ↙` | mũi tên dài 0.86 A xoay 45°, tâm hộp đặt trên trục 138 |
| Lề | 8 / 8 như ký hiệu toán |

`liga` (bật sẵn): `<->` → `↔`, `<-` → `←`, `->` → `→`. Muốn giữ ký tự gốc (viết code) thì tắt liga.

## R24g — lòng ь ъ ы љ њ không bít ở weight đậm (2026-12-14)

Designer: ảnh "Съе" (ъ bị bít khi kéo variable). Nguyên nhân là luật, không phải nội suy: nóc bụng đặt cố định ở
0.384 x-height, nét ngang B dày lên nên lòng cao 69.3 (400) → 57.6 → 46.6 → **35.1** (700).

- Luật mới (lòng nhỏ cố định theo Regular): lòng cao **69.3 ở mọi weight**; nóc bụng = 214 − 69.3 − 2B.
  Regular giữ nguyên; Bold nóc bụng nâng từ 83 lên 49 (toạ độ chữ thường).
- Áp cho ь ъ ы và bụng của љ њ (cùng `lcsoft`).

## R27b — Audit font variable `tools/var_qa.py` (2026-12-14)

Quét mọi glyph ở 13 mức wght (400…700, bước 25):

1. số contour không đổi giữa hai master kề nhau (bỏ mảnh < 1 u² do boolean);
2. diện tích mực ở điểm xen nằm trong nội suy hai master ±3 %;
3. lòng không bít: tỉ lệ co mỗi lòng (w / 400) ≥ 0.7 × tỉ lệ co lòng o ở cùng weight;
4. tại master, variable = static ±1 %.

Kết quả 14/12 (sau R24g): 0 lỗi nội suy (1, 2, 4). Mục 3 còn báo, chờ designer quyết: `в я` (cả bản Bulgaria), `Ы`, `ø`,
số 8 nhỏ (`⁸ ₈ ⅛ ⅜ ⅝ ⅞ ⑧ ⓼ ⑻ ⒏`) và `ₑ`. Ngoại lệ chủ ý: `f_t` (R21z).

## R27c — Đầu mũi tên theo mẫu designer (2026-12-14)

Designer gửi ảnh mẫu: "tôi muốn đầu mũi tên vẽ như thế này". Ghi đè phần **Đầu** của R27; thân, dài A, liga giữ nguyên.

| Phần | R27 (cũ) | R27c (đo từ mẫu) |
|---|---|---|
| Góc tay | 45° | dốc dy/dx = 137/100 = **1.37** (≈ 54°) |
| Nhát cắt tay | đứng | **ngang** |
| Độ dày tay | B đo vuông góc | bề ngang **1.03 B** (mẫu: tay 70 : thân 68) |
| Chiều cao đầu | 150 cố định (= `< >`) | **4 B** (mẫu 273 : 68): 124 ở Regular, 192 ở Bold |

- Thân dừng ở giữa tay, chồng vào đầu (không chạm mép ngoài).
- `↕` = `↔` dựng đứng, dài A + 60. Ở Bold thò quá chữ hoa 17 mỗi phía, như ngoặc `( )`, để thân không bị hai đầu nuốt.

## R23b — đổi tên ZenDS Sans → ZenDS (2026-12-14)

Designer: "đóng gói lại đổi tên ZenDS Sans thành ZenDS thôi". Chỉ đổi tên, glyph không đổi.

| | Cũ | Mới |
|---|---|---|
| Family (name ID 1 / 16) | ZenDS Sans | **ZenDS** |
| PostScript / file | `ZenDSSans-Bold` | **`ZenDS-Bold`** (Regular, Medium, SemiBold, Bold) |
| Variable | `ZenDSSans[wght]` | **`ZenDS[wght]`**, PS `ZenDS-Variable` |

ZenDS Display giữ nguyên. Lệnh build vẫn là `python3 tools/build_r21.py sans`. QA: `ZEN=ZenDS`.
File `ZenDSSans-*` cũ đã xoá khỏi repo. Ai đã cài bản cũ cần gỡ ZenDS Sans rồi cài ZenDS.

## R28 — M N mới (2026-12-14, Figma 2575:17164)

Designer: "update MN mới". Đo khung Bold (px, chữ hoa 276), ghi đè M, N cũ (M bỏ hai khấc chân khớp):

| | N | M |
|---|---|---|
| Rộng | 153 − 2d | 173 − 2d |
| Thân | V hai bên, cao trọn | V hai bên, cao trọn |
| Chéo | một chéo, bề ngang **36** (Bold, co theo F như mọi chéo: `slant_w`), dốc 77 / 276 | hai chéo bề ngang **36**, dốc 48.5 / 187 |
| Nối | mép phải chéo qua góc trong trên-trái (V, 0); mép trái chéo qua góc trong dưới-phải (W − V, 276) | mép trong mỗi chéo qua góc trong trên của thân |
| Đáy | — | hai chéo gặp nhau thành **đáy bằng** rộng = bề ngang chéo, ở y **187** (0.678 chữ hoa), giữa chữ |

Dựng ra ở Bold khớp Figma từng điểm (N: 56,0 · 97,147 · 56,129; M: 86.5,117.6 · 68.5–104.5,187 · 56,138.8).
Glyph dẫn xuất tự theo: М (Cyrillic), И Й Ѝ (N lật), Ñ Ń Ň Ņ, Ŋ, №, Ⅿ.

## R28b — M mới lần 2 (2026-12-14, Figma 2575:17164)

Designer: "update M mới". Ghi đè phần M của R28 (N giữ nguyên).

| | R28 | R28b |
|---|---|---|
| Rộng | 173 − 2d | **193 − 2d** |
| Chéo | bề ngang 36, dốc 48.5 / 187 | bề ngang **36** (Bold, co theo F), dốc **58 / 276** |
| Đáy chéo | đáy bằng ở y 187 (lơ lửng) | **xuống tới chân**: đáy bằng rộng = bề ngang chéo, giữa chữ, trên đường chân |

Mép trong mỗi chéo vẫn qua góc trong trên của thân. Khung Figma lệch nhẹ giữa hai chéo (đáy 78–114.2, đỉnh trong
96.1); dựng đối xứng tuyệt đối: đáy 78.5–114.5, đỉnh trong (96.5, 191.1) ở Bold. М Cyrillic và Ⅿ tự theo.

## R29 — A và Æ mới (2026-12-14, Figma 2575:17164)

Designer: "update A và AE mới". Ghi đè A (R21h) và Æ (R17f).

**A** — đỉnh bằng, hình thang:

| Phần | Số đo (Bold) | Luật theo weight |
|---|---|---|
| Rộng | 150 | 150 − 2d |
| Chân | bề ngang 56, mép ngoài dốc 21 / 276, mép trong song song | `slant_w(56, 21, 276)` |
| Nóc | bằng, 21 → 129, dày 48 | dày B |
| Lòng | đỉnh lòng gần nhọn (rộng 3.3 ở Bold), y 48 → 186 | tự ra từ chân + nóc |
| Thanh | 186 → 234 | tâm 210, dày B (R17g giữ nguyên) |

**Æ** — chân trái A nghiêng hơn + E:

| Phần | Số đo (Bold) | Luật |
|---|---|---|
| Rộng | 236 | thân E ở 114 − 2d, tay E dài 66 (như E) |
| Chân trái | bề ngang 56, mép ngoài dốc 41 / 276 | `slant_w(56, 41, 276)` |
| Nóc | 41 → thân E, dày 48 | dày B |
| Thanh A | 186 → 234, từ chân tới thân E | tâm 210, dày B |
| E | thân 114 → 170, tay trên / giữa (108–156) / dưới tới 236 | E nguyên bản |

Dựng ra khớp Figma từng điểm ở Bold. Chữ dẫn xuất tự theo: À Á Â Ã Ä Å Ā Ă Ą, Ấ Ầ Ẩ Ẫ Ậ Ắ Ằ Ẳ Ẵ Ặ, А (Cyrillic), Ǽ.

## R30 — G mới (2026-12-14, Figma 2575:17164)

Designer: "update G". Vòng ngoài, lòng viên thuốc, chân và khấc giữ nguyên. Đổi:

| | Cũ | Mới (R30) |
|---|---|---|
| Miệng (khe đầu nét – thanh) | y 114 → 150 (cao 36) | y **113 → 137** (cao **24**, cố định mọi weight) |
| Thanh | mép trên 150, dày B (Bold 150–198) | mép trên **137**, dày B (Bold 137–185) |
| Mép phải dưới miệng | elip, thanh dừng ở W − V + 38 | thanh chạy tới mép ngoài W → mép phải **thẳng** từ 137 xuống chân |

Bold khớp Figma từng điểm (đầu nét 149.44, 113; thanh 76–150 × 137–185; khấc chân 128, 276 → 118.1, 263.1).
Ghi đè luật thanh G trong skill (tâm thanh cố định): ở ZenDS mép trên thanh và miệng cố định theo khung designer.

## R31 — C mới (2026-12-14, Figma 2575:17164)

Designer: "update C mới". So khung Bold với C đang dựng: chỉ khác mép trên miệng **114 → 113** (trùng miệng G, R30).
Miệng C: 113 → 162. Vòng ngoài K2 0.8187, lòng viên thuốc, nóc / đáy dày B giữ nguyên. Bold khớp Figma từng điểm
(đầu nét trên 149.44, 113; đầu nét dưới 149.49, 162). Ç Ć Ĉ Ċ Č và С (Cyrillic) tự theo.

## R28c — M mới lần 3 (2026-12-14, Figma 2575:17164)

Designer: "Update M". Ghi đè phần rộng và dốc chéo của R28b; cấu trúc giữ nguyên.

| | R28b | R28c |
|---|---|---|
| Rộng | 193 − 2d | **203 − 2d** |
| Chéo | bề ngang 36, dốc 58 / 276 | bề ngang **36** (Bold, co theo F), dốc **63.5 / 276** |

Mép trong chéo vẫn qua góc trong trên của thân; đáy bằng rộng = bề ngang chéo, giữa chữ, trên đường chân.
Figma (Bold): chéo trái đỉnh 20–55.8, đáy 83.2–119; chéo phải đỉnh 146.8–183, đáy 83–119.2 (lệch 0.4, dựng đối xứng:
đáy 83.5–119.5). М Cyrillic, Ⅿ, ™ tự theo.

## R32 — O C G U Q 0 D Đ mới (2026-12-14, Figma 2541:14824)

Designer: "Update OGUQ0C … và các chữ được dựng từ chúng luôn", "Update cả D và Đ".

| Phần | Trước | R32 (Bold) | Luật theo weight |
|---|---|---|---|
| Vòng ngoài O C G U Q 0 | tay nắm ngang 0.8187 rx | **0.9523 rx** (vai đầy hơn, gần siêu ellipse); tay đứng giữ 0.5404 ry | hằng `KO`; weight khác `kfit` dò lại tay nắm để độ dày quanh vòng = F(Bold) |
| Bụng D (và Đ) | tay nắm ngang tới 120.4 | **130.448** (tay đứng 61.785) | `hfit` như cũ |
| Gạch 0 | dày đứng 40 | **48**, tâm (56, 128.5) → (94, 148) | `slant_w(48, 19.5, 38)` |

Giữ nguyên (đã khớp Figma): lòng viên thuốc 56–94, miệng C 113–162, miệng G 113–137 + thanh 137–185 + mép phải
thẳng + khấc chân, đuôi Q, thanh Đ 36 thò 20 mỗi phía. Dựng ra ở Bold khớp Figma từng điểm (O 146.4,0 · 150,64.8;
C 138.5 · 148.4,48.2; G 119.9,265.4; Q 142.7,229.4 · 117.3,270.4; D 130.4,0; 0 56,104.5 · 94,124 · 56,152.5 · 94,172).

Chữ dẫn xuất tự theo: mọi Ó Ò Ỏ Õ Ọ Ô Ơ Ö Ø Œ Ǫ …, Ç Ć Č, Ğ Ģ, Ú Ù Ủ Ũ Ụ Ư Ü …, Ď, Ð; Cyrillic О С Э Є Ю Ҫ; ⓪ ⓿ ₀ ⁰
và số khoanh dùng 0 không gạch. Э Є dùng chung vòng C nên cũng theo `KO`.
Chưa đổi (dựng riêng, chưa có trong yêu cầu): o c e thường, J, €.

## R33 — P và R mới (2026-12-14, Figma 2541:14824)

Designer: "update R và P".

| Phần | Trước | R33 (Bold) | Luật theo weight |
|---|---|---|---|
| Bụng P | đáy 150, lòng 48–102 (chung với R) | **đáy 156, lòng 48–108** (bo phải bán kính 30) | đáy 156 − hB/2, lòng tới 132 − B/2 |
| Bụng R | đáy 150, lòng 48–102 | giữ nguyên | như cũ |
| Tay nắm elip bụng | 0.6851 / 0.552 | 0.6856 / 0.5523 (đúng Figma) | `kfit` dò lại |
| Chân R | mép phải (103, 118) → (155, 276), mép trái (55.5, 150) → (99, 276) | **(123, 118) → (155, 276)**, **(75.456, 150) → (99, 276)**: chân dựng đứng hơn, mọc ra từ thành bụng | bề ngang `slant_w(56, 32, 158)`; dốc mép giữ 32 / 158 và 23.544 / 126 |

Khối nối thân–chân (20..123 × 118..150) giữ cấu trúc cũ. Dựng ra ở Bold khớp Figma từng điểm (P 120.45,0 · 150,34.92 ·
120.45,156 · 64,108; R 125.35,129.58 · 155,276 · 99,276 · 75.46,150 · 67,102). Chữ dẫn xuất tự theo (Р, Ŕ Ř Ŗ, Þ, Я, ₽…).

## R34 — B và R cập nhật (2026-12-14, Figma 2541:14824)

Designer: "update lại B và R". Ghi đè phần bụng R của R33 (chân R giữ nguyên R33).

| Phần | Trước | R34 (Bold) |
|---|---|---|
| Bụng R | bụng riêng: đáy 150, lòng 48–102 | **dùng chung bụng P**: đáy 156, lòng 48–108 (bo phải bán kính 30); chân R33 cắm vào thành bụng ở (126.24, 133.99) và (76.34, 154.72) |
| Eo B | lòng trên 48–106, lòng dưới 154–228, khớp eo ngoài (122, 128.7) | **lòng trên 48–108**, **lòng dưới 156–228**, khớp eo ngoài **(121.953, 130.666)**: eo hạ 2, vẫn dày 48 |

Luật theo weight giữ như cũ (B: `remap` + `hfit`; R: `_bowlP(tall=6)`, đáy 156 − hB/2). Dựng ra ở Bold khớp Figma từng
điểm. Chữ dẫn xuất tự theo (В, Ɓ, ß không dùng B; Ŕ Ř Ŗ, Я, ®…).

## R35 — B, P, R lần 2 (2026-12-14, Figma 2541:14824)

Designer: "update lại B, P, R". Ghi đè bụng P của R33 và lòng B của R34. R giữ nguyên R34 (bụng đáy 156, lòng 48–108).

| Phần | Trước | R35 (Bold) | Luật theo weight |
|---|---|---|---|
| Bụng P | đáy 156, lòng 48–108 (bo phải r 30) | **đáy 176**, **lòng 48–128**: hai góc phải là cung tròn r 38 (= bề ngang lòng), đoạn thẳng 86–90 | `_bowlP(tall=26)`: đáy 176 − hB/2, lòng tới 152 − B/2 |
| Lòng B | tay nắm ngang tới 76.99 (trên) / 83.2 (dưới) | **86.99 / 93.2** (+10): lòng vuông vai hơn | `remap` co tay nắm theo dây cung |

Vỏ ngoài B giữ nguyên R34. P và R giờ có bụng khác nhau (P 176, R 156). Dựng ra ở Bold khớp Figma từng điểm
(P 150,39.4 · 120.45,176 · 76.99,128 · 94,110.99; B 86.99,108 · 93.2,228). Chữ dẫn xuất tự theo (Р, Þ, ₽; В).

**R35 — chữ dẫn xuất có code riêng** (designer: "các chữ được dựng từ chúng cũng cần cập nhật lại"):
- Р, В, Я (R lật), Ŕ Ř Ŗ: ghép / lật từ B P R nên tự theo.
- **Þ** = thân + bụng P (đáy 176) dời xuống **50** (trước 52), để bụng căn giữa thân: trên 50, dưới 50.
- **R nhỏ trong ®** theo R mới: bụng sâu 156/276 chiều cao chữ (68 → **147**, trước 144); chân **dựng đứng dốc 32/158**
  (trước 34/70), đáy giữ ở x0 + 95, bề ngang `slant_w(42, …)`.

## R36 — J theo vòng mới (2026-12-14, Figma 2541:14824)

Designer: "update J" (€ giữ nguyên). Vòng đáy J dùng tay nắm ngang `KO` = 0.9523 như O C G U Q 0 (R32), trước 0.8187.
Thân, nhát cắt đầu trái ở 186, lòng 53.7–91.7 giữ nguyên. Bold khớp Figma (−1.1,186 · 144.1,279 · 16.97,279 · 2.55,239.5).
Ĵ và J có dấu tự theo. Còn dùng vòng cũ có chủ ý: €, o c e thường.

Ghi nhận (14/12): designer không cần mở rộng các lòng nhỏ (số 8 nhỏ, ₑ, в я Bold, ø, Ы) — 16 mục var_qa giữ nguyên;
liga `<-` → ← giữ như R27.

## R37 — vòng O C G U Q 0 J vai vuông hơn (2026-12-14, Figma 2541:14824)

Designer: "Update U O Q C 0 mới". Ghi đè hằng `KO` của R32 / R36.

| | R32 | R37 (Bold) |
|---|---|---|
| Tay nắm ngang vòng ngoài | 0.9523 rx | **1.0856 rx** (điểm điều khiển vượt ra ngoài hộp: vai gần vuông, mép đứng thẳng lâu hơn) |
| Tay nắm đứng | 0.5404 ry | giữ nguyên |

Do tay nắm > 1, đường cong phình ra ngoài hộp 0.12 px mỗi bên (Figma cũng vậy: bề ngang 150.24). Lòng, miệng C G,
đuôi Q, gạch 0, nhát cắt J giữ nguyên. G và J trong Figma đã theo vòng này nên cũng đổi. Weight khác: `kfit` dò lại
(400: 1.126, 600: 1.097). Bold khớp Figma (C 147.34,−3 · 150.34,48.15 · 150.11,113). Dẫn xuất tự theo như R32.

## R38 — bụng D vai vuông hơn; G đối chiếu lại (2026-12-14, Figma 2541:14824)

Designer: "D và G mới". Ghi đè `D_OUT` của R32.

| | R32 | R38 (Bold) |
|---|---|---|
| Tay nắm ngang bụng D (từ mép thân 56) | 74.448 → điểm 130.448 | **84.448 → điểm 140.448** |
| Tay nắm đứng bụng D | 76.215 (61.785 → 138) | giữ nguyên |
| Lòng D (48–228, góc r 21 về phía bụng) | | giữ nguyên |

Cùng hướng với R37 (vai O C G U Q 0 vuông hơn): bụng D đứng thẳng lâu hơn trước khi lượn vào. Weight khác: `hscale` dò lại
tay nắm như R32. Dẫn xuất tự theo: Đ, Ð, Ď và mọi glyph lấy `D_OUT`.

G: đo lại Bold so với Figma 2575:17828 (vòng R37, lòng 49–235, miệng 113–137, thanh 137–185 từ x 76, gai chân 128 → 121.55,267.4):
lệch lớn nhất 0.38 px (làm tròn đơn vị font), nên không cần đổi luật.

## R39 — chữ ghép `:zen:` → logo (2026-12-14)

Designer: "thêm chữ ghép :zen: ra logo nha". Bổ sung cho R21u (logo U+E000 / U+E001) và R27 (liga mũi tên).

| Gõ | Ra | Ghi chú |
|---|---|---|
| `:zen:` | logo U+E000 | bản thường, tâm x-height |
| `:Zen:` | logo U+E000 | |
| `:ZEN:` | logo hoa U+E001 | canh giữa chữ hoa |

- Nằm trong `liga` (bật sẵn). Tắt liga thì giữ nguyên 5 ký tự gốc.
- Lookup liga đứng trước `case` / `calt`: hai dấu `:` được ghép trước khi kịp đổi sang `colon.case`. Bật `case` (All Caps) thì
  U+E000 → U+E001 như R21u.
- Không cần dựng hình mới: dùng lại logo R21u.

## R40 — hoa thị `*` có bản `.case` (2026-12-14)

Designer: "khi bật case sensitive forms hoa thị không căn giữa dòng". Trước đây `*` không có bản `.case`: bật `case`
(All Caps) nó vẫn nằm sát đường chữ hoa (đỉnh 0, đáy 140 px, tâm 70).

- `asterisk.case` = `*` hạ **68 px** → tâm 138 px = giữa chữ hoa (0–276), như `- · • :` bản hoa.
- Chỉ đổi qua `case` (bật tay / All Caps). **Không** đưa vào `calt`: `*` sau chữ hoa thường là dấu chú thích (A*), phải
  giữ vị trí trên.
- Hình không đổi, chung mọi weight; cả hai family.

## R41 — ∞ (U+221E) (2026-12-14)

Designer: "∞ chưa có ký tự này". Dựng từ module có sẵn, không vẽ tay.

- **Hai vòng o** cạnh nhau: tay nắm vòng o (0.6853), lòng viên thuốc (r 60 → bo tròn hai đầu), thành đứng V, nóc / đáy B.
- **Cỡ như ký hiệu toán (R21 `_math`):** mỗi vòng cao = rộng = 94 + V, tâm ở trục toán **138** (giữa chữ hoa), như + × =.
- **Vòng phải dời 94 (= rộng − V):** hai thành giữa trùng nhau thành **một thân đứng chung** dày V; trên / dưới thân chung
  là hai khe chữ V do hai vai tròn gặp nhau.
- Bề rộng 188 + V (Bold 244, Regular 223); lề 8 / 8 như ký hiệu toán. Weight khác: `kfit` dò tay nắm như mọi vòng.
- Lòng Bold 38 × 54 px (như lòng 8 / o, không bít).

## R42 — số 5 (2026-12-14, Figma 2541:15014)

Designer: "update lại số 5". Ghi đè `FIVE_BOLD` (khung 2516:10349) và thanh trên của R21.

| | trước | R42 (Bold) |
|---|---|---|
| Thanh trên | tới 148 | **tới 138** (dày B) |
| Vai bụng (mép ngoài, từ thân 56,90) | đường tự do → 150, 161.8 | **cung tròn r 70**: 80,90 → 150,160 (κ 0.5523), rồi đứng tới 186 |
| Góc trong bụng (nóc lòng → thành phải) | 72.2,138 → 94,158.2 | **cung tròn r 20**: 74,138 → 94,158 (κ 0.5523) |
| Đáy (cung dưới 0..150, lòng 56..94 tới 231) | | giữ nguyên |

Weight khác: `remap` như R21m (góc bo co theo V/56). Dẫn xuất tự theo (⁵ ₅ ⅝ …).

## R43 — ≠ (U+2260) (2026-12-14)

Designer: "≠ thiếu". Dựng từ module có sẵn:

- **= (R21 `_math`)** giữ nguyên: hai thanh dày B, khe 32, tâm trục toán 138, rộng 94 + V.
- **+ gạch chéo:** dốc như `/` (92 / 308), bề ngang như `/` (58 ở Bold → `slant_w`, độ dày vuông góc co theo F),
  tâm (giữa chữ, 138). Gạch chồng lên hai thanh, đầu cắt ngang.
- **R43b — độ dài gạch** (designer: "≠ bold chưa ổn, nét xéo ngắn quá"): bản đầu cao = 94 + V nên ở Bold chỉ thò
  11 px ngoài thanh. Nay đầu gạch vượt mép ngoài hai thanh **36 px, cố định mọi weight** → nửa cao 16 + B + 36
  (Bold 100, tức cao 200; đứng 38 → 238).
- Lề 8 / 8 như ký hiệu toán.

## R44 — chữ hoa nằm giữa hộp dòng (2026-12-14)

Designer (ảnh Figma "BUTTON", hộp Hug): "chữ build chưa ngay giữa của bounding text". Trước: ascent 880 / descent −240
→ trên chữ hoa 190, dưới chân 240: chữ lệch lên 25 u (2.5 % cỡ chữ).

- **ascent 905 / descent −215** (typo = hhea, USE_TYPO_METRICS bật). Trên đỉnh hoa 905 − 690 = **215** = dưới chân **215**.
- Tổng **1120 giữ nguyên** → line-height "Auto" và các hộp chữ đã dàn trong Figma không đổi cao, chỉ chữ dời xuống 25 u.
- Trần dấu (R9g): chồng dấu cao nhất Ẳ 880 < 905, vẫn trong hộp.
- Đuôi sâu nhất (Bold −244) thò 29 u dưới hộp dòng: chấp nhận (thường gặp ở font display, không bị cắt vì usWinDescent
  vẫn 244 theo ymin).
- Áp cho cả hai family, mọi weight và variable.

## R45 — ZenDS Sans: family riêng, bề rộng chuẩn sans (2026-12-14, control set, chờ duyệt)

Designer: "Có thêm 1 bản ZenDS Sans với bề rộng chữ chuẩn sans được không?" → chọn: rộng **chuẩn như Inter**,
**giữ vai vuông**, **family riêng "ZenDS Sans"** (ZenDS và ZenDS Display giữ nguyên).

- **Một khung, chỉ kéo dài.** Không vẽ lại: mọi nét, bán kính góc (r19 lòng), đầu nét, độ dày giữ nguyên;
  chỉ đoạn thẳng giữa hai vai được kéo dài. Cùng cấu trúc điểm → master tương thích cho variable.
- **Phép cắt (`tools/wide.py`)**: cắt dọc glyph tại x = cut, mọi điểm bên phải dời +Δ.
  - Đường cong cắt qua với tiếp tuyến ngang (đỉnh/đáy vòng, lòng r19) → tách tại điểm cắt, nối bằng đoạn ngang:
    cung giữ nguyên hình.
  - Đoạn thẳng gần ngang (≤ 20°) và cong thoải (≤ 30°) → kéo giãn.
  - Cắt qua nét dốc là **cấm** (làm mỏng chéo) → `auto_cut` chọn vị trí cắt gần tâm mực nhất không cắt nét dốc
    (ứng viên: cực trị cong, tâm mực).
- **Bảng Δ (px, 1 px = 2.5 u), thêm vào bề ngang chữ:**
  - Hoa: O Q 100 · A V 95 · C G 92 · D T 85 · H U N 80 · Z 75 · S 62 · E F K 60 · L 55 · B P R 50 · J 30.
  - Thường: o 50 · b d p q g 45 · c e 44 · a n h u f 30 · k 28 · s 25 · t 14 · r 10.
  - Số 0 2 3 5 6 8 9: 50 · ? 40.
- **Luật riêng (SPEC):**
  - **2**: đầu trên của chéo dời Δ, hai điểm mép trên-trái chéo dời sao cho **độ dày vuông góc giữ nguyên**
    (cắt thường làm chéo bẹt và mỏng đi).
  - **?**: hai lượt Δ/2; thân, chấm và mép cắt của vòng dời Δ/2 → thân và chấm **vẫn ở giữa dưới lòng**, thân không
    bị giãn ngang.
- **Chữ chéo dựng tham số (PARAM)**, không cắt: V (hai chéo mở rộng đỉnh, `slant_w` giữ độ dày vuông góc),
  K (tay, chân và khe nách giữ, độ dốc theo bề rộng mới). Các chữ chéo còn lại (W X Y Z N M k v w x y z 4 7)
  sẽ làm cùng cách sau khi control set được duyệt.
- `construct.WIDE` rỗng mặc định → hai family hiện có **không đổi** (QA 8 × 13/13, 2 × 17/17).
- Proof: `proof/zends-sans-control-r45.png` (xám = ZenDS hiện tại, đen = ZenDS Sans; Regular / Bold).

### R45c — chữ bụng / vòm tròn: giãn trong lòng, không chèn đoạn thẳng (2026-12-14)

Designer (ảnh chữ a rộng): "cân nhắc các chữ bụng tròn nên làm tròn thay vì vuông". Bản R45 chèn đoạn ngang vào đỉnh /
đáy → bụng thành hình viên thuốc vai vuông.

- **Áp cho**: o a b d p q g e c · n h u (vòm phải đi cùng bụng, nếu không "noon" lẫn hai kiểu vai) · O Q C G D · 0 6 9.
- **Phép dựng**: x ≤ mép trái lòng giữ nguyên; x ≥ mép phải lòng dời +Δ; giữa hai mép **giãn tuyến tính cả điểm neo
  lẫn tay nắm**. Cung đỉnh / đáy dài ra theo đúng tỉ lệ → vẫn tròn; tiếp tuyến ở cực trị (ngang / đứng) giữ nguyên nên
  không gãy; thân nằm ngoài khoảng lòng nên giữ đúng độ dày.
- Khoảng lòng: lỗ lớn nhất của chữ. Chữ mở (c C G) lấy lòng của chữ kín cùng khung (o, O). n h u: từ mép trong thân
  trái tới mép trong thân phải ở giữa chiều cao.
- **Q**: vòng = O đã giãn; đuôi giữ nguyên góc và độ dài của ZenDS, dời Δ để đầu dưới vẫn gặp thành phải ở đáy lòng
  (đầu trên nằm trong lòng, không còn chạm thành trái).
- Bảng Δ không đổi (R45). Chữ còn lại (H E T …) giữ phép chẻ R45.
- Proof: `proof/zends-sans-round-r45c.png` (hẹp hiện tại · Sans vai vuông · Sans bụng tròn; Regular / Bold).

### R45 — HUỶ (2026-12-14)

Designer: "huỷ plan làm sans", rồi "xoá luôn wide.py và proof sans". Không dựng family ZenDS Sans. R45 / R45c chỉ
còn là ghi chép: `tools/wide.py` và hai proof `zends-sans-*.png` đã xoá; `construct.WIDE` (rỗng) không được build
dùng; ZenDS và ZenDS Display không bị ảnh hưởng.

## R46 — góc lòng D, P vuông hơn (2026-12-14)

Designer (Figma 2541:14824): "update D và P. Và các glyph sinh từ chúng". Vòng ngoài D, P giữ nguyên; chỉ đổi lòng:

- Góc lòng bên phải r38, tay nắm **21 → 22.987** (κ 0.5523 → **0.6049**, `KDP`) → lòng D, P vuông vai hơn.
- D: `D_IN` (hai góc phải). P: lòng `rect(…, r60 → 38, κ KDP)` chỉ cho bụng P (`Pbowl26`). R giữ lòng r30 κ 0.5523
  (Figma R không đổi).
- Dẫn xuất theo: Đ Ð Ď (từ D), Р Cyrillic, Þ … (từ P) — dựng lại tự động.
- So Figma ở Bold: lệch lớn nhất **0.00 px** (D, P).

## R47 — M, W, w: nách chéo mới (2026-12-14)

Designer (Figma 2575:17164): "UPDATE luôn M, W và w".

- **W / w**: hai chéo ngoài giữ nguyên. Hai chéo trong thành **một khối λ ngược**: mép ngoài như cũ
  (đỉnh chung 96–128, đáy 62–94 / 130–162), mép trong từ đáy (94 / 130) đi lên về phía điểm
  112 − wi/2 + **1.4005 · wi** trên đỉnh → nách giữa nâng lên: W **y 169.88** (trước 129.9), w **128.03** (từ đỉnh x).
  `_w_inner`, `W_IN_R = 1.40054`; mọi số theo bề ngang chéo trong `wi` nên co theo weight.
- **M**: hai thân V, rộng 203. Hai chéo loe dần xuống: đầu trên rộng **36** mọc từ mép trong thân, đáy chung rộng
  **36.19** giữa chữ trên đường chân; mép trong hai chéo gặp nhau thành nách ở **y 157.76** (sâu 118.24 từ chân).
  Weight khác: bề ngang và độ sâu nách nhân cùng hệ số `slant_w / 36.19`.
  Figma lệch tâm 0.4 px (đáy 83–119.19, nách x 101.09) → dựng **đối xứng quanh W / 2** (lệch 0.99 px).
- Dẫn xuất: Ŵ Ẁ Ẃ Ẅ ŵ ẁ ẃ ẅ, М Cyrillic … dựng lại tự động.
- So Figma ở Bold: W, w **0.00 px**, M **0.99 px** (do đối xứng).

## R48 — w hẹp lại (2026-12-14)

Designer (Figma 2541:14824 → 2623:96): "update w". Bề ngang w **224 → 204** (W giữ R47).

- Chéo ngoài: đỉnh như cũ (tâm 27 / 177, rộng 54), đáy dời vào 10 → dốc **30 / 208** (trước 40 / 208).
- Khối λ trong (R47) dời vào 10: tâm **102**, đáy 84 / 120, nách giữa giữ **y 128.03**.
- **Khe chữ V** (giữa chéo ngoài và khối λ) giữ đúng độ sâu của w R47 (Bold **118.05**): khe là tam giác từ đỉnh chéo
  ngoài tới đỉnh khối λ, đáy khe nằm trên mép trái khối λ ở độ sâu tính theo dựng R47 (chéo ngoài dốc 40 / 208,
  khối λ tâm 112). Vì chéo ngoài nay dốc hơn nên khe ăn vào mép trong chéo ngoài một chút — nét mỏng dần về đáy khe
  (Bold 54 → 49.7 ở đáy khe), đúng như bản vẽ Figma.
- Weight khác: mọi bề ngang theo `slant_w`, độ sâu khe tính lại theo cùng phép dựng.
- Dẫn xuất ŵ ẁ ẃ ẅ theo. So Figma ở Bold: lệch **0.25 px**.

## R49 — ß: lòng bụng trên tự nhiên hơn; ẞ dùng chung ß (2026-12-14)

Designer (ảnh ß cỡ lớn): "phần này bụng trên cong chưa tự nhiên"; "chữ đó viết hoa và thường nên dùng cùng 1 chữ".

- **Lòng bụng trên**: nóc lòng (R17h) có đỉnh ở x = rx = 70 (tâm góc ngoài) — lệch hẳn về trái vì lòng bắt đầu ở
  mép thân (Bold 56): vai trái lòng chỉ rộng 14, vai phải ~50 → lòng nhọn như giọt nước. Nay:
  - đỉnh lòng ở **giữa lòng** (cx0 + cx1) / 2;
  - hai cung nóc lòng dùng tay nắm như cung phải của nóc ngoài: **0.685 ngang / 0.448 đứng** (vai vuông, cùng ngôn ngữ
    với lòng r19 của cả bộ). Nửa dưới lòng giữ của B; nóc ngoài không đổi.
- **ẞ (U+1E9E)** trước đây chưa có trong font → thêm, dùng **chung hình ß** (ß của bộ vốn cao bằng chữ hoa).

## R50 — ß thường và ẞ hoa: hai hình riêng theo Figma (2026-12-14) — thay R49

Designer (Figma 2641:29): "1 bản thường và bản hoa". R49 (ẞ dùng chung ß, chỉnh lòng R17h) **bỏ**.

- **ß** (Figma 2641:28): thân trái cao bằng hoa, vòm nóc tròn vượt 3; bụng trên lòng bo r ~32 (nóc 51, đáy 111,
  thành phải 94), eo giữa dày B (111–159); bụng dưới 158 rộng, đuôi cắt dọc ở x 80 — khe 24 với thân, mép dưới 277.8.
- **ẞ** (Figma 2641:49): thanh nóc 0–167 dày B; nét xéo song song (bề ngang 48) từ đầu phải thanh nóc xuống nóc
  bụng dưới (y 108); bụng dưới tròn (lòng 156–228, nửa tròn r36 bên phải), khe 24 giữa thân và bụng.
- Cả hai dựng từ path Bold (`C.ESZ_FIG`, `C.ESZC_FIG`); weight khác theo luật D (R21): mép trái mỗi nét đứng giữ,
  mép phải −2d; mép ngoài nét ngang giữ, mép trong co h = 48 − B; eo giữa ß co đều hai phía (h/2).
- Sidebearing (S, R) cho cả hai. So Figma ở Bold: **0.00 px**.

## R51 — ß / ẞ: nét xéo ẞ, vòm ß weight mỏng, khe đuôi cố định (2026-12-14)

Designer: "độ dày thanh xéo hơi lỗi"; "nét cong bụng trên chữ thường không tự nhiên — của bản Regular, bản Bold ok";
"càng weight mỏng thì chỗ bụng cắt dưới không nên xa ra".

- **Khe đuôi / khe bụng giữ 24 ở mọi weight** (ß: đuôi bụng dưới; ẞ: khe giữa thân và bụng). R50 để mép trái đuôi /
  bụng đứng yên trong khi thân mỏng đi → khe 24 + 2d (Regular 45). Nay mép đó theo mép phải thân (−2d).
- **Nét xéo ẞ** dày vuông góc **0.9 V** (Figma 40.2 = 0.72 V, mảnh hơn mọi chéo khác của bộ — K 0.89 V, V 0.96 V).
  Hai mép song song; mép phải từ đầu thanh nóc (167 − 2d), mép trái chạm góc khe (80 − 2d, 108); bề ngang giải theo
  độ dày → chân phải nét xéo (nóc bụng) dời ra (Bold 128 → 136.5). Bold khác Figma ở chỗ này (chủ ý).
- **Vòm bụng trên ß, weight < 700**: tay nắm hai cung nóc lòng dò lại (như kfit R21j) để độ dày quanh vòm =
  F(độ dày Bold tại cùng chỗ); tay nắm trong [0.7, 1.5]. Bold giữ đúng Figma.

## R52 — ß: lòng bụng dưới cong theo mép ngoài (2026-12-14)

Designer: "góc này nét cong trong bụng hơi kỳ"; "chỗ này ngoài cong sao trong lại thẳng"; "kiểm tra cả bản bold".
Figma: thành phải lòng bụng dưới gần thẳng đứng (cung nóc lòng tay nắm 0.79 / 0.60 + đoạn thẳng 194–196), cung xuống
đầu đuôi gắt (dx 22 / dy 33), đầu đuôi dốc 0.26 → mép ngoài tròn mà mép trong thẳng, góc dưới gãy.

- Cực phải lòng **(102, 198)** ngang cực phải mép ngoài (158, 198) → thành phải dày đúng V; **bỏ đoạn thẳng**.
- Hai cung **¼ elip κ 0.5523**: lên nóc lòng (60, 159) — bán trục 42 × 39; xuống đầu đuôi (80, 228.94) — 22 × 30.94,
  tới đầu đuôi **nằm ngang** (mép ngoài đuôi dốc 0.12 → hai mép đầu đuôi gần song song).
- Áp mọi weight (Bold khác Figma ở lòng này — chủ ý); weight khác theo remap R50/R51.

### R52b — ß: lòng bụng trên cũng cong theo vòm ngoài (2026-12-14)

Designer: "bụng trên nữa". Lòng bụng trên Figma: thành phải thẳng (79–84), góc trên-phải gần vuông, đáy là một cung dài
nghiêng.

- Đỉnh lòng **(76, 51.14)** dưới đỉnh vòm ngoài (76, 0); cực phải **(94, 76)** ngang cực phải mép ngoài (150, 76) →
  thành phải dày đúng V; góc trái dưới vẫn vuông ở thân (56, 111).
- Ba cung **¼ elip κ 0.5523**: trên-trái 20 × 31.86, trên-phải 18 × 24.86, dưới-phải 38 × 35 (tới thân nằm ngang).
- Bỏ phần dò tay nắm R51 — lòng đã đều nét theo vòm ở mọi weight. Bold khác Figma ở lòng này (chủ ý).

### R53 — nháy đơn ' gõ ra thành ’ / ‘ (calt, 2026-12-18)

Designer: "Mặc định dấu ' trong figma đang là dấu này. tôi muốn nó mặc định nhận lúc gõ là dấu kia" (DON'T → DON’T).
Figma và trình duyệt không tự đổi nháy thẳng như Word, nên đổi ngay trong font, tính năng `calt` (Figma bật sẵn):

- ' đứng sau chữ, số, dấu đóng (. , ! ? ) ] } » ’ ” %) → **’** (DON’T, it’s, rock’n’roll, 5’).
- ' ở chỗ khác (đầu từ, sau khoảng trắng) → **‘** ('hello' → ‘hello’).
- Bỏ qua dấu tổ hợp (IgnoreMarks); áp cho cả ba family, bản đứng và Italic. Muốn giữ ' thẳng (mã, phút 5'): tắt calt.
- Glyph U+0027 không đổi hình — chỉ thay khi hiển thị, chữ gõ / copy vẫn là '.
- **R53b** (designer 18/12: "cho cả nháy kép " tự đổi thành “ ” nữa"): " cùng luật — sau chữ, số, dấu đóng → **”**,
  còn lại → **“** ("Xin chào" → “Xin chào”). Tắt calt để giữ " thẳng (inch, mã).

### R54 — nháy cong = dấu phẩy nâng lên (2026-12-18)

Designer chọn "nháy đầu tròn (dấu phẩy nâng lên)" cho dấu kia của R53 (' gõ ra ’).
- **’** = chính dấu phẩy của family (R22b: đầu chấm + đuôi chéo 22/44; Rounded RD7: đầu tròn), nâng cho đỉnh đầu
  chấm nằm ở đường chữ hoa. **‘** = ’ xoay 180° trong cùng dải. **‚** = dấu phẩy. **” “ „** = cặp, đầu cách đầu V + 19 px.
- Nháy thẳng **' "** (U+0027 / U+0022, kiểu máy chữ) giữ nêm cũ R22 — calt R53 đổi chúng thành ’ ‘ khi gõ.
- Áp cho cả ba family, bản đứng và Italic.

## R17j — chấm trên chữ hoa = dấu nặng (2026-12-18, designer: "Ġ các dấu chấm của các ký tự này nên giống dấu nặng chứ?", "ở bản chính cảm giác dày và gần thân quá")

- Ċ Ė Ġ Ż İ (và bản ss01 của chúng): chấm = dấu nặng lật lên — rộng V, cao F(17) (trước: V × F(36), dày gấp đôi).
- Khe chấm ↔ đường chữ hoa = khe dấu nặng ↔ đường chân = 16 px (trước: khe dấu chung 6.6 px).
- Chữ thường ċ ė ġ ż giữ chấm i (V × E); I.ss01 (TC15) giữ chấm i như designer yêu cầu.
- Rounded: chấm tròn RD6 cùng diện tích, giữ đáy.
- (Code: `M['dot', True]` trong tools/glyphset.py; ghi R17j cho khớp số hiệu tài liệu.)

## R22k — dấu thanh không chạm râu ơ ư (2026-12-18)

- Lỗi đo được (QA ss01 mới): Ỡ dấu ngã dính râu ơ ở cả ZenDS, Rounded, Display (contour nhập làm một).
- Luật: khe dấu thanh ↔ râu ≥ khe dấu–chữ của chính dấu đó; thiếu thì nâng dấu lên đúng phần thiếu, giữ vị trí ngang.
  Áp cho bản thường và bản ss01.

## R21x — X và Y mới (2026-12-18, Figma 2707:39, designer: "Update X và Y bản thường … update cho bản rounded luôn")

- X: hai chữ V chồng đỉnh. Chéo bề ngang 56 (Bold), tâm trên 28 / 136 → tâm 77 / 87 ở y 138 (dốc 49 / 138, hai chéo
  chồng nhau ở giữa: khớp X là dải 49–115), nửa dưới đối xứng. Rộng 164 (trước 156).
- Y: hai tay chéo bề ngang 56, tâm trên 28 / 136 gặp đúng tâm 82 ở y 186 (dốc 54 / 186), nách ở (82, 89.6);
  thân đứng V giữa tâm 82 từ 186 xuống chân. Rộng 164.
- Weight khác: độ dày vuông góc của chéo theo F (slant_w), thân Y = V; Bold khớp Figma (XOR 0).
- Rounded dựng lại từ ZenDS → bo góc RD1–RD4 tự áp. Ý Ỳ Ỷ Ỹ Ỵ Ÿ Ŷ, Cyrillic Х У Ү … đi theo.

### R16h — Y V W T cạnh chữ nét thẳng (2026-12-18)
Góp ý: "UYỀN — kerning chỗ này hơi kì" → đồng ý "áp R16h cho cả hai bản".
- Lỗi: Y đứng cạnh chữ nét thẳng trông thưa. Đo khoảng trắng muốn YE ≈ −15 u, nhưng đầu tay Y chỉ cách góc trên E 31 u;
  sàn chống chạm 26 u (R16e) chặn kern về 0. Hai chữ chỉ gần nhau ở MỘT góc trên đường chữ hoa, bên dưới là khoảng trống tam giác.
- Luật: cặp đầu tay chéo **Y V W T** + chữ viền trái thẳng (B D E F H I K L M N P R U), và chữ viền phải thẳng
  (H I J M N U) + **Y V W T** — thân ↔ thân cách tối thiểu **16 u**; mọi dấu (thường và thụt ss01) **26 u** (thay 60 u)
  để YỀ = YE và bật ss01 không nhảy. Chữ có dấu cùng gốc theo kern của gốc (R16), chỉ nới khi dấu cách < 26 u.
- Code `kern.py` (TIP_GAP, tip_pair, need(…, body)); QA Q8 (`qa.py`) dùng cùng sàn cho các cặp này.

### R16i — vùng dấu của chữ thụt ss01 không tính lòng chữ (2026-12-19)
QA v0.301 (S3, TC17): bật ss01 làm TŘ / TŔ (ZenDS Medium–Bold) và 6Ỷ (Rounded BoldItalic) giãn +10 u dù mực cách xa.
- Lỗi: `ss01_mark` lấy đáy contour thấp nhất nằm trọn trên 300 u làm đáy vùng dấu. Lòng bụng R (đáy 340 u) cũng là contour
  như vậy → cả nửa trên thân R bị coi là dấu, khe R16h 16 u thành 26 u, kern TŘ −15 → −5.
- Luật: vùng dấu chỉ tính **contour ngoài** — contour nằm trong hộp một contour khác (lòng chữ, lòng vòng ˚) bị bỏ.
  Đáy vùng dấu Ř.ss01 Medium 340 → 601 u; TŘ = TR (−15).

### R24h — в Bulgaria: lòng tầng trên không bít (2026-12-19)
Designer gửi ảnh `uni0432.loclBGR` Bold hỏi "này đúng ký tự thật chưa". Hình ϐ (R24e) đúng dạng в Bulgaria
(thân lên ascender, tầng trên nhỏ, bụng dưới cao x-height), nhưng lòng tầng trên co theo weight: Regular 43 × 37 px → Bold
22 × 20 px (gần thành chấm), vi phạm luật "lòng nhỏ cố định theo Regular".
- Lòng tầng trên **cố định 43 × 37 px** (số Regular); riêng bề ngang Bold còn 38 px vì tầng trên không được rộng hơn bụng dưới.
- Cao: đáy tầng trên hạ đúng phần hai nét ngang dày thêm (yj = B − B₄₀₀, Bold 17 px); nóc bụng dưới hạ theo, hai tầng vẫn chung một nét ngang B.
- Ngang: tầng trên nới đúng phần nét đứng dày thêm (dx = −16 + V − V₄₀₀), không rộng hơn bụng dưới (dx ≤ 0).

### R24i — в Bulgaria theo dạng chuẩn (2026-12-19)
Designer: "cho mẫu ký tự đó ở font khác để so sánh" → "dựng lại cho giống". Đối chiếu locl BGR của Montserrat, Manrope,
Commissioner, Unbounded và Sofia Sans (dạng Bulgaria mặc định): в là **hai vòng kín chồng nhau**, cạnh trái là một
đường liền (viết một mạch), không có thân góc vuông, không có khấc chân. R24e (b + tầng trên, thân thẳng, khấc chân) đọc
thành "b có vòng" / ß → bỏ.
- Bụng dưới: vòng kín như o (ell4 κ 0.8446 / 0.5402, lòng viên thuốc), x-height (+ overshoot) tới chân.
- Tầng trên: vòng kín từ ascender (overshoot −68) xuống nóc bụng dưới, hẹp hơn 16 (R24h giữ: lòng cố định theo Regular).
- Cạnh trái: hai vòng có cực trái ở x 0; đoạn thẳng dày V nối hai điểm cực → mép trái thẳng, góc trên / dưới là cung ¼ elip.
- Lề trái = lề o (chữ tròn), lề phải giữ SB_R.

### R53 — ð: nét lên cong, thanh không dính bụng (2026-12-19)
Designer: "ð lỗi nét" → "vẫn lỗi" → "nét không đủ cong, thanh chéo dính vào thân". Bản cũ: nét xéo thẳng (para) dừng bằng ở
y 116, góc phải lòi ra ngoài vai bụng; thanh −20° dày E đặt cố định ở y 44, chạm bụng. Đối chiếu Oswald, Roboto
Condensed, Sofia Sans Extra Condensed, Inter: nét lên là thành phải bụng mọc tiếp rồi uốn sang trái, thanh cắt giữa
phần nét nằm trên bụng.
- **Nét lên**: dải dọc theo đường tâm Bézier bậc ba từ tâm thành phải bụng (W_o − V/2, xích đạo o), tiếp tuyến đứng,
  tới đầu nét (0.14 W_o, đường hoa), tiếp tuyến nghiêng 72° sang trái; dày V ở chân → 0.85 V ở đầu, đầu cắt vuông góc nét.
  Lòng o giữ nguyên (trừ lòng khỏi nét).
- **Thanh**: nghiêng −22°, dài 0.56 W_o, dày 0.9 E, tâm nằm trên đường tâm nét; vị trí dò từ y 30 lên tới khi thanh
  cách bụng ≥ 0.5 B Regular (15 px) ở mọi phía.

### R53b — ð: thanh dốc hơn (2026-12-19)
Designer: "cho thanh xéo nghiêng xíu nữa để khi bold không mất nét". Thanh ð −22° → **−34°** (gần vuông góc nét lên ở
chỗ cắt), giữ dài 0.56 W_o, dày 0.9 E, luật cách bụng ≥ 15 px. Ở Bold, đầu nét lên phía trên thanh không còn bị thanh che.

### R26b — LICENSE.txt trong zip (2026-12-19)
Designer: "thêm LICENSE.txt vào zip, giữ Installable". File `LICENSE.txt` (gốc repo) song ngữ Việt / Anh, cùng nội dung
R26 (all rights reserved, cấm dùng / sao chép / sửa / phân phối khi chưa có văn bản cho phép), ghi rõ v0.300 là bản thử
gửi riêng để góp ý. Cờ nhúng giữ **fsType 0 (Installable)**; LICENSE ghi rõ cờ nhúng không tự cấp quyền dùng font.
Mọi zip phát hành kèm LICENSE.txt ở thư mục gốc của gói.

### R26c — Liên hệ license (2026-12-19)
Designer: "email hello@dizai.studio". Mọi font: name ID 13 thêm "Licensing: hello@dizai.studio", name ID 14 (License
Info URL) = `mailto:hello@dizai.studio`. LICENSE.txt hai thứ tiếng ghi email liên hệ xin quyền.

### R26d — EULA bán (nháp, 2026-12-19)
Designer: "muốn bán dễ 1 lần cho tất cả các hạng mục web, pdf…", "không giới hạn người dùng, cập nhật miễn phí mãi mãi".
`EULA.txt` (gốc repo, song ngữ, bản nháp chờ luật sư): **một gói duy nhất**, mua một lần, vĩnh viễn, mọi mục đích (desktop,
web, PDF / ebook, app / game, video / broadcast, logo / nhãn hiệu), **không giới hạn người dùng** (kể cả tổ chức),
**cập nhật miễn phí mãi mãi**. Cấm: phát tán / bán lại file, đưa font vào sản phẩm bán lại tách được font, phát hành
font phái sinh, gỡ bản quyền. Bản build để bán (khi bắt đầu bán): name ID 13 → "licensed under the Đìzai Studio EULA",
zip thay LICENSE.txt bằng EULA.txt. Còn mở: nơi giải quyết tranh chấp (mục 9).

### R26e — Ba gói phát hành (2026-12-19)
Designer: "đóng gói các zip khác nhau: 1. bản đầy đủ cho Đìzai Studio dùng, 2. bản để bán, 3. bản Free Trial 1 weight
Regular duy nhất không có italic". `tools/package.py` (chạy sau build + QA) → `proof/dist/`:
1. **ZenDS-v0.300-Studio.zip** — hai họ × otf / ttf / woff2 (8 kiểu) + mọi file variable ([slnt,wght], [wght],
   -Italic[wght]); review.html; LICENSE.txt + EULA.txt + TRIAL-LICENSE.txt để tham chiếu. Font giữ name ID 13 "all rights
   reserved / not licensed" (R26c).
2. **ZenDS-v0.300.zip** (bán) — hai họ × otf / ttf / woff2 (8 kiểu) + variable [slnt,wght] (bỏ hai file [wght] cũ cho người
   mua đỡ rối); name ID 13 → "licensed under the Đìzai Studio EULA (EULA.txt): one-time purchase, all uses, unlimited users,
   free updates"; kèm EULA.txt, CAI-DAT.txt.
3. **ZenDS-v0.300-Trial.zip** — chỉ Regular chữ đứng của hai họ, otf + ttf (không woff2, không variable); đổi tên họ
   **"ZenDS Trial" / "ZenDS Rounded Trial"**, PS `ZenDSTrial-Regular` / `ZenDSRoundedTrial-Regular` (cả name table và CFF)
   để không trùng bản mua; name ID 13 "free for personal, non-commercial use only"; kèm TRIAL-LICENSE.txt song ngữ.
Cờ nhúng giữ Installable (fsType 0) ở cả ba gói.

## R53 — M, W, w: chéo trong là dải song song, đáy phẳng một nét (2026-12-19, thay phần M W w của R47 và R48 cũ)

Designer (Figma 2575:17164, nhóm 2740:978 / 985 / 992): "update M", "update luôn W và w", "dựa trên nó update cho
rounded luôn".

**Luật chung:** chéo trong là **dải song song bề ngang 36** (Bold), không loe. Mép trên mọc đúng từ **góc
trong-trên của nét bên cạnh** (thân M, chéo ngoài W w). Hai mép dưới gặp đường chân thành **đáy phẳng rộng đúng
một nét chéo**, nằm giữa chữ. Weight khác: bề ngang chéo w = `slant_w` co theo F; độ dốc giải để đáy luôn rộng đúng
một nét: **k = (c − x_góc + w/2) / h**; nách = (c − x_góc) / k.

- **M**: hai thân V, rộng 203 (−2d). Bold: chéo từ (56, 0) / (147, 0), đáy 83.5–119.5, nách 101.5 / **y 197.76**
  (R47: 157.76); mép dưới chéo gặp thân ở y 156.47. Nách theo weight: Regular 226.2 · Medium 216.8 · Semibold 207.7.
- **W** (nhóm Figma xoay 180°: W là M lật dọc): rộng 223. Chéo ngoài bề ngang **56** (R47: 54), tâm trên 28 → tâm
  chân 68, đối xứng quanh 111.5. Chéo trong mọc từ góc trong-dưới của chéo ngoài (96 / 127 trên đường chân), gặp nhau
  ở **đỉnh** thành mặt phẳng 93.5–129.5; nách cao **127.70** trên đường chân; chéo trong gặp chéo ngoài ở cao 135.18.
- **w**: đúng phép dựng W ở x-height (y 3 → 211), **cùng rộng 223** (bỏ w hẹp 204 và khe chữ V của R48 cũ).
  Nách cao **96.24** trên đường chân.
- Rounded dựng tự động từ cùng hình. Dẫn xuất tự dựng lại: М Cyrillic, Ŵ Ẁ Ẃ Ẅ ŵ ẁ ẃ ẅ. ™ giữ M nhỏ riêng (R14).
- So Figma ở Bold: M, W, w khớp đúng từng điểm (0.00 px).

## R54 — M, N, W mới (2026-12-19, thay phần M W của R53 và N của R28; w giữ R53)

Designer (Figma 2575:17164, nhóm 2744:13 M / 2744:34 W): "build lại M W và w". Nhóm w (2740:992) không đổi → giữ R53.

- **Luật chung:** hai chéo trong là **một khối** (V ở M, Λ ở W) với chéo **bề ngang 46** (Bold) và mặt phẳng ở mũi
  rộng **f = nét mảnh E** (Bold 36). Hai mép trong gặp nhau thành nách. Weight khác: chéo `slant_w(46, …)` co theo F,
  f = P.E.
- **M**: hai thân V, rộng 203 (−2d). Mép dưới chéo dốc 63.5 / 276, gặp đường chân ở c ∓ f/2 (Bold 83.5–119.5); mép
  trên cách mép dưới 46 → nóc thân kéo dài tới 66 / 137; nách **y 154.30** (R53: 197.76). Mép dưới gặp thân ở y 156.47.
- **W** (không còn xoay): rộng 223. Chéo ngoài bề ngang 56, tâm trên 28 → tâm chân 58 (chân 30–86), đối xứng quanh
  111.5. Khối Λ: đỉnh phẳng 93.5–129.5; mép trong chéo trong chạm đúng **góc trong chân chéo ngoài** (Bold 86 / 137);
  nách **y 144.45** (cao 131.55 trên chân). Chéo trong cắt mép trong chéo ngoài ở y 123.95.
- **N** (nhóm 2744:133, "update N lần nữa"; bản 2744:40 trước đó dày 46): chéo **bề ngang 43** (R28: 36) nối góc trong
  trên-trái → góc trong dưới-phải; Bold nách y 134.71 (phải) / 141.29 (trái). Rộng 153 (−2d) như cũ. Dẫn xuất: Ñ Ń Ň Ņ Ŋ…, И Cyrillic (nếu dựng từ N).
- **w**: giữ R53 (M lật dọc ở x-height, rộng 223).
- So Figma ở Bold: M, N, W, w khớp đúng từng điểm (0.00 px).

## R55 — M, W mới (2026-12-19, thay phần M W của R54; N giữ R54, w giữ R53)

Designer: "update M", "update luôn W" (Figma 2575:17164). Toạ độ Figma, y tính từ đỉnh cap xuống.
- **M** (nhóm 2744:213): rộng 203 (−2d), hai thân V. Mép ngoài hai chéo dốc **69.5 / 276** (R54: 63.5), gặp chân ở
  c ∓ f/2 (đáy phẳng f = E, Bold 36), gặp mép trong thân ở Bold y 166.79. Mép trong chéo mọc đúng từ **góc trong trên
  của thân (V, 0)** (R54: nóc thân kéo dài tới 66 / 137), dốc dx/dy **0.2612**; nách Bold **(101.5, 174.2)**.
  Chéo không còn bề ngang riêng: bề dày chéo đi theo V (Regular nách y 214.8).
- **W** (nhóm 2744:176, xoay 180° — đã lật lại): rộng **243** (R54: 223). Chéo ngoài bề ngang 56 (Bold), tâm trên 28 →
  tâm chân **68** (R54: 58). Khối Λ giữa: đỉnh phẳng f = E, chéo bề ngang 46 (Bold, mép ngoài dốc 53.5 / 276); mép trong
  mọc từ góc trong chân chéo ngoài (Bold 96 / 147), dốc **0.9195 × mép ngoài**; nách Bold **(121.5, 132.9)**; mép ngoài Λ
  cắt mép trong chéo ngoài ở Bold y 140.21.
- Figma lệch đối xứng ±0.4 px (nách M 101.77 / W 121.88): lấy trung bình, dựng đối xứng.
- So Figma ở Bold: các điểm M, W khớp (≤ 0.4 px, chỉ phần lệch đối xứng).
