# TC — thụt chữ hoa có dấu (ss01) · ZenDS + ZenDS Rounded — CONTROL SET, chờ duyệt (2026-12-18)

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

Còn chờ duyệt: (1) mỗi chữ một chiều cao (Ấ thấp hơn Á) hay (2) gom bậc — mọi chữ dấu đơn một chiều cao, mọi chữ dấu
chồng một chiều cao. Sau khi duyệt: build ss01 (glyph `*.ss01`, kerning theo chữ gốc), QA, proof đủ 4 weight.
