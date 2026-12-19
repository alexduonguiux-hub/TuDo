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
  râu): 67 chữ Việt + Ĉ Ĝ Ĥ Ĵ Ŝ Ŵ Ŷ Ć Ĺ Ń Ŕ Ś Ź Ẃ Ẁ Ñ Ĩ Ũ Ĕ Ğ Ĭ Ŏ Ŭ… Chữ mang dấu khác: xem TC10.
- **TC7 — OpenType**: glyph `<tên>.ss01`, feature `ss01` (tên: xem TC7b), chạy sau ccmp nên chuỗi tổ hợp
  (A + ́) cũng được thụt. Advance và lề giữ như chữ gốc.
- **TC8 — kerning**: bản ss01 vào cùng lớp kern với chữ gốc; vùng dấu tính từ 440 u (thân thấp nhất ≈ 64 % cap) nên
  dấu nằm ngang vùng chữ hoa vẫn được chặn va chạm (khe ≥ GAP_MARK) với tay T, F, nóc 7…
- **TC9 — Δ làm tròn về số nguyên đơn vị font** (0.4 px). Hạ lẻ đơn vị làm toạ độ dấu làm tròn khác bản gốc; Ể Regular
  từng lệch 0.7 u, lề phải −30.26 vượt R14 (−30).
- **TC10 — mọi dấu trên khác** (designer 18/12: "thêm ss01 cho Ä Å Č Ā nữa"): chữ hoa có dấu trên (lớp kết hợp 230)
  ngoài bộ dấu Việt — Ä Ë Ï Ö Ü Ÿ Ẅ Å Ů Ā Ē Ī Ō Ū Ċ Ė Ġ Ż İ Č Ď Ě Ň Ř Š Ť Ž Ő Ű và Cyrillic Ё Й Ѓ Ќ Ў Ї Ѐ Ѝ. Tách
  contour dấu ngay trên glyph đã dựng: contour nằm trọn trên đường chữ hoa (đáy cao hơn ≥ 1.5 px) là dấu, còn lại là
  thân; thân co theo TC1–TC5, dấu hạ Δ (TC9). Ľ (nêm nháy cạnh thân, không nằm trên) không có bản ss01. Chữ chỉ có
  dấu dưới (Ç Ą Ș) giữ nguyên. Hệ số Bold: Ä 0.76 · Å 0.68 · Č 0.75 · Ā 0.83 · Ě 0.65 (thấp nhất) — không cần TC5.
- **TC11 — dấu nặng cũng thụt** (designer 18/12: "dấu nặng cũng phải thụt nha", mẫu THỤT): chữ hoa có dấu nặng
  (Ạ Ẹ Ị Ọ Ụ Ỵ, Ặ Ậ Ệ Ộ Ợ Ự…) — đáy dấu nặng về đúng đường chân (y 276 / 0 u), thân nâng lên đúng bằng phần dấu
  thò dưới chân (db, làm tròn đơn vị font theo TC9), khe thân–dấu giữ như bản gốc (16 px). Thân co theo TC1–TC5 với
  tổng độ co Δ + db (đỉnh hạ Δ, chân nâng db). Chữ chỉ có dấu nặng (Ạ Ọ Ụ) nay cũng có bản ss01; râu ơ ư theo thân.
  Hệ số Bold: Ạ 0.78 · Ụ 0.83 · Ỵ 0.86 · Ợ 0.78 · Ộ 0.55 · Ặ 0.54. Proof: `proof/tucap-tc11.png`.
- **TC12 — râu ơ ư bám đỉnh thân** (designer 18/12: "Chữ Ứ thụt bị lỗi nét chỗ sừng"): trước đây râu dời theo f tại
  chân râu (y ≈ 20, nằm trong thân đứng U đang co) nên dời ít hơn đỉnh thân → râu treo cao hơn nóc thân, gãy nét ở
  chỗ nối. Nay râu giữ hình và dời đúng bằng độ hạ của đỉnh thân (f(đỉnh) − đỉnh = Δ); chân râu cắm sâu hơn vào thân,
  chỗ nối liền như bản gốc. Áp cho Ớ Ờ Ở Ỡ Ợ Ứ Ừ Ử Ữ Ự ở mọi weight, ZenDS và Rounded.

## TC13 — dấu nặng thụt ở Rounded (18/12)

