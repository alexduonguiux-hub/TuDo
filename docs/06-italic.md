# IT — ZenDS Italic · ZenDS Rounded Italic (2026-12-18)

Designer: "Thêm italic" → chọn **oblique có hiệu chỉnh**, **10°**, cho **ZenDS** và **ZenDS Rounded**.
Code: `tools/italic.py`, build `python3 tools/build_r21.py sans|rounded italic`. Bản đứng không đổi.

- **IT1 — nghiêng 10°**: x' = x + tan 10°·(Y0 − y). Nét ngang giữ ngang; nét đứng nghiêng 10°. Độ dày nét đứng đo ngang
  giữ đúng bảng nét (đo vuông góc mỏng đi cos 10° = 0.985, dưới ngưỡng thấy được — như Helvetica / Univers Oblique).
- **IT2 — tâm nghiêng giữa vùng x-height** (Y0 = (LCY + BASE) / 2 = 170.5 px): thân chữ thường giữ chỗ trong ô chữ,
  advance và lề như bản đứng; phần trên (ascender, chữ hoa, dấu) đổ sang phải, descender sang trái.
- **IT3 — chấm và đầu phẩy tròn vẫn tròn** (Rounded RD6 / RD7): vòng được dựng sẵn ở dạng nghiêng ngược quanh tâm của
  nó, phép nghiêng chung đưa về đúng vòng tròn; tâm chấm đi theo phép nghiêng. Chấm vuông của ZenDS nghiêng thành
  hình bình hành, cùng nhịp với thân.
- **IT4 — thứ tự**: dựng chữ đứng → ss01 (TC) → bo góc (RD, góc bo trên hình đứng) → nghiêng. Logo U+E000 / U+E001
  giữ đứng.
- **IT5 — OpenType**: post.italicAngle −10°, hhea caret 1000 / 176, fsSelection bit ITALIC, macStyle italic.
  Tên: ZenDS Italic / Medium Italic / SemiBold Italic / Bold Italic (Italic và Bold Italic là cặp RIBBI của family
  ZenDS; Medium, SemiBold qua name ID 16 / 17). File `ZenDS-Italic`, `-MediumItalic`, `-SemiBoldItalic`,
  `-BoldItalic`; variable `ZenDS-Italic[wght]`. Tương tự cho ZenDSRounded.
- **IT6 — kerning, QA**: kerning đo lại trên hình đã nghiêng (R16 như bản đứng); QA chạy trên bản Italic
  (`qa.py Italic`, `ITALIC=1 qa_weight.py`). Q5 (lề, R14) đo trên trục nghiêng: bỏ nghiêng quanh Y0 rồi mới đo —
  chữ nghiêng đổ ra ngoài ô theo chiều đứng là đúng. Dung sai −30.5 u thay −30 u: toạ độ nguyên sau khi nghiêng lệch
  tối đa 0.5 u khi đo lại trên trục nghiêng (Î Ĵ Ể Ĭ từng −30.03 … −30.38).

## IT7 — bản variable nghiêng tự nhận là nghiêng (2026-12-18, designer: "italic sao không variable")

- Lỗi: STAT của hai file variable chỉ có trục wght. Khi cài cùng lúc ZenDS[wght] và ZenDS-Italic[wght] (cùng family
  "ZenDS"), app (Figma, macOS) không phân biệt được bản nghiêng có trục weight, gộp lại và chỉ giữ một bản; tên PS các
  instance nghiêng lại trùng font tĩnh (ZenDS-Italic …).
- Luật: STAT thêm trục ital — thẳng: Roman = 0 (lược bỏ, nối tới 1); nghiêng: Italic = 1; elidedFallbackName Regular /
  Italic. nameID 25 = ZenDS / ZenDSItalic (Rounded tương tự). Tên PS instance nghiêng: {PS}Italic-Variable-{kiểu}.
- Trên trang review (trình duyệt), Italic vẫn kéo weight liên tục như trước.
- Nếu máy đã cài bản cũ: gỡ cả hai file variable cũ rồi cài lại (macOS / Figma lưu đệm tên font).

## IT8 — một file variable cho cả weight và nghiêng (2026-12-18, designer: "bình thường là cài 1 file vừa kéo được weight vừa italic mà?")

Code: `tools/build_vf2.py sans|rounded` (sau `build_r21.py sans|rounded` và `… italic`, vốn ghi `out/vfdump_{PS}[Italic].pkl`).
File: `fonts/variable/ZenDS[slnt,wght].ttf / .woff2`, `ZenDSRounded[slnt,wght].ttf / .woff2`. Hai file riêng
`{PS}[wght]` và `{PS}-Italic[wght]` (IT7) vẫn giữ, cho ai cần tách.

