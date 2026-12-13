# TUDO

Chữ display sans rất hẹp, dựng hình học, có đủ tiếng Việt. Đìzai Studio.

- Nguồn thiết kế: Figma `Đìzai Serif - WIP`, frame **2496:1892**
- Font: `fonts/otf/TUDO-Regular.otf`, `fonts/ttf/TUDO-Regular.ttf`, `fonts/woff2/TUDO-Regular.woff2`
- Bản: v0.100 Regular. Có A–Z, a–z, 0–9, 134 nguyên âm có dấu, Đ đ và `. , : -`
- Rule book và QA: [`docs/01-rule-book.md`](docs/01-rule-book.md)
- Specimen: `proof/specimen.png`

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
