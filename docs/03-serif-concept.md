# ZenDS Serif — concept (S1–S12, chờ duyệt)

2026-12-16 · Designer: "dựa trên bản này có thể làm một bản serif được không?" → chọn **serif có tương phản**,
**family riêng**. ZenDS và ZenDS Display giữ nguyên. Đơn vị px như rule book (1 px = 2.5 u, hoa 0–276).

## Ý tưởng

Giữ **khung** ZenDS: chữ hẹp, vai vuông siêu elip, lòng chữ nhật bo r19, cao x / hoa, bề rộng, khấc nách.
Đổi **bảng nét** sang tương phản trục đứng (kiểu chữ hiện đại hẹp — "Scotch / Didone condensed" thập niên 1830–60 trên
áp-phích), và thêm **chân có bracket** dựng bằng luật. Không vẽ lại từng chữ: mọi thay đổi là module.

Phân biệt với Đìzai Serif (chữ khắc loe nét, chân nêm, bút dẹt trục nghiêng): ZenDS Serif trục **đứng**, chân **ngang
mảnh có bracket tròn**, vai vuông — không loe, không nêm.

## Luật đề xuất

**S1 — bảng nét.** Nét đứng giữ của ZenDS (V: 34.8 / 42 / 48.8 / 56). Nét ngang mảnh **H = 0.42 V ở Regular →
0.32 V ở Bold** (tương phản tăng theo weight, như chữ hiện đại; tỉ lệ nội suy tuyến tính theo weight):

| weight | V | H (đề xuất) | ZenDS B hiện tại |
|---|---|---|---|
| 400 | 34.8 | 14.6 | 30.9 |
| 500 | 42.0 | 16.2 | 36.8 |
| 600 | 48.8 | 17.2 | 42.3 |
| 700 | 56.0 | 17.9 | 48.0 |

Mọi số nét ngang (thanh H E F A, nóc / đáy vòng, thanh e, gạch ngang của 4 5 7 …) lấy từ H. Lòng chữ cao thêm đúng phần
nét ngang mỏng đi (nóc / đáy vòng giữ mép ngoài, mép trong lùi ra).

**S2 — vòng (o O C G Q D U 0 6 9 …).** Trục đứng: dày nhất V ở hai hông, mỏng nhất H ở đỉnh / đáy. Vòng ngoài giữ
siêu elip ZenDS; lòng thành siêu elip cao hơn (κ dò như kfit R21j cho đúng độ dày từng góc), vẫn vai vuông.

**S3 — chân (serif) đầu thân thẳng** — H I L T E F … và thân chữ thường ở đường chân:
- dày **H**, dài mỗi bên **0.55 V** (Bold 31, Regular 19) — chân ngắn, hợp chữ hẹp;
- **bracket** = cung ¼ tròn bán kính **0.45 V** nối chân vào thân (một đường cong G1, không gãy);
- đầu chân cắt vuông.

**S4 — chân đầu nét chữ thường trên** (n m r i j l b d h k p u …): chân ngang chỉ phía trái, cùng dày / dài / bracket
như S3 (không nêm nghiêng, giữ trục đứng).

**S5 — chéo (A V W M N X Y K k v w x y z).** Theo trục đứng: chéo đi từ trên-trái xuống phải dày (V), chéo ngược mảnh
(**0.45 V**). Đầu chéo ở đường kẻ có chân S3 (A V W X Y K: chân ngang nằm trên đường chân / đỉnh hoa).

**S6 — đầu nét hở (C G S c e s a r f j y 2 3 5 6 9 ?).**
- Hoa C G S: chân mỏ đứng (beak) — đoạn đứng dày V cao **0.9 V** ở đầu nét mảnh.
- Thường a c r f j y, số 2 3 5 6 9: **đầu tròn (ball)** đường kính **1.05 V** — đặc trưng của chữ hiện đại.
- e: đuôi mảnh cắt dọc, không ball.

**S7 — thanh ngang (H E F A e t f, 4).** Dày H; e: thanh H, mắt e giữ vị trí ZenDS.

**S8 — S / s.** Sống dày V ở giữa, mảnh H ở hai đầu cung; đầu nét theo S6.

**S9 — số.** Lining; 1 có chân S3; 2 3 5 6 9 ball S6; 4 7 chéo theo S5; 0 theo S2.

**S10 — dấu tiếng Việt.** Giữ vị trí / khoảng cách ZenDS (R9…). Sắc / huyền / hỏi / ngã mảnh dần (đầu dày V·0.8 →
đuôi H), mũ / trăng nét H–V theo trục đứng; chấm (nặng, i, câu) tròn đường kính 1.05 V (cùng ball S6).

**S11 — bề rộng / khoảng cách.** Khung giữ bề rộng ZenDS; chân thêm vào lề: lề thân thẳng +0.55 V (chân không chạm
nhau: khe chân–chân ≥ 0.3 V ở "nn", "HH"). Kerning làm sau khi hình đã duyệt.

**S12 — family.** "ZenDS Serif", PostScript ZenDSSerif-Regular / -Medium / -SemiBold / -Bold, variable 400–700,
cùng metrics R44 (905 / −215).

## Bước tiếp theo (sau khi duyệt concept)

1. Control set ở 4 weight: **H O n o a e s S A V K 2 ?** + dấu (á ầ ẩ ơ ư đ Ấ Ặ Ở), mỗi weight một hàng mực + một hàng
   dựng hình.
2. Duyệt → toàn bộ charset → QA → kerning → xuất bản (OTF / TTF / variable / WOFF2, Figma, zip).

## Điểm cần designer quyết

- **Độ tương phản** (S1): H = 0.42 → 0.32 V (đề xuất), nhẹ hơn (0.55 → 0.45 V, kiểu Scotch / transitional) hay mạnh
  hơn (0.30 → 0.20 V, kiểu Didone)?
- **Đầu nét chữ thường** (S6): ball (đề xuất) hay cắt dọc như ZenDS?
- **Chân chữ thường trên** (S4): chân ngang (đề xuất) hay chân nêm nghiêng truyền thống?
