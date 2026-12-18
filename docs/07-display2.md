# DS — ZenDS Display v2 · chỉ chữ hoa, dựng theo Figma 2496:1347 (2026-12-18)

Designer: "Display sửa không có viết thường. Dùng phát triển dựa trên glyph này" (Figma `2496:1347`, "Frame 10":
A–Z, 0–9, Bold) · "có thụt dấu" · "dùng bộ dấu của ZenDS" · "các ký tự đặc biệt cũng dựng lại trên cùng nguyên tắc".
Code: `tools/display2.py` (cài bằng `install()` trong `build_r21.py display`). Bản Display cũ (R21–R23, dấu mảnh R21t)
lưu trong lịch sử git.

## Hệ nét (đọc từ outline Figma, Bold)

| Phần | Bold (px) | Weight 400–700 |
|---|---|---|
| Thân đứng V | 56 | `P.V` (34.8 / 42 / 48.8 / 56) |
| Nét ngang mảnh H (nóc, thanh, đáy vòng, chân L E Z, cờ 1) | 32 | `P.F(32)` (22.3 … 32) |
| Chéo "\\" đậm (A V W X Y K-chân Z 7) | bề ngang 54–60 | `slant_w` |
| Chéo "/" mảnh (V W X Y K-tay M N Q-đuôi 4) | vuông góc ≈ 31–32 | `slant_w` |
| Lòng vòng | viên thuốc rộng 38, bán kính 19 | rộng 94 − V (giãn bù) |
| Đường chữ hoa / chân / overshoot | 0 / 276 / −3 & 279 | cố định |

- **DS1** — Display = chữ hoa + số mới (bảng dưới) + bộ dấu ZenDS (R23, `set_style('sans')`) + ss01 thụt dấu (TC0–TC12).
  Hàm dựng mới thay cả tên toàn cục trong construct → ký hiệu dựng từ chữ ($ từ S, ¥ từ Y, T_T…) đi theo hình mới.
- **DS2** — mọi nét ngang dùng chung "B" của ký hiệu (ngoặc, gạch nối, thanh toán học, mũi tên, chân £, nóc ?…) = nét
  mảnh H = F(32): ký hiệu cùng tương phản với chữ. Hình dựng bằng dời điểm theo `_hB` (ẞ, Cyrillic riêng) giữ khung
  ZenDS (`_hB = 32 − B`, bằng 0 ở Bold).
- **DS3** — dời theo weight như R21: mỗi thân / tường đứng giữ mép trái Bold, mỏng về bên phải; lòng giữa các tường
  giãn bù; nóc giữ mép trên, đáy giữ mép dưới, thanh giữa giữ tâm. **DS3b**: không để hai mép trùng khít trên đoạn tiếp
  tuyến (U 400 từng mất bụng): bụng cắt ở 136, thân xuống 138.5.
- **DS4** — chữ có đường cong tự do (B D P R S 2 3 5 6 8 9) lấy đúng outline Bold của Figma, dời điểm neo và tay nắm
  theo vùng: x trong tường đứng co V/56, y trong tường ngang co H/32, vùng lòng giãn bù (hàm tuyến tính từng khúc).
  Bold trùng Figma tuyệt đối (XOR = 0 u²).
- **DS5** — vòng: O, 0 tay nắm ngang 0.6856 (tròn); C G Q U J tay nắm 0.8187 (vai vuông); tay nắm đứng 0.5404; weight
  khác dò tay nắm cho thành vòng = F(độ dày Bold) (R21j `kfit`).
- **DS6** — tâm thanh giữa E F H, khối nối K, tâm eo B 130, đáy bụng P R 134 (Figma 118–150).
- **DS7** A đỉnh bằng 40…116, chân 54 song song mép ngoài, lòng tam giác nhọn đỉnh ở y = H, thanh tâm 204.
- **DS8** C miệng 118–158 (40) cắt ngang từ tâm lòng. **DS9** G mở 90 → thanh tâm 134 thò vào lòng 6 qua tâm, khối
  phải thẳng xuống chân, khấc chéo góc dưới từ W − 22 (dốc 14.87 / 7.88).
- **DS10** J thân phải tới 138, đầu nét trái cắt ngang ở 186. **DS11** K tay mảnh "/" (36, dốc 0.5077), khối nối H,
  chân đậm 56 (dốc 17.2 / 123.5), góc trên-phải chân bo cung Figma (co V/56).
- **DS12** M tương phản: thân trái mảnh H, "\\" đậm 56 (58 / 276), "/" mảnh 32 (60 / 276), thân phải V.
- **DS13** N hai thân V, chéo mảnh chỉ trong lòng (độ dày vuông góc F(31.2)).
- **DS14** Q đuôi mảnh dốc 66 / 114, bề ngang 36, nóc đuôi 162 trong lòng.
- **DS15** V "\\" đậm 56 (48 / 276) + "/" mảnh 32 (51 / 276), đáy bằng. **DS16** W hai chéo ngoài đậm thu 54 → 44,
  hai chéo trong mảnh 32 (34 / 276), đỉnh giữa bằng 35, đối xứng.