- Lỗi: TC11 nâng chân theo chấm vuông ZenDS; Rounded thay chấm vuông bằng chấm tròn Ø 1.128·√(w·h) (RD6) lớn hơn, nên
  chấm chạm chân (Bold: dính thành 1 contour → bản variable phải dùng hình Bold thay cho 9 chữ Ẹ Ệ Ị Ọ Ộ Ợ Ụ Ự Ỵ).
- Luật: chân nâng = đáy chấm SAU CÙNG (rounded.install() đặt TC.DOT_H = Ø chấm tròn); chấm dời để đáy về đường chân
  → khe chấm–chân như bản không thụt ở mọi weight.

## TC14 — dấu không dính chữ khi thụt (18/12, designer: "lưu ý k để dấu dính vào chữ khi thụt")

- Lỗi đo được: ZenDS Ồ Ố Ổ Ỗ Ộ ss01 khe dấu–chữ 28 → 24 u (vòng O co theo vùng mềm nên đỉnh vòng hạ ít hơn Δ); Display
  Ĝ Ġ Ờ hụt 3–6 u.
- Luật: khe nhỏ nhất dấu ↔ thân (kể cả râu ơ ư) của bản ss01 ≥ khe của bản thường. Hụt bao nhiêu, thân co thêm bấy
  nhiêu (làm tròn lên đơn vị font); đỉnh dấu vẫn ở đường chữ hoa. Áp cho cả TC0 (bộ dấu Việt) và TC10 (dấu tách contour).
- QA mới `tools/qa_ss01.py`: S1 số contour X.ss01 = X (không dấu nào nhập vào thân); S2 khe ≥ min(khe X, 30 u) − 2 u.

## TC15 — I chấm trong ss01 (18/12, designer: "bật ss01 thì chữ I sẽ có dấu chấm giống i thường, nhưng giữ độ cao chứ k lùn như i")

- I.ss01 = chấm của i (rộng V, cao E; Rounded: chấm tròn RD6) đỉnh ở đường chữ hoa + khe 20 px như i + thân I co theo
  TC1–TC5 → cả chữ cao đúng chữ hoa. Display: i hiện như I nên ss01 cũng cho i có chấm.

## TC16 — dấu bản thụt đúng vị trí ngang của bản thường (18/12)

- Lỗi: Ĵ.ss01 đặt dấu mũ giữa hộp chữ J (lệch trái, xuống sát đầu thân: khe 61 → 32 u ZenDS, 51 → 17 u Rounded) trong
  khi Ĵ thường đặt dấu trên thân.
- Luật: dấu của bản thụt dời ngang về đúng tâm cụm dấu của glyph thật trong font (Ĵ dựng ở latin, không phải compose), trừ chữ có râu (râu dính thân). TC14 nhắm khe
  ≥ khe bản thường + 0.4 px để làm tròn toạ độ khi xuất font không ăn vào khe.

## TC17 — kerning chữ thụt không nhảy (18/12, designer: "Kerning khi thụt chữ bị nhảy", ảnh ƯỢC)

- Lỗi: kern.py coi mọi thứ trên 440 u của bản ss01 là vùng dấu (đòi khe 60 u) → vai O, đỉnh thân bị tính như dấu:
  ƯỢ ss01 giãn +35 u (ZenDS, Rounded), ỢC mất kern −10 (Display), LỜ giãn 5–10.
- Luật: dấu đã thụt nằm trong vùng chữ hoa nên tính khe như nét chữ (≥ GAP_MIN 26 u), không đòi khe dấu 60 u. (Bản
  thử "vùng dấu từ đáy dấu thật" vẫn để TÃ ÃT VÃ YÃ giãn +20…+35 vì dấu thụt nằm ngang tầm tay T V Y.)
- QA S3 (qa_ss01.py): mọi cặp chữ hoa / số với chữ thụt, bật ss01 không giãn hơn tắt quá 5 u.

- **TC7b — Tên ss01 (19/12/2026)**: designer hỏi "Sao không dùng tiếng Anh". Tên mặc định (name 3 1 0x0409, ứng dụng nào cũng đọc) là "Tucked capital accents". Kèm tên tiếng Việt "Thụt dấu chữ hoa" ở 0x042A, chỉ hiện khi giao diện ứng dụng là tiếng Việt.