- **IT8a — tám master**: 4 weight × thẳng (slnt 0) / nghiêng (slnt −10 = IT1). Khớp cấu trúc điểm cả 8 master bằng
  `compat.make_compatible` (chuẩn Bold thẳng). Glyph mà bản nghiêng lệch số contour so với bản thẳng → master nghiêng =
  bản thẳng nghiêng thuần 10° quanh Y0 (IT1, IT2); lần này: ZenDS Q, f_t; Rounded f_t (khác bản nghiêng tĩnh < 1 px).
- **IT8b — chiều contour** theo master Bold thẳng; chữ ghép chồng contour (R21z) giữ cờ OVERLAP.
- **IT8c — kerning**: mỗi master giữ bảng kern của chính nó (IT6), varLib nội suy; ở 8 góc advance + kern khớp font tĩnh.
- **IT8d — tên**: family ZenDS, instance Regular … Bold, Italic … Bold Italic (8); STAT wght + slnt (0 Upright lược bỏ,
  nối tới −10 Italic); nameID 25 = ZenDS; PS instance `ZenDS-Variable-{kiểu}`.
- **QA**: `VF2=1 qa_vf.py [Italic|Half]` — V1 không master nào phải thay hình, V2 nonzero = evenodd ở wght 400…700
  (bước 50) × slnt 0 / −5 / −10, V3 raster ở 8 góc = font tĩnh. ZenDS 12 + 12 + 8 đạt, Rounded 12 + 12 + 8 đạt.
- **Review**: ô gõ thử của proof/review.html dùng file gộp; thanh Nghiêng 0–10° điều khiển trục slnt, nút Italic đặt nghiêng 10°.
- **Cài**: chỉ cài MỘT file `ZenDS[slnt,wght].ttf` (và / hoặc `ZenDSRounded[slnt,wght].ttf`); không cài cùng font tĩnh
  hay hai file variable riêng của cùng family (app sẽ thấy trùng tên). Web dùng `.woff2` với `font-weight: 400 700;
  font-style: oblique 0deg 10deg`.
- **IT8e (18/12, designer: "kéo italic bị lỗi" — chân t méo ở mức nghiêng giữa)**: khớp điểm thẳng ↔ nghiêng trên bản
  nghiêng đã BỎ nghiêng (cùng hình học với bản thẳng), khớp xong nghiêng lại. Khớp thẳng hình nghiêng với hình đứng làm
  quy hoạch động ghép nhầm điểm (ZenDS 280, Rounded 718 glyph): đúng ở 0 / −10 nhưng méo ở −5.
- **IT8f — điểm chèn** (`compat._split_inserted`): đoạn dài 0 được chèn để bù điểm thiếu thì tách đoạn kề (thẳng / cong)
  đúng tỉ lệ như ở master có điểm thật, không để nằm ở góc (Ŧ, Ⅻ).
- **IT8g — làm sạch trước khi khớp** (`compat.simplify`): bỏ đoạn dài 0 và điểm thừa thẳng hàng. Mỗi weight có điểm
  thừa ở chỗ khác nhau (ч ZenDS: 600 ở đáy, 700 giữa thân) làm phép khớp ghép chéo → gờ ở 650 (sửa cả file [wght]).
- **QA V5 — nội suy mượt** (`tools/qa_interp.py <file>`): ở mức giữa mỗi cặp master kề nhau (wght 450 / 550 / 650,
  slnt −5; hai đầu slnt được nghiêng về ±5° trước khi so), hình không có mực nằm ngoài cả hai đầu, không hở chỗ cả hai
  đầu đều có mực (raster 0.25 px/u, bỏ viền 1 px, > 8 px = lỗi). Kết quả: trục slnt 0 lỗi ở cả hai family. Trục wght
  còn (có sẵn từ trước trong file [wght], chưa sửa): ZenDS ⑺ ↕ ⅐ ⅓ ⅕ (9–20 px); Rounded Italic Ⅷ (80 px ở 650) ⅓ ⑺ ⅐ ⅕.
- **V5b (19/12, designer: "sửa luôn Ⅷ và phân số khi kéo weight")**: đo lại vector thì Ⅷ, ⅐ ⅕ ⅒, ⑺, ↕ không méo —
  khe gạch chéo ↔ số ở phân số giữ đúng 12.9 / 24.3 u ở mọi weight. Các điểm V5 báo là khe hẹp giữa hai nét DỜI CHỖ khi
  chữ rộng ra (vệt 1–2 px chạy dọc khe). V5 bóc 2 lớp (bỏ vệt ≤ 4 px). Kiểm chứng: file lỗi cũ (chân t) vẫn báo
  106 glyph; sáu file variable hiện tại 0 lỗi. Không đổi glyph.
