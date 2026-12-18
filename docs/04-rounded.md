# ZenDS Rounded — luật RD1–RD5

2026-12-17 · Designer: "Dựa trên bản ZenDS thử làm bản rounded. Lưu ý, không bo tròn hoàn toàn, mà chỉ round nhẹ."

Không vẽ lại chữ. ZenDS Rounded = **toàn bộ glyph ZenDS** (khung, dấu bản sans R23, kerning đo lại) đi qua bộ lọc bo góc
`tools/rounded.py`, gọi trong `build_r21.py rounded`. ZenDS / ZenDS Display không đổi.

- **RD1 — góc lồi** (góc ngoài của mực: đầu thân, góc vai, đầu thanh, đỉnh chéo) bo bán kính **0.20 V**
  (400: 7.0 px · 500: 8.4 · 600: 9.8 · 700: 11.2 px). Bo theo nét nên mọi weight cùng một độ mềm.
- **RD2 — góc gấp (lõm) giữ sắc** (nách, khấc, chỗ thanh / tay gặp thân, góc lòng chữ) — designer: "các góc gấp k round
  nhé" (bản đầu bo 0.08 V, đã bỏ).
- **RD3 — thế nào là góc:** điểm neo có tiếp tuyến gãy ≥ 12°. Chỗ nối trơn của ZenDS không đổi.
- **RD3b — góc nhọn giữ sắc:** góc trong < 45° (gãy > 135°: mũi dấu trăng, mũi nhọn) không bo — bo những góc này
  sinh vòng xoắn nhỏ.
- **RD4 — góc nhỏ:** đoạn cắt mỗi bên ≤ 0.45 độ dài cạnh kề (bán kính co lại) → khấc, mũi nhọn, chân nhỏ vẫn giữ hình.
- **RD4b — cung bo < 1.5 px (3.75 u) bỏ, giữ góc sắc** (không thấy được; khi đổi sang bậc hai TTF lại phình ra ngoài).
- **RD5 — cung bo:** một đoạn Bézier tiếp tuyến với hai cạnh (G1), tay nắm 4/3·tan(α/4)·r (α góc quay) — cung tròn.
  Chiều mực lấy theo contour ngoài: góc lồi của lòng chữ là góc lõm của mực (RD2, giữ sắc).

Font: `fonts/{ttf,otf,woff2}/ZenDSRounded-*`, `fonts/variable/ZenDSRounded[wght]`.
- **RD6 — chấm tròn** (designer: "bản round đổi hết các dấu chấm, nặng thành tròn đi"). Mọi chấm (contour chữ nhật trục
  đứng rộng đúng V — chấm câu . : ; … ! ? ¡ ¿ · ÷, chấm i j, chấm trên ċ ė ġ ż İ, nặng — hoặc chấm vuông ≤ V: hai chấm
  ä ö ü ÿ, ⒈…) thay bằng **vòng tròn cùng diện tích**: Ø = 1.128·√(w·h). Chấm vuông giữ tâm (vượt đường kẻ như chữ
  tròn); chấm dẹt giữ cạnh gần chữ: nặng giữ mép trên, chấm i j / chấm trên giữ mép dưới → khe chấm–chữ không đổi.
- **RD7 — đầu dấu phẩy tròn** (designer: "đầu đấu , cũng tròn nhé"). Dấu phẩy dựng lại: đầu = chấm tròn RD6
  (Ø 1.128 V, cùng chấm câu, đáy chạm baseline-overshoot như chấm .), đuôi giữ độ dốc 22/44 và bề ngang nét ZenDS
  (`slant_w(P,28,22,44)`), mép phải đuôi tiếp tuyến vòng đầu, đáy y 320 như ZenDS. Áp cho , ; (`construct._comma`,
  `rounded.install()`); nháy ’ “ „ của ZenDS là nêm thẳng, không có đầu chấm → giữ nêm, chỉ bo góc RD1. Dấu phẩy dưới (ș ț ģ ķ ļ ņ ŗ, glyphset `COMMA`) dùng cùng hình nên cũng đầu tròn.

- **RD8 — lsb TTF lấy từ glyf** (build, 2026-12-17). Font TTF tĩnh trước đây ghi lsb (hmtx) theo bao của đường cubic,
  trong khi glyf lưu điểm quadratic. Ở cung bo, hai bao lệch nhau 3–6 u, và trình hiển thị căn glyph theo lsb nên cả
  glyph bị dời (Ibreve, Itilde, Lslash, × * ← →, ˘ ˜). Hai lỗi QA cũ là hệ quả của lỗi này: Q5 lề Ibreve −31 và Q8
  kern sâu hơn 1–2 u. Sửa: lsb = xMin của glyf, đúng như bản variable vẫn làm. Sau khi sửa, QA 13/13 cả 4 weight và
  qa_weight 17/17.

## RD9 — chấm dấu to hơn một chút (2026-12-18, designer: "tăng size các chấm dấu lên một chút trừ chấm chữ i")

- Chấm của dấu: dấu nặng, chấm trên chữ hoa (Ċ Ė Ġ Ż İ — dẹt V × F(17)) và hai chấm ¨ (vuông E × E, nhỏ hơn nét):
  Ø = 1.128·√(w·h) × 1.15. Chấm giữ mép phía chữ (nặng giữ đỉnh, chấm trên giữ đáy) → khe dấu–chữ không đổi.
- Giữ nguyên: chấm i / j / ˙ chữ thường (V × E), I chấm ss01 (TC15), chấm câu . : ; ! ? (V × V).
- TC13 (nặng thụt) đọc Ø mới qua TC.DOT_H.

## RD9b — mọi chấm dấu cùng một cỡ (2026-12-18, designer: "Sao chấm G còn nhỏ")

- Lỗi: RD9 giữ diện tích chấm vuông gốc. Chấm trên chữ hoa / nặng gốc dẹt (V × F(17)) nên tròn ra chỉ Ø 39.6 (Bold),
  nhỏ hơn hai chấm ¨ (Ø 46.7).
- Luật: mọi chấm dấu (nặng, chấm trên Ċ Ė Ġ Ż İ, ¨) Ø = 1.128 · E · 1.15 — Bold 46.7, Regular 31.9 (chấm i: 50.6 / 33.0).
  Giữ mép phía chữ như RD9.
