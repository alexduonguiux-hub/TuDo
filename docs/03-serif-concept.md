# ZenDS Serif — HUỶ (2026-12-17: designer "bỏ đi"; code và proof đã xoá, giữ ghi chép)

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

---

## Control set v1 (2026-12-16) — duyệt concept: "theo đề xuất, dựng bộ chữ mẫu đi"

Mã: `tools/serif.py` (ZenDS / ZenDS Display không đổi). Proof: `proof/serif-control-s1.png` (H O A V K S 2 ? n o ɑ e s u,
4 weight, hàng mực + hàng dựng hình sinh từ code), `proof/serif-control-dau-s1.png` (á ầ ẩ ơ ư ố ể Ấ Ặ Ở).

Đã dựng đúng như đề xuất: S1 (H = 0.42 → 0.32 V), S2, S4 (chân đầu trái chữ thường), S5 (chéo lên-phải 0.45 V: chân trái A,
chéo phải V, tay K, chéo 2), S6 (đầu tròn Ø 1.05 V ở 2 ?), S7 (thanh H A e = H), chấm ? tròn Ø 1.05 V.

**Hai luật phải chỉnh khi dựng (nguyên lý: chân không được chạm nhau):**

- **S3b — chân ngắn lại.** Lòng H ZenDS Bold chỉ 32 px (0.57 V); hai chân trong 0.55 V + bracket 0.45 V sẽ dính thành
  một tấm đáy. Chân dài **0.40 V** mỗi bên, bracket **r 0.30 V** (cung ¼ tròn tiếp tuyến cả mép thân và mặt chân, kể cả
  mép chéo A V K), đoạn phẳng ở đầu chân ≥ 0.10 V.
- **S11b — lòng rộng thêm Δ theo weight.** Δ = 1.415 (V − V₄₀₀) = **0 / 10.2 / 19.8 / 30.0** px (400 / 500 / 600 / 700),
  cộng vào lòng mọi chữ (cả chữ tròn, để H : O giữ tỉ lệ ZenDS). Khe chân–chân trong H n ≥ 0.30 V ở mọi weight
  (Bold 17.2 ≥ 16.8). Chữ dựng bằng remap (s S 2): điểm neo bên phải lòng dời +Δ, bên trái đứng yên, giữa nội suy.

**Giữ từ ZenDS, chờ designer xem:** sống S / s giữ độ dày ZenDS (S 0.77 V, s 0.66 V) thay vì V; đầu S là đoạn đứng dày V
sẵn có (đóng vai mỏ S6); ɑ / u giữ khấc ZenDS, thêm gai chân phải; dấu đang là dấu ZenDS với nét ngang H (S10 dấu mảnh dần
và chấm nặng tròn làm ở vòng sau); đỉnh A giữ bằng.

---

## v2 — Didone dựng lại khung (D1–D12, 2026-12-16)

Designer xem v1: "Không đẹp". Chẩn đoán: chân Didone gắn lên khung grotesk hình học (vai vuông, lòng viên thuốc, khấc,
A đỉnh bằng, ɑ) → hai hệ đánh nhau. Designer chọn **"Didone dựng lại khung"**. v1 (S3b, S11b) bỏ. Chỉ giữ của ZenDS: cao
chữ hoa / x-height / đường chân, nét đứng V, chữ hẹp. Mã: `tools/serif.py` (viết lại). Proof: `proof/serif-didone-control.png`,
`proof/serif-didone-dau.png`.

- **D1 bảng nét.** V như ZenDS; H = V·(0.42 → 0.32) (400 → 700).
- **D2 bề rộng theo lòng.** Lòng H = 50 + 0.15 (V − 34.8) (50 → 53.2, gần cố định: chữ rộng ra đúng bằng phần nét tăng).
  H n = 2V + lòng (+2 n); O = +8; o = +4; A V = +26; K = +22; S = +4; s = −8; 2 = 0; ? = −6.
- **D3 vòng trục đứng.** Elip ngoài (κ 0.62) trừ elip lòng (κ 0.66) thu vào V ở hông, H ở nóc / đáy. O −3..279, o 0..214.
- **D4 chân.** Mảnh dày H, dài 0.35 V mỗi bên (đầu chữ thường trái 0.50 V), bracket cung tròn r 0.18 V tiếp tuyến mép nét
  (cả mép chéo). Khe chân–chân trong H n ≥ 0.25 V.
- **D5 nét ngòi nhọn.** Nét cong tự do (S s 2 ?) = offset của xương Bézier, dày t = H + (V − H)·sin²φ (φ góc tiếp tuyến
  với phương ngang); sống S / s (nét xuống) dày V suốt. Biên khớp lại bằng Bézier bậc ba (tay nắm bình phương tối thiểu,
  chia đôi tới khi lệch < 0.2 px), liền G1.
- **D6 đầu nét.** Đầu tròn Ø 1.05 V, tâm ở giữa vết cắt hạ 0.2 r: 2 ? c a. Mỏ S s: cắt dọc ở 0.12 V từ mép ngoài, treo vạch
  đứng dày 1.25 H, cao 0.9 V (s 0.8 V). e, c đuôi dưới: cắt dọc ở 0.80 W (đầu mảnh).
- **D7 chéo.** Nét lên-phải mảnh 0.45 V (chân trái A, chéo phải V, tay K), nét xuống-phải dày V; A V nhọn (hai chéo gặp
  nhau, đầu cắt bằng); chân K mọc từ mép phải tay.
- **D8 không khấc.** Vòm n u rời thân bằng nét mảnh (elip ngoài chìm 0.4 V trong thân, lòng tiếp mép thân) → nách sâu.
- **D9 thanh.** H mảnh ở 128; A mảnh ở 190; e mép dưới 112.
- **D10 a hai tầng.** Móc trên = nửa vòng có đầu tròn; bụng dưới lệch trái (hông trái 0.95 V); thân phải V + gai chân phải.
- **D11 dấu (chưa làm).** Hiện là dấu ZenDS với nét ngang H; vòng sau: dấu mảnh dần theo D5, chấm nặng tròn.
- **D12 family.** Như S12.
