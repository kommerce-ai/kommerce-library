// Run with the built-in browser's javascript_tool, in a tab already on the images' host.
// Fill `items` with [name, imageUrl, submitUrlId, isLogo]. imageUrl may be relative (Shopify:
// '/cdn/shop/files/<file>&width=2400'). submitUrlId is the UUID inside the upload_assets submitUrl.
// Returns {name: [imageHash, "WxH"]} or {name: "ERR ..."}; save it as the board's hash map.

const PAGE_ID = '1%3A9'; // Archives page id, URL-encoded ("1:9" -> "1%3A9")
const items = [
  // ["prod-hero-bar", "https://storage.googleapis.com/.../hero.png", "submit-uuid", false],
];

const res = {};
await Promise.all(items.map(async ([name, url, id, isLogo]) => {
  try {
    const src = await fetch(url).then(r => { if (!r.ok) throw new Error('source ' + r.status); return r.blob(); });
    const bmp = await createImageBitmap(src);
    const scale = Math.min(1, 2400 / Math.max(bmp.width, bmp.height)); // stay under Figma's 10 MB limit
    const canvas = new OffscreenCanvas(Math.round(bmp.width * scale), Math.round(bmp.height * scale));
    canvas.getContext('2d').drawImage(bmp, 0, 0, canvas.width, canvas.height);
    // Always re-encode: WebP renders blank in Figma, AVIF is rejected. PNG keeps logo transparency.
    const out = await canvas.convertToBlob(isLogo ? { type: 'image/png' } : { type: 'image/jpeg', quality: 0.92 });
    const form = new FormData();
    form.append('file', out, name + (isLogo ? '.png' : '.jpg'));
    const j = await fetch(`https://mcp.figma.com/mcp/upload/${id}/submit?scaleMode=FILL&currentPageId=${PAGE_ID}`,
      { method: 'POST', body: form }).then(r => r.json());
    res[name] = j.imageHash ? [j.imageHash, bmp.width + 'x' + bmp.height] : 'ERR ' + JSON.stringify(j).slice(0, 120);
  } catch (e) {
    res[name] = 'ERR ' + e;
  }
}));
JSON.stringify(res);
