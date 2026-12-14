# ZenDS Display · ZenDS (trước là TUDO, ZenDS Sans)

Chữ display sans rất hẹp, dựng hình học, có đủ tiếng Việt. Đìzai Studio. Hai family dùng chung chữ, khác bộ dấu:
**ZenDS Display** (dấu mảnh, khung 2516:10349) và **ZenDS** (trước là ZenDS Sans) (dấu nét dày, khung 2541:14824).

- Nguồn thiết kế: Figma `Đìzai Serif - WIP`, frame dựng **2516:10349** (Bold 700)
- Font: `fonts/variable/ZenDSDisplay[wght]` / `ZenDS[wght]` (.ttf / .woff2, wght 400–700); static Regular, Medium,
  SemiBold, Bold trong `fonts/ttf`, `fonts/otf`, `fonts/woff2`
- Bản: v0.300. Latin mở rộng, tiếng Việt, số, dấu câu, ký hiệu; locl Romania
- Build: `python3 tools/build_r21.py display && python3 tools/build_r21.py sans`
- QA: `ZEN=ZenDS python3 tools/qa.py Bold`, `ZEN=ZenDS python3 tools/qa_weight.py` (mặc định ZenDSDisplay)
- Proof chung hai family: `python3 tools/review.py` → `proof/review.html`
- Rule book: [`docs/01-rule-book.md`](docs/01-rule-book.md)

## Quy trình cập nhật từ Figma

1. Chạy `tools/figma_export.js` bằng Figma MCP `use_figma` (chỉ đọc), rồi lưu chuỗi JSON trả về vào
   `source/figma_2496-1892.json`.
2. Build font:

```bash
pip install fonttools skia-pathops brotli
```

```bash
python3 tools/build.py
```

3. Chạy QA (phải ra 0 lỗi):

```bash
python3 tools/qa.py
```

4. Xuất specimen (cần Chromium + Playwright):

```bash
python3 tools/specimen.py 2
```

Build nhận chữ hàng 1 theo vị trí (26 hoa, 10 số, 26 thường), không theo ID layer.
Mẫu dấu lấy từ hàng chữ A có dấu (xem R9 trong rule book).
