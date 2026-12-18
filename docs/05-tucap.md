# TC — thụt chữ hoa có dấu (ss01) · ZenDS + ZenDS Rounded — đã duyệt (2026-12-18, designer: "ok")

Designer: "Thêm tính năng thụt chữ hoa có dấu xuống" → chọn: **đỉnh dấu = đường chữ hoa**, bật bằng **ss01**,
áp cho **ZenDS** và **ZenDS Rounded**. Code: `tools/tucap.py`. Proof: `proof/tucap-control.png`.

- **TC0** — chữ hoa có dấu trên (Á Ấ Ể Ỗ Ở…): thân hạ thấp đúng bằng chiều cao cụm dấu Δ, dấu giữ hình và khe
  dấu–chữ (gap), hạ theo → đỉnh dấu nằm đúng đường chữ hoa (y 0 / 700 u). Dấu dưới (nặng) và râu ơ ư không tính.
  Chữ không có dấu trên (Ạ Ơ Ư Đ) giữ nguyên.
- **TC1** — dải cứng = mọi nét ngang (nóc, thanh, đáy/nóc vòng): từ cạnh ngang (đoạn thẳng ngang hoặc cực trị y của
  đường cong) dò theo phương đứng tới mép đối diện. Dải cứng giữ độ dày.
- **TC2** — cạnh ngang có mực chạy dọc > 1.6 B là đầu thân (H I), không phải nét ngang → không giữ.
- **TC3** — phần còn lại (thân đứng, lòng, chéo) co cùng hệ số k; y' = f(y), chân cố định; điểm neo theo f, tay nắm
  theo f′ tại điểm neo → giữ G1, chéo vẫn thẳng.
- **TC4** — k ≥ 0.45 (lòng không co quá 45 %).
- **TC5** — khi cần co hơn (Ể Ề Bold: E ba thanh + dấu chồng), nét ngang mỏng đi, tối thiểu 0.75 (Ể Bold 0.83).

Hệ số Bold: Á 0.72 · É 0.61 · Ô 0.76 · Õ 0.73 · Ở 0.62 · Ấ 0.52 · Ể 0.45 / ngang 0.83.
Chiều cao thân: dấu đơn ≈ 82 % cap, dấu chồng ≈ 69 %, Ể Ẩ ≈ 64 %.

Duyệt control set: giữ **mỗi chữ một chiều cao** (thụt đúng theo cụm dấu của nó, cách 1).

- **TC6 — phạm vi**: mọi chữ hoa Latin dựng từ CAPS mà dấu đều thuộc bộ dấu Việt (huyền sắc hỏi ngã mũ trăng, nặng,
  râu): 67 chữ Việt + Ĉ Ĝ Ĥ Ĵ Ŝ Ŵ Ŷ Ć Ĺ Ń Ŕ Ś Ź Ẃ Ẁ Ñ Ĩ Ũ Ĕ Ğ Ĭ Ŏ Ŭ… Chữ mang dấu khác (Ä Å Č Ā Ç…) không có bản ss01.
- **TC7 — OpenType**: glyph `<tên>.ss01`, feature `ss01` (tên "Thụt chữ hoa có dấu"), chạy sau ccmp nên chuỗi tổ hợp
  (A + ́) cũng được thụt. Advance và lề giữ như chữ gốc.
- **TC8 — kerning**: bản ss01 vào cùng lớp kern với chữ gốc; vùng dấu tính từ 440 u (thân thấp nhất ≈ 64 % cap) nên
  dấu nằm ngang vùng chữ hoa vẫn được chặn va chạm (khe ≥ GAP_MARK) với tay T, F, nóc 7…
- **TC9 — Δ làm tròn về số nguyên đơn vị font** (0.4 px). Hạ lẻ đơn vị làm toạ độ dấu làm tròn khác bản gốc; Ể Regular
  từng lệch 0.7 u, lề phải −30.26 vượt R14 (−30).
