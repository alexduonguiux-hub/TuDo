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
