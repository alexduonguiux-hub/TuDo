// Chạy bằng Figma MCP `use_figma` (file gGrYT5oldAplC9IedaAj7b, chỉ đọc) → lưu kết quả vào source/figma_2496-1892.json
// Xuất fillGeometry của mọi hình đang hiện trong frame 2496:1892, toạ độ tương đối với góc frame.
const f = await figma.getNodeByIdAsync('2496:1892');
if (!f || f.type !== 'FRAME') return {err:'no frame'};
const fx = f.absoluteTransform[0][2], fy = f.absoluteTransform[1][2];
const out = [];
const r = v => Math.round(v*1000)/1000;
function walk(n, top) {
  if (n.visible === false) return;
  const hasGeo = 'fillGeometry' in n && n.type !== 'FRAME' && n.type !== 'GROUP';
  if (hasGeo) {
    const fills = Array.isArray(n.fills) ? n.fills.filter(p => p.visible !== false) : [];
    if (fills.length) {
      const t = n.absoluteTransform;
      out.push({top, id: n.id, t: [r(t[0][0]), r(t[0][1]), r(t[0][2]-fx), r(t[1][0]), r(t[1][1]), r(t[1][2]-fy)], g: n.fillGeometry.map(g => [g.windingRule, g.data])});
    }
    return;
  }
  if ('children' in n) for (const c of n.children) walk(c, top);
}
for (const c of f.children) walk(c, c.id);
return JSON.stringify(out);