- **DS17** X "\\" đậm 56 (120 / 276); "/" mảnh gãy ở giao điểm: nửa trên tới mép phải chéo đậm, nửa dưới từ mép trái
  (dốc 60 / 138). **DS18** Y hai tay đối xứng dốc 60 / 138, thân V canh theo chéo đậm. Z chéo đậm 56 (76 / 212).
- **DS19** 0 = vòng O + vạch đứng giữa lòng rộng F(16), cao 48 (114–162). 1 cờ vuông 32 × H. 4 mở: chéo mảnh từ góc
  trên-trái thân, thanh tâm 202 thò 20. 7 chéo đậm 60 (70 / 244). 9 = 6 xoay 180°.
- **DS21** — chỉ chữ hoa: mọi chữ thường (Latin, Việt, Cyrillic, ĸ ı ȷ ſ) không có glyph riêng — bảng mã trỏ thẳng vào
  glyph chữ hoa (cùng bề rộng, kerning, ss01; nhân bản glyph từng làm kerning phình 60 nghìn ngoại lệ). ß → SS qua ccmp
  (glyph ß hiện như ẞ khi ccmp tắt). Bỏ chữ ghép ff ft tt tf; giữ T_T (dlig). QA: x-height kỳ vọng = 690 (W4), không
  đòi liga ft tt tf (Q7).
- **DS22** — ss01 thụt dấu (TC0–TC12) có trong Display; gõ chữ thường có dấu cũng được thụt (cùng glyph chữ hoa).
- **DS23** — © ®: vòng oval (tay nắm như O), thành đứng 0.575 V, thành ngang 0.575 H, lòng viên thuốc; chữ C / R của
  Display ở bảng nét nguồn × 1.15 (như R25), thu 0.5, canh tâm 138, khe 24. ™: T M Display thu 140 / 276, khe 12.

## Còn để ngỏ
- ẞ, & , @, §, Cyrillic riêng (Ж Ф Щ Я…): còn khung ZenDS (nét ngang đã theo DS2 khi dựng bằng B). Cần mẫu designer.
- Số khoanh ①…⑨ vòng đều nét (R25), chưa có tương phản Display.

## DS24 — kerning và QA bản chỉ hoa (18/12)

- kern.py: bản không có `n` thì không có vùng x-height; mọi cặp đo ở vùng chữ hoa (ref H|H).
- qa.py (ZEN=ZenDSDisplay): bỏ cặp kinh điển có chữ thường (r. y. To Yo Ty), bỏ đo x-height / overshoot o, bỏ kiểm chạm dấu với ký tự thường (à → À đã đo qua À).
- Kết quả: qa 11/11 × 4 weight, qa_weight 17/17; 637 glyph mỗi weight.

## DS25 — chéo N nối góc ở mọi weight (18/12, designer: "N weight khác bị sai")

- Lỗi: chéo N giữ tâm (·, 138) và dốc cũ; ở Bold (lòng 32) chéo chạy đúng góc trên thân trái → góc dưới thân phải, nhưng
  ở weight nhẹ lòng rộng ra (88 − V) nên chéo hụt cả hai góc.
- Luật: mép trên chéo qua (xa, 0), mép dưới qua (xb, 276) ở mọi weight; độ dày vuông góc t = F(31.2); độ dày đứng vt giải
  từ t = vt·gw / hypot(gw, 276 − vt). Bold ra đúng hình Figma (vt = 138).

## DS26 — bản variable: © ® bị tô kín (18/12, designer: "đổi weight cái vỡ glyph hết trơn")

- Lỗi: build đặt chiều contour cho bản variable bằng phép thử "điểm nằm trong" trên đa giác chỉ gồm điểm neo; vòng oval
  4 điểm neo thành hình thoi → lòng vòng © ® bị coi là viền ngoài → cùng chiều → tô kín ở mọi weight.
- Luật: phép thử làm phẳng cả đoạn cong (8 đoạn / cung).
- QA mới `tools/qa_vf.py` (V1–V3): không glyph nào dùng hình Bold thay; nonzero = evenodd ở 7 mức weight; raster bản
  variable = bản tĩnh ở 400 / 500 / 600 / 700. qa.py chỉ đo font tĩnh nên không bắt được lớp lỗi này.

## Dừng (2026-12-18)

Designer: "Bỏ luôn bản display vì lỗi nhiều quá. không tốn effort nữa". Display không còn build, QA hay nằm trên trang
review. Mã (tools/display2.py), rule book DS1–DS26 và font cuối cùng giữ trong git để tra cứu.
