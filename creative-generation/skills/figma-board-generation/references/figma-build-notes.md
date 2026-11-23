# Figma build notes

Things that broke on real builds and how to avoid them. Read before writing `use_figma` code.

## How calls behave

- A `use_figma` call is all-or-nothing: if it throws, nothing from it was saved. Fix and rerun the
  whole call; don't patch half a page.
- Switch page with `await figma.setCurrentPageAsync(page)`, once per call. Build different pages in
  parallel calls.
- Data can't be passed in by placeholder: inline the JSON (hash maps, rows) in the code string.
  Keep each call under ~50 KB.
- Return every created node id; later calls need them as string literals.

## Layout

- `figma.createAutoLayout()` frames come with a white fill: set `fills = []` on inner rows.
- `resize()` sets the auto-layout axis to FIXED. After resizing a vertical frame's width, set
  `primaryAxisSizingMode = 'AUTO'` again or it collapses to the resized height.
- Set `layoutSizingHorizontal = 'FILL'` only after `appendChild` into an auto-layout parent.
- Wrapping text: `textAutoResize = 'HEIGHT'` and a fixed width via `resize()`.
- Ad templates: put image, scrim, logo and eyebrow on `layoutPositioning = 'ABSOLUTE'`, anchor the
  Copy block with `primaryAxisAlignItems = 'MAX'` (bottom) or `'MIN'` (top). Long headlines then grow
  inward instead of pushing the button off the ad.

## Components and variants

- After `combineAsVariants`, text property keys change (`Label#2:0` becomes `Label#21:1`). Read them
  from `set.componentPropertyDefinitions` before `setProperties`.
- A variant can render black after combining even with a correct variable binding. Rebind the paint
  with the variable's resolved colour as the base:
  `setBoundVariableForPaint({type:'SOLID', color: resolvedRGB}, 'color', variable)`.
- Instances of a component on another page work: `getNodeByIdAsync(componentId).createInstance()`.

## Text

- Load every font style you'll use before creating text (`loadFontAsync`).
- Check style names with `listAvailableFontsAsync()`; "SemiBold" vs "Semi Bold" differs by family.

## Checking

- One screenshot per page after building it (`get_screenshot` on the page id at ~1600 px), one more
  after a fix. Look for clipped text, black variants and blank image fills.
