# Image pipeline

Claude's cloud workspace cannot reach image hosts (Kommerce storage, Meta's image servers, Shopify)
or Figma's upload endpoint. The user's desktop browser can. Every image goes through it.

## Steps

1. **Get upload slots.** `upload_assets` with `count` (max 60) and `currentPageId` = the Archives
   page. It returns single-use `submitUrl`s that expire in 10 minutes, so ask for them right before
   each batch.
2. **Open a tab on the image's host.** `fetch()` only works same-origin, so navigate the built-in
   browser tab (`preview_start` / `navigate`) to one image of each host before uploading that host's
   images. On a Shopify store, navigate to the homepage and use relative paths
   (`/cdn/shop/files/<file>&width=2400`).
3. **Upload.** Run [../scripts/upload-images.js](../scripts/upload-images.js) with `javascript_tool`,
   one call per host, `items` filled in as `[name, url, submitUrlId, isLogo]`. It re-encodes and
   posts everything in parallel and returns `{name: [imageHash, "WxH"]}`.
4. **Save the hash map** to a file in the workspace. Every later `use_figma` call places images with
   `fills = [{type: 'IMAGE', imageHash, scaleMode: 'FILL' | 'FIT'}]`.
5. **Contact sheet.** Arrange the staged nodes in a grid on Archives and take one screenshot, so you
   know what each image shows before placing it.
6. **Clean up.** When every page is built, delete everything on Archives.

## What to upload

| Source | Where the URL comes from | Host |
|---|---|---|
| Product heroes | `brand_get` products → `hero_url` | storage.googleapis.com |
| Logo | `brand_get` guide → `logo_url`; the website header if that copy is tiny | firebasestorage.googleapis.com / brand site |
| Approved uploads and generations | `creative_list` → `image_url` (review approved or ready) | storage.googleapis.com |
| Meta statics | `meta_get` ad level, lifetime, include creative → `media_url` | scontent-*.fbcdn.net |
| Website photography | `javascript_tool` on the homepage: hero and product `img` srcs | brand site |
| Kommerce templates | `template_list` owned_only → `url` | storage.googleapis.com |
| First-test backplates | `creative_get` → `image_url` after generation | storage.googleapis.com |

## Rules the script already handles

- **Always re-encode** to JPEG (PNG for logos). WebP uploads return a hash but render blank in Figma;
  AVIF is rejected.
- **Cap the long side at 2400 px.** Figma rejects files over 10 MB; several Kommerce heroes are larger.
- **Keep the real filename** in the form field so the staged layer is readable.

## Known limits

- Meta returns some statics only as 64 px thumbnails (their URL contains `p64x64`). Place them with
  `scaleMode: 'FIT'` and mark them "64 px thumbnail only".
- Kommerce and website logos can be tiny (YES Cacao's is 109×50). Use it, and list it in the final
  report as needing a vector file from the brand.
- If the built-in browser tools can't reach the desktop app, stop at this step and tell the user to
  open the Claude desktop app; don't build pages with empty image slots.
