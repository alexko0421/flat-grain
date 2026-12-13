---
name: flat-grain
description: A flat, printed-looking illustration style 「平面颗粒」 with three named modes — 地图 (an illustrated city map, like the Dongshankou one), 剪纸 (cut-paper objects with handwritten labels on kraft paper, like the yum cha sheet) and 包装 (food packed in a supermarket box with stickers, like the lychee box). Flat colour shapes, risograph grain, limited palette, and short words drawn into the picture. Use whenever the user asks for 插画地图, city map, 剪纸, 牛皮纸, 图鉴, 超市包装, 「地图嗰种」, 「牛皮纸嗰种」, 「超市盒嗰种」, 「平面颗粒」, or a picture in one of these looks. For painted gouache pictures (双皮奶, 饮茶枱, 海报) use gouache-grain instead. Covers making images only, not UI.
---

# 平面颗粒 flat-grain

Three modes. Each is a sample image and the prompt that made it. A request changes only the `{slots}`.

| Mode | Sample | Looks like |
|---|---|---|
| **地图** | `references/samples/map-dongshankou.jpg` | one base colour, a street grid in its lighter tint, a few small landmarks, hand-lettered place names |
| **剪纸** | `references/samples/kraft-yumcha.jpg` | 5–7 flat cut-paper objects on kraft paper, each with a handwritten label |
| **包装** | `references/samples/pack-lychee.jpg` | one food filling a supermarket box seen from above, four stickers on it |

The user names a mode or its sample → use it. Otherwise pick the mode whose "looks like" fits the request and say in one line which you used. Never mix modes, and never mix this skill with gouache-grain in one picture.
- Why: these three are flat shapes with printed grain; gouache-grain is painted brush strokes. Alex saw them as two different families (12-12).

## Few rules, on purpose

Copy the template and fill only the `{slots}`. Add no look words ("pale", "detailed", "cute"). When a render goes wrong, redraw it; don't add a rule.
- Why: in gouache-grain every rule added to fix one render made other renders worse.

## Words in the picture

These modes need words: place names, labels, stickers. Put every word in the prompt in double quotes and end the list with "No other text."
- Keep each label to 1–4 words. Place names in English, with Chinese only where the sample has it. 地图 labels are English only, never English plus Chinese. Why: Alex had the Chinese taken off the Shayuan map (12-12).
- After the render, read every word in the picture. Any misspelling or invented word → redraw.
- Why: the 12-12 test drew every quoted word correctly, English and Chinese. Words the prompt didn't quote are where models invent gibberish.

## Templates

Prompts go in English.

### 地图

```
A flat illustrated pictorial map of {place, e.g. "Dongshankou, an old neighbourhood of Guangzhou, China"}, made like a mid-century modern city guide poster. Portrait, aspect ratio 3:4.
One {base colour, e.g. "deep green base colour (#2F6B4F)" | "cobalt blue base colour (#2D5BA8)" | "ochre base colour (#E3B55F)"} fills the whole map. The street grid is drawn in a lighter tint of the same colour: a few wide straight roads at varied angles, crossing each other, with large calm open blocks between them{, and one pale blue river — only if the place has one}.
Five small, simple, out-of-scale illustrations sit in the open blocks between the roads, each covering at most about a tenth of the map, with plenty of empty base colour around each one: {five things from this place, e.g. one building, one vehicle, one food or drink, one person doing something, one local object}. People are flat shapes with minimal faces.
Flat colour shapes, no gradients, almost no outlines, only a few thin dark details. Limited palette: {base colour}, its lighter tint, {two accents, e.g. "terracotta red, mustard yellow"}, cream, dark navy.
Fine risograph screen-print grain and speckle over the whole image.
Text, hand-lettered in cream with rounded letters: the title "{PLACE IN CAPITALS}" in bold capitals with a thin underline at the top left. Map labels are small and each is written along a road, inside the road itself, following its direction: the road line stops on both sides of the label so the words sit in a gap in the road, with a small dot just before the words. The labels: {5 or 6 real street, station or place names, each in quotes}{; a landmark's name goes on the road next to its illustration}. No other text.
The map fills the whole canvas edge to edge. No border, no frame, no mockup.
```

- Labels are real names from the place; the map's geometry is not real. If the picture will be used as a guide, say so to the user.
- Why "a tenth of the map": the first render drew the villa and the banyan tree so big they covered the streets, and it read as a poster of things, not a map.
- Never more than five illustrations, even when the user names more places: put the extra places on the map as labels only, and say which ones you left as words. Why: the Shayuan map with eight things and a dense street grid felt crowded; Alex wanted the calm of the Dongshankou map (12-12).
- Labels sit in a gap inside the road, not beside it. Why: that is what makes the Dongshankou map read as a map; Alex asked for it by name.

### 剪纸

```
A flat naive cut-paper illustration on kraft paper: a specimen sheet of {theme, e.g. "Cantonese yum cha things"}. Portrait, aspect ratio 3:4.
Background: light brown recycled kraft paper with fibres and tiny specks, filling the whole canvas.
{Five to seven} objects spread out with plenty of empty paper between them. Each is a flat silhouette as if cut from coloured paper with scissors: slightly wonky hand-cut edges, no shading, no gradients, no outlines; small inner details are separate flat cut shapes. The objects, each with its true shape: {each object with the shape that tells it apart, e.g. "three crescent-shaped shrimp dumplings, their thin translucent white skin pleated along one curved edge and showing pink shrimp inside"}.
Palette: kraft brown background, off-white, dark coffee brown, terracotta, mustard yellow, one muted sage green.
Hand-written labels in thin black pen, casual handwriting, beside each object, some of them curving: {one quoted label per object}. A big hand-written title "{TITLE}" in thin black single-line capitals at the top right. No other text.
No border, no frame, no mockup.
```

