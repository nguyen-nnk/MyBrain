# Magnific — Master Prompts

> Sacred Cinematic Sublime · Grandeur without glare

Ba prompt tiếng Anh dùng cho image generation, không phải prompt video. Dùng ảnh tham chiếu theo ID trong README; ưu tiên bố cục, palette và ánh sáng, không yêu cầu sao chép tác phẩm. Mỗi lần tạo chỉ chọn một cảnh. Tỷ lệ thử nghiệm 16:9; xuất theo canvas LED thực tế khi có thông số.

## 01 — The Garden of Life

**Reference mix:** C01-R01 (scale/light), C01-R02 (vegetation/framing), C01-R03 (water/texture), C01-R04 (depth/abundance).

```text
Create a monumental, original cinematic matte painting of the Garden of Eden before the Fall, a pristine world untouched by human hands. Evoke the awe of nineteenth-century Romantic sublime landscape painting and the spatial storytelling of biblical epic cinema, with refined painterly realism rather than glossy fantasy illustration. From a human eye-level viewpoint, towering ancient broadleaf trees and layered ferns frame the left and right edges and form an irregular living canopy overhead; a quiet, open central clearing recedes into a vast, fertile valley, winding river, distant waterfalls and successive atmospheric ridges. Lush biodiversity, moss-covered stone, delicate mist and restrained hints of wildflowers convey abundant life without visual clutter. Let deep forest green, moss and olive dominate; reserve soft, antique gold for delicate shafts of filtered light and distant highlights. The landscape must feel immeasurable, harmonious and sacred, not artificially luminous. Build distinct foreground, middle ground and distant layers with softened edges and atmospheric perspective. Designed specifically as a widescreen theatrical LED backdrop at night: keep the central lower-middle actor zone relatively calm, low-contrast and free of prominent objects; move denser detail toward the sides and upper frame. Preserve rich but readable shadows, gentle highlight roll-off and restrained overall luminance. No people, buildings, paths made by humans, text, logos, borders, neon greens, oversaturated flowers, blown-out sky, excessive god rays, exaggerated bloom or plastic CGI. A single coherent, immersive environment, not a collage.
```

## 02 — The Fallen World

**Reference mix:** C02-R01/R06/R07 (Egyptian scale, earthy hues, painterly blocking); C02-R02 (fractured harmony); C02-R03/R04/R05 (sea, depth and sacred drama).

```text
Create one original widescreen cinematic environment for a biblical stage production, depicting a world wounded by human sin yet still open to divine deliverance. ACTIVE SETTING: [ANCIENT EGYPT — replace with ONE setting below when needed]. Build only the selected environment; never combine unrelated biblical episodes. Use painterly epic visual development, monumental silhouettes, carefully designed masses of light and shadow, expressive geological and architectural forms, and deep atmospheric perspective. For Egypt, show a vast ancient Egyptian city in dusty late-afternoon light, modest mudbrick dwellings in shadow contrasted with immense sandstone temple pylons and monumental stone architecture in the distance; emphasize the oppressive scale of empire without turning the image into a spectacle of destruction. Use charcoal, earth brown, muted ochre, weathered sandstone and restrained blue-gray shadows; keep warm color earthy rather than fiery. Let emotional tension come from spatial imbalance, isolation and the weight of large forms, not uniform darkness. For every selected setting, keep the lower-middle actor zone quiet and readable, place stronger silhouettes and detail toward the edges and upper frame, preserve dimensional shadows, and keep highlights contained for nighttime LED playback. Convey biblical grandeur through believable scale and visual storytelling rather than neon effects, heavy HDR or excessive brightness. Environment only; no foreground characters, no gore, no text, logos, poster layout, borders, modern buildings, anachronistic props, or unrelated scenery. One coherent image, restrained cinematic color grading, no collage.
```

**Thay ACTIVE SETTING (chọn đúng một; thay cả mô tả Egypt bằng mô tả tương ứng):**

| Setting | Environment / palette |
|---|---|
| THE FALL | Formerly lush Eden, dimmed olive foliage, exposed earth, fractured light and uneasy stillness. |
| CAIN AND ABEL | Sparse early pastoral landscape, weathered rock, two modest stone offering sites if needed by the script, muted earth and cool shadows; no depicted violence. |
| ANCIENT EGYPT | Default above: monumental ancient architecture, ochre and sandstone. |
| THE RED SEA | Vast separated walls of deep teal water, restrained silver foam, an open dry passage and distant muted light; a scene of deliverance, not an illustration of sin itself. |
| THE GOLDEN CALF | Dry wilderness at the foot of rocky mountains, muted bronze, ochre and reddish earth; leave room for the physical stage prop rather than duplicating it in the backdrop. |

## 03 — The Night of Wonder

**Reference mix:** C03-R02 (primary: infinite sky), C03-R01/R05 (warmth and depth), C03-R03 (quiet settlement), C03-R04 (star symbolism only).

```text
Create an original, breathtaking cinematic matte painting of the night of the Nativity near Bethlehem in the Judean hill country, in a historically inspired late Second Temple period setting. The defining experience is sacred silence and the overwhelming immensity of the heavens: a dark, crystalline, richly layered night sky occupies approximately 75 percent of the image, with a low horizon of softly overlapping limestone hills fading into deep atmospheric blue. Thousands of subtle stars vary naturally in size, density and brightness, with a faint, diffuse river of celestial dust giving the sky seemingly infinite depth. One distinct, small warm-gold guiding star rises above the distant settlement, with a refined restrained halo, clearly legible but never oversized or blinding. Far below, a modest cluster of low stone dwellings with simple flat roofs follows the contours of the hills; only a few tiny amber oil-lamp glows suggest human warmth. The village is humble and secondary to the sky, not a monumental city. Use midnight blue, deep indigo and muted celestial blue, with delicate silver starlight and sparse sacred gold accents. Unify the image through restrained painterly biblical cinema, subtle texture, broad atmospheric forms, and luminous yet dark-adapted color. Compose for a nighttime theatrical LED wall: preserve a calm dark lower-middle zone for live performers and the physical Nativity scene; avoid high-contrast stars directly behind their faces, keep broad blacks readable, and use soft highlight roll-off. The audience should feel speechless before an immeasurable sky, not dazzled by brightness. No visible Nativity figures, foreground travelers, modern lights, church towers, minarets, domes, medieval architecture, giant starbursts, laser beams, neon nebulae, excessive bloom, text, logos, borders or collage. One continuous panoramic environment, reverent and intimate despite its cosmic scale.
```

## Production guardrails

- Chọn chế độ tạo ảnh mới với ảnh tham chiếu nếu model hỗ trợ; không dùng upscale đơn thuần để đổi bố cục. Chưa chốt model Magnific cụ thể.
- Tạo bản nền không chữ, không diễn viên, không đạo cụ trùng với sân khấu thật. Không gắn hiệu ứng chuyển động vào still prompt.
- Chưa có pixel map, độ sáng LED, vị trí diễn viên hoặc kích thước sân khấu; 16:9 và vùng diễn viên trung tâm thấp chỉ là giả định thử nghiệm.
- Review ở độ sáng diễn thực tế: đọc được silhouette, không clip vùng trắng, không bệt vùng tối, không có chi tiết nhiễu hoặc sao li ti gây nhấp nháy trên LED.
- Reference chỉ phục vụ nghiên cứu; không mặc định có quyền dùng nguyên bản trong sản phẩm hoặc công bố công khai.