- Describe the shape of any object that could be confused with a similar one.
- Why: "shrimp dumplings" alone came out as round pleated buns, like xiaolongbao.

### 包装

```
A textured flat illustration of {food, e.g. "fresh lychees"} packed in {a clear plastic clamshell box | a clear plastic tray | a pale cardboard crate}, seen from directly above. The box fills a tall portrait frame almost edge to edge, on cream paper. Aspect ratio 9:16.
{About 20 / 6 / 3, as many as really fit} {food}, every one slightly different: {surface details, e.g. "bumpy red and pink skin painted with dry-brush texture and speckles; a few with short stems and green leaves"}; {one or two cut or peeled, showing the inside}.
The box is pale blue-grey, with short white highlight strokes along its edges and ridges.
Stickers on the box: a cream origin label at the top left reading "{ORIGIN 产地}" with a tiny drawing of {its landscape}; a round stamp at the top right reading "{当季 FRESH}"; a price tag with a barcode at the bottom right reading "{¥xx.xx}"; a round navy seal at the bottom left reading "{PREMIUM QUALITY}". No other text.
Risograph screen-print texture: grainy speckles and dry-brush flecks over the whole image; flat colour shapes with painterly texture. Limited palette: {the food's own colours}, pale blue-grey, cream, a little navy.
No border, no frame, no mockup.
```

- The origin is where the food really comes from (增城荔枝, 从化荔枝, 斗门白蕉海鲈).

## Render

If you have an image generation tool yourself (for example inside Codex), call it with the filled prompt. Otherwise:

```bash
cd <output dir> && codex exec --skip-git-repo-check -s workspace-write -c model_reasoning_effort=low - <<'EOF'
Use the image generation tool to create the image below and save it as <name>.png in the current directory.
<filled prompt>
EOF
```

Run in the background (1–2 min), variants in parallel, one directory each. End the prompt with "Draw it once; do not revise it." and take the picture only after the codex process has exited. Why: in the Xiguan test codex checked its own render, redrew it (a river became a lake) and overwrote the file; 4.5 minutes of fixes went into the wrong picture (12-12).
Every edit prompt starts "Use the image generation tool to edit the attached image" and says "do not write code". Why: without it codex once drew the roads with its own C++. Never pass the samples or anyone else's picture to `-i`: the generator copies their subject, not just the style.

## Check

Open the picture next to its mode's sample. Redraw if any of these is true:
1. A word is misspelled, or there is a word the prompt didn't quote.
2. Something is shaded with a gradient, or has a heavy outline.
3. 地图: the landmarks hide the roads, or the map has more than one base colour.
4. 剪纸: an object has the wrong shape for what its label says.
5. 包装: the box doesn't fill the frame, or the food isn't its own colour.

When it matters, draw 3 and let the user pick.

## Detail pass — after the user picks one

A picture that looks fine whole still has small faults; Alex finds them, so find them first. Never hand over a picked picture without this pass.

1. Run `python3 ~/.claude/skills/flat-grain/scripts/zoom_tiles.py <picture> <dir>` (a new `<dir>` each run: tiles are always named `tile0…` and overwrite) and open all six tiles at full size. Then zoom (`zoom_tiles.py <picture> <dir> x0,y0,x1,y1`) into every road junction, every road end and every label.
2. List every fault you see, with its place. What to look for:
   - 地图 roads: a sideways jog or step, a kink, a road that narrows or ends in a slanted cut, a short stub or a road that stops in empty space, a junction where the edges don't meet cleanly, a label gap wider on one side, a road that doesn't continue past its label.
   - Anything: stray specks or broken-off bits, a shape cut by a straight line, letters touching each other or an illustration.
3. Fix only the faults; keep the picked picture. Order: first every image-tool edit (other faults, then the roads redraw), the code rebuild of the roads last. Why: an image-tool edit regenerates every pixel, so it would undo the code's exact roads.
   - 地图 roads: first ask the image tool to redraw only the roads (give it the picked picture as `-i`, list the roads by name, say "every road is one constant width, straight, runs off the canvas or ends exactly at another road, no stubs, no jogs, each label centred in a gap of equal width"). That fixes most of it. Then rebuild the roads by code so they are exact: measure the roads and labels on the picture, write a config like `references/roads-example.json`, run `python3 scripts/redraw_roads.py in.png config.json out.png`. It erases the drawn roads, draws straight ones of one width, cuts a square gap around each label, and puts back anything standing in front of a road (`in_front`, e.g. a chimney).
     - `road_test` must catch this picture's road tint and the label letters; the example values only fit the ochre base. Measure them.
     - Run each road through the centre of its label's letters: drawn labels usually sit 4–12 px off the road's line.
     - A label gap cuts every road that crosses it, so no T-junction may sit inside one.
     - It takes anything in the road colour for a road. A river in the same tint (a blue base with a pale blue river) gets erased: mask the river out before and paste it back after, or don't pick a blue base for a place with a river.
     - `keep_boxes` are rectangles and protect only old pixels; split an illustration that touches a road into several boxes.
   - Other faults: an edit with the picked picture as `-i` that names only the fault and says "keep everything else exactly the same".
4. Zoom again into every place you fixed and compare it with its neighbours: the colour and grain of a patch must match what is around it. Repeat until nothing on the list is left.
- Why: the picked Shayuan map had jogs, a stub and a broken junction that only showed when Alex zoomed in (12-12). He wants this level kept on every picture.
- `references/samples/map-shayuan.jpg` is the result of this pass: compare its junctions with yours.
