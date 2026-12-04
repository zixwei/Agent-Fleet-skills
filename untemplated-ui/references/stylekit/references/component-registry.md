<!--
Source   : StyleKit - https://www.stylekit.top/llms-full.txt
License  : MIT, Copyright (c) 2026 AnxForever. See NOTICE.md.
Retrieved: 2026-09-21
Note     : body below is verbatim section 4 extract from /llms-full.txt; this header is the only addition.
-->

## 4. Component Recipes Registry

Component recipes provide parameterized templates for generating consistent components.


### Button (`button`)

**Description**: Bold button with hard-edge shadow and hover displacement

**Parameters**:
- `size` (select): Size
- `fullWidth` (boolean): Full Width

**Variants**: primary, secondary, accent, outline

**Slots**: `icon`, `label`


### Card (`card`)

**Description**: Container with black border and hard-edge shadow

**Parameters**:
- `padding` (select): Padding
- `interactive` (boolean): Interactive

**Variants**: default, accent, flat

**Slots**: `title`, `children`


### Input (`input`)

**Description**: Form input with sharp borders and focus shadow

**Parameters**:
- `size` (select): Size

**Variants**: default, filled

**Slots**: `placeholder`


### Heading (`heading`)

**Description**: Bold heading with sharp typography

**Parameters**:
- `level` (select): Level

**Variants**: default, inverted, accent

**Slots**: `text`


### Badge (`badge`)

**Description**: Small label with brutal styling

**Parameters**:
- `size` (select): Size

**Variants**: default, accent, outline

**Slots**: `label`


### Navigation (`nav`)

**Description**: Top navigation bar with black bottom border

**Parameters**:
- `sticky` (boolean): Sticky

**Variants**: default, inverted

**Slots**: `logo`, `children`


### Modal (`modal`)

**Description**: Liquid glass modal with inner glow border and depth shadow

**Parameters**:
- `size` (select): Size

**Variants**: default

**Slots**: `title`, `children`


### Pill Badge (`pill`)

**Description**: Capsule-shaped liquid glass badge with inner shadow highlight

**Parameters**:
- `size` (select): Size

**Variants**: default, success, warning, error

**Slots**: `icon`, `label`


### Toggle Switch (`toggle`)

**Description**: iOS-style liquid glass toggle switch with glow effect

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default

**Slots**: `children`


### Slider (`slider`)

**Description**: Liquid glass slider with glowing thumb and translucent track

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, accent

**Slots**: `children`


### Control Grid (`controlGrid`)

**Description**: iOS Control Center style grid of liquid glass controls

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default

**Slots**: `children`


### Control Tile (`controlTile`)

**Description**: Single control tile for Control Center style grids

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, active

**Slots**: `icon`, `label`


### Chrome Button (`chromeButton`)

**Description**: Button with metallic chrome gradient and Y2K futuristic sheen

**Parameters**:
- `size` (select): Size

**Variants**: silver, holographic, pink

**Slots**: `label`


### Bubble Frame (`bubbleFrame`)

**Description**: Frame with bubble/inflatable aesthetic and Y2K translucent feel

**Parameters**:
- `padding` (select): Padding

**Variants**: default, pink, blue

**Slots**: `children`


### Holographic Badge (`holographicBadge`)

**Description**: Badge with holographic/iridescent effect and Y2K shimmer

**Parameters**:
- `size` (select): Size

**Variants**: rainbow, silver, pink

**Slots**: `label`


### Squiggle Divider (`squiggleDivider`)

**Description**: Divider with Memphis-style squiggly line pattern

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, colorful, bold

**Slots**: `children`


### Shape Card (`shapeCard`)

**Description**: Card decorated with random Memphis geometric shapes

**Parameters**:
- `padding` (select): Padding

**Variants**: default, pastel, bold

**Slots**: `title`, `children`


### Pattern Badge (`patternBadge`)

**Description**: Badge with Memphis pattern background

**Parameters**:
- `size` (select): Size

**Variants**: dots, stripes, zigzag

**Slots**: `label`


### Ornate Frame (`ornateFrame`)

**Description**: Frame with Art Deco geometric border pattern and gold accents

**Parameters**:
- `padding` (select): Padding

**Variants**: gold, silver, dark

**Slots**: `children`


### Deco Separator (`decoSeparator`)

**Description**: Decorative separator with Art Deco fan/sunburst motif

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, wide, narrow

**Slots**: `children`


### Gold Accent Badge (`goldAccentBadge`)

**Description**: Badge with gold accent and geometric Art Deco shape

**Parameters**:
- `size` (select): Size

**Variants**: gold, silver, bronze

**Slots**: `label`


### Geometric Decorator (`geometricDecorator`)

**Description**: Decorative element with primary color geometric shapes following Bauhaus principles

**Parameters**:
- `visible` (boolean): Visible

**Variants**: circle, triangle, square

**Slots**: `children`


### Grid Module (`gridModule`)

**Description**: Grid-based content module following Bauhaus grid principles

**Parameters**:
- `padding` (select): Padding

**Variants**: default, compact, wide

**Slots**: `title`, `children`


### Function Badge (`functionBadge`)

**Description**: Minimal badge following Bauhaus 'form follows function' principle

**Parameters**:
- `size` (select): Size

**Variants**: red, blue, yellow, black

**Slots**: `label`


### Forest Panel (`forestPanel`)

**Description**: Panel with Ghibli forest/nature aesthetic and warm earthy tones

**Parameters**:
- `padding` (select): Padding

**Variants**: default, enchanted, autumn

**Slots**: `title`, `children`


### Soot Sprite Badge (`sootSpriteBadge`)

**Description**: Cute round badge inspired by Ghibli soot sprites

**Parameters**:
- `size` (select): Size

**Variants**: dark, dusty, sparkle

**Slots**: `icon`


### Wind Alert (`windAlert`)

**Description**: Alert with gentle wind/breeze aesthetic inspired by Ghibli

**Parameters**:
- `visible` (boolean): Visible

**Variants**: info, gentle, storm

**Slots**: `title`, `message`


### Speech Bubble (`speechBubble`)

**Description**: Comic speech bubble container with thick borders and tail

**Parameters**:
- `visible` (boolean): Visible

**Variants**: speech, thought, shout

**Slots**: `children`


### Action Panel (`actionPanel`)

**Description**: Panel with comic action lines background effect

**Parameters**:
- `padding` (select): Padding

**Variants**: default, intense, subtle

**Slots**: `children`


### Halftone Overlay (`halftoneOverlay`)

**Description**: Container with halftone dot pattern overlay effect

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, dense, sparse

**Slots**: `children`


### Melting Frame (`meltingFrame`)

**Description**: Frame with melting/dripping edge effect and surreal depth

**Parameters**:
- `padding` (select): Padding

**Variants**: default, warm, cool

**Slots**: `children`


### Dream Panel (`dreamPanel`)

**Description**: Panel with dreamy, ethereal background and surreal styling

**Parameters**:
- `padding` (select): Padding

**Variants**: default, twilight, dawn

**Slots**: `title`, `children`


### Eye Badge (`eyeBadge`)

**Description**: Badge with surrealist eye motif and dreamlike styling

**Parameters**:
- `size` (select): Size

**Variants**: open, closed, dreaming

**Slots**: `icon`


### Woodblock Panel (`woodblockPanel`)

**Description**: Panel with woodblock print aesthetic and strong border outlines

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, indigo

**Slots**: `children`


### Hanko Seal (`hankoSeal`)

**Description**: Traditional Japanese hanko (name seal) style badge

**Parameters**:
- `size` (select): Size

**Variants**: default

**Slots**: `character`


### Wave Divider (`waveDivider`)

**Description**: Decorative divider inspired by ukiyo-e wave patterns

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default

**Slots**: `children`


### Ink Progress (`inkProgress`)

**Description**: Progress bar with brush stroke ink effect

**Parameters**:
- `value` (select): Value

**Variants**: indigo, vermilion

**Slots**: `children`


### Seasonal Tab (`seasonalTab`)

**Description**: Tab component with seasonal color themes

**Parameters**:
- `visible` (boolean): Visible

**Variants**: spring, summer, autumn, winter

**Slots**: `label`


### Brush Heading (`brushHeading`)

**Description**: Heading with brush stroke underline decoration

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default

**Slots**: `text`


### Layered Mountain (`layeredMountain`)

**Description**: Decorative background element with layered mountain silhouettes

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default

**Slots**: `children`


### Stone Panel (`stonePanel`)

**Description**: Medieval stone-textured panel with carved edge effect

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, dark

**Slots**: `children`


### Shield Badge (`shieldBadge`)

**Description**: Heraldic shield-shaped badge for status or labels

**Parameters**:
- `visible` (boolean): Visible

**Variants**: purple, blood, gold

**Slots**: `label`


### Wax Seal (`waxSeal`)

**Description**: Circular wax seal decoration with embossed effect

**Parameters**:
- `size` (select): Size

**Variants**: default

**Slots**: `icon`


### Tracery Divider (`traceryDivider`)

**Description**: Gothic tracery-inspired decorative divider

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default

**Slots**: `children`


### Illuminated Initial (`illuminatedInitial`)

**Description**: Medieval illuminated manuscript style decorative initial letter

**Parameters**:
- `visible` (boolean): Visible

**Variants**: gold, blood

**Slots**: `letter`


### Parchment Card (`parchmentCard`)

**Description**: Card styled to look like aged parchment with burnt edges

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, aged

**Slots**: `children`


### Neon Glow Panel (`neonGlowPanel`)

**Description**: Dark panel with animated neon border glow effect

**Parameters**:
- `glowIntensity` (select): Glow Intensity

**Variants**: magenta, cyan, purple

**Slots**: `children`


### Chrome Text (`chromeText`)

**Description**: Metallic chrome gradient text with reflective shine effect

**Parameters**:
- `size` (select): Size

**Variants**: default

**Slots**: `text`


### Sunset Progress (`sunsetProgress`)

**Description**: Progress bar with sunset gradient colors and neon glow

**Parameters**:
- `value` (select): Value

**Variants**: default

**Slots**: `children`


### Neon Toggle (`neonToggle`)

**Description**: Toggle switch with neon glow effect when active

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default

**Slots**: `children`


### VHS Badge (`vhsBadge`)

**Description**: Retro VHS-style badge with tracking lines effect

**Parameters**:
- `visible` (boolean): Visible

**Variants**: rec, play, pause

**Slots**: `label`


### Grid Divider (`gridDivider`)

**Description**: Horizontal divider with perspective grid pattern

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default

**Slots**: `children`


### Leather Panel (`leatherPanel`)

**Description**: Panel styled to look like aged leather binding

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, green

**Slots**: `children`


### Wax Seal Badge (`waxSealBadge`)

**Description**: Circular badge styled as a wax seal

**Parameters**:
- `size` (select): Size

**Variants**: default

**Slots**: `icon`


### Book Spine Tab (`bookSpineTab`)

**Description**: Tab styled like a book spine label

**Parameters**:
- `visible` (boolean): Visible

**Variants**: brown, green, burgundy

**Slots**: `label`


### Fleuron Divider (`fleuronDivider`)

**Description**: Decorative divider with fleuron (typographic ornament)

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default

**Slots**: `children`


### Reading Progress (`readingProgress`)

**Description**: Progress bar styled like a page marker bookmark

**Parameters**:
- `value` (select): Value

**Variants**: default

**Slots**: `children`


### Manuscript Card (`manuscriptCard`)

**Description**: Card with lined paper effect like a manuscript page

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default

**Slots**: `children`


### Candle Glow (`candleGlow`)

**Description**: Decorative candle with animated glow effect

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default

**Slots**: `children`


### Garden Panel (`gardenPanel`)

**Description**: Linen-textured panel with vine border decoration for garden content

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, floral, honey

**Slots**: `children`


### Botanical Badge (`botanicalBadge`)

**Description**: Circular badge with pressed flower aesthetic for labels and tags

**Parameters**:
- `size` (select): Size

**Variants**: leaf, flower, berry

**Slots**: `icon`


### Seed Packet Tag (`seedPacketTag`)

**Description**: Rectangular tag styled like vintage seed packet labels

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, rose, herb

**Slots**: `icon`, `label`


### Mason Jar Progress (`masonJarProgress`)

**Description**: Progress bar styled like a mason jar filling up with preserves

**Parameters**:
- `value` (select): Value

**Variants**: honey, jam, herb

**Slots**: `children`


### Cross Stitch Divider (`crossStitchDivider`)

**Description**: Decorative divider with cross-stitch embroidery pattern

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default

**Slots**: `children`


### Leaf Card (`leafCard`)

**Description**: Card with botanical leaf corner decorations

**Parameters**:
- `padding` (select): Padding

**Variants**: default, autumn

**Slots**: `title`, `children`


### Journal Ornament (`journalOrnament`)

**Description**: Decorative ornament for journal entries with botanical flourishes

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default

**Slots**: `children`


### Garden Tab (`gardenTab`)

**Description**: Tab component with botanical illustration styling

**Parameters**:
- `visible` (boolean): Visible

**Variants**: garden, kitchen, craft

**Slots**: `icon`, `label`


### Wildflower Alert (`wildflowerAlert`)

**Description**: Alert boxes with wildflower-themed decorations

**Parameters**:
- `visible` (boolean): Visible

**Variants**: info, warning, error, success

**Slots**: `icon`, `title`, `message`


### Harvest Table (`harvestTable`)

**Description**: Table styled like a seed catalog or planting schedule

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default

**Slots**: `children`


### Overprint Badge (`overprintBadge`)

**Description**: Badge with overprint/misregistration effect and riso color palette

**Parameters**:
- `size` (select): Size

**Variants**: pink, blue, orange

**Slots**: `label`


### Misprint Card (`missprintCard`)

**Description**: Card with slight misprint offset aesthetic and riso texture

**Parameters**:
- `padding` (select): Padding

**Variants**: default, heavy, subtle

**Slots**: `title`, `children`


### Noise Overlay (`noiseOverlay`)

**Description**: Container with riso noise/grain texture overlay

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, dense, sparse

**Slots**: `children`


### Hazard Stripe (`hazardStripe`)

**Description**: Yellow/black diagonal warning stripe decoration for panels

**Parameters**:
- `position` (select): Position

**Variants**: default

**Slots**: `children`


### Military Panel (`militaryPanel`)

**Description**: HUD-style panel with angular corners and optional hazard stripes

**Parameters**:
- `hasHazardStripe` (boolean): Hazard Stripe

**Variants**: default, warning, danger, info

**Slots**: `title`, `children`


### Status Bar (`statusBar`)

**Description**: HP/Shield/Energy bar with segmented design and percentage display

**Parameters**:
- `value` (select): Value

**Variants**: hp, shield, energy

**Slots**: `label`


### Toggle Switch (`toggleSwitch`)

**Description**: Chunky military-style toggle switch with power icon

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default

**Slots**: `children`


### Rank Badge (`rankBadge`)

**Description**: Military rank insignia badge with chevron design

**Parameters**:
- `visible` (boolean): Visible

**Variants**: solid, outline, glow

**Slots**: `icon`, `label`


### Diagnostics Row (`diagnosticsRow`)

**Description**: Table row with status indicator dot for system diagnostics

**Parameters**:
- `visible` (boolean): Visible

**Variants**: online, offline, standby

**Slots**: `system`, `value`


### Checkbox Array (`checkboxArray`)

**Description**: Military style checkbox group for subsystem toggles

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default

**Slots**: `children`


### Lace Panel (`lacePanel`)

**Description**: Decorative panel with lace-like border pattern and corner rose ornaments

**Parameters**:
- `padding` (select): Padding

**Variants**: default, rose

**Slots**: `children`


### Ribbon Badge (`ribbonBadge`)

**Description**: Elegant ribbon-shaped badge with Victorian styling

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, rose, silver

**Slots**: `label`


### Rosette Badge (`rosetteBadge`)

**Description**: Circular rosette badge with scalloped edges

**Parameters**:
- `size` (select): Size

**Variants**: default

**Slots**: `label`


### Rosary Progress (`rosaryProgress`)

**Description**: Progress indicator styled as a string of rosary beads

**Parameters**:
- `steps` (select): Steps

**Variants**: default

**Slots**: `children`


### Lace Divider (`laceDivider`)

**Description**: Decorative horizontal divider with lace pattern

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, rose

**Slots**: `children`


### Ornate Dropdown (`ornateDropdown`)

**Description**: Victorian-styled dropdown menu with decorative borders

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default

**Slots**: `trigger`, `content`


### Lantern Badge (`lanternBadge`)

**Description**: Badge styled like a Chinese lantern with neon glow

**Parameters**:
- `size` (select): Size

**Variants**: red, gold, jade

**Slots**: `label`


### Dragon Scroll (`dragonScroll`)

**Description**: Scroll-shaped panel with dragon motif border and neon accents

**Parameters**:
- `padding` (select): Padding

**Variants**: default, imperial, jade

**Slots**: `title`, `children`


### Seal Stamp (`sealStamp`)

**Description**: Square seal/stamp badge in Chinese chop style with neon glow

**Parameters**:
- `size` (select): Size

**Variants**: red, gold, jade

**Slots**: `character`


### Pagoda Panel (`pagodaPanel`)

**Description**: Panel with pagoda-inspired tiered header and neon accents

**Parameters**:
- `padding` (select): Padding

**Variants**: default, imperial, night

**Slots**: `title`, `children`


### Cloud Motif (`cloudMotif`)

**Description**: Decorative divider with traditional Chinese cloud pattern styling

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, golden, jade

**Slots**: `children`


### Warped Banner (`warpedBanner`)

**Description**: Full-width banner with skewed transform and fluorescent gradient background

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, purple, pink

**Slots**: `title`, `subtitle`


### Scanline Overlay (`scanlineOverlay`)

**Description**: Decorative overlay panel with CSS scanline effect for retro CRT feel

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, dense, subtle

**Slots**: `children`


### Glitch Badge (`glitchBadge`)

**Description**: Small inline badge with offset shadow and monospace text

**Parameters**:
- `size` (select): Size

**Variants**: green, purple, pink, yellow

**Slots**: `label`


### Acid Progress (`acidProgress`)

**Description**: Progress bar with fluorescent fill and hard edges

**Parameters**:
- `value` (select): Value

**Variants**: green, purple, pink

**Slots**: `children`


### Distortion Divider (`distortionDivider`)

**Description**: Horizontal divider with zigzag distortion pattern

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, thick, dotted

**Slots**: `children`


### Sticky Note (`stickyNote`)

**Description**: Sticky note card with slight rotation and shadow

**Parameters**:
- `rotation` (select): Rotation

**Variants**: yellow, pink, blue, green

**Slots**: `children`


### Doodle Border (`doodleBorder`)

**Description**: Container with hand-drawn wavy border effect

**Parameters**:
- `padding` (select): Padding

**Variants**: default, thick, dotted

**Slots**: `children`


### Pencil Divider (`pencilDivider`)

**Description**: Horizontal divider with pencil-drawn line aesthetic

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, wavy, dashed

**Slots**: `children`


### Sketch Badge (`sketchBadge`)

**Description**: Badge with hand-drawn circle border

**Parameters**:
- `size` (select): Size

**Variants**: red, blue, green, orange

**Slots**: `label`


### Notebook List (`notebookList`)

**Description**: List container styled like notebook paper with lines

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, grid, dotted

**Slots**: `children`


### Wet Wash Panel (`wetWashPanel`)

**Description**: Panel with wet watercolor wash background and organic edges

**Parameters**:
- `padding` (select): Padding

**Variants**: default, warm, cool

**Slots**: `title`, `children`


### Splatter Badge (`splatterBadge`)

**Description**: Badge with paint splatter shape and watercolor coloring

**Parameters**:
- `size` (select): Size

**Variants**: rose, sky, sage

**Slots**: `label`


### Bleed Divider (`bleedDivider`)

**Description**: Divider with watercolor bleed/spread effect

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, warm, cool

**Slots**: `children`


### Canvas Panel (`canvasPanel`)

**Description**: Panel with canvas/linen texture background

**Parameters**:
- `padding` (select): Padding

**Variants**: default, warm, cool

**Slots**: `title`, `children`


### Brushstroke Badge (`brushstrokeBadge`)

**Description**: Badge with brushstroke-shaped background

**Parameters**:
- `size` (select): Size

**Variants**: warm, cool, earth

**Slots**: `label`


### Palette Nav (`paletteNav`)

**Description**: Navigation styled like a painter's palette

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, warm, cool

**Slots**: `children`


### Gallery Frame (`galleryFrame`)

**Description**: Ornate gallery-style frame for content

**Parameters**:
- `padding` (select): Padding

**Variants**: gold, dark, minimal

**Slots**: `children`, `caption`


### Impasto Alert (`impastoAlert`)

**Description**: Alert with thick impasto texture border

**Parameters**:
- `visible` (boolean): Visible

**Variants**: info, warning, success

**Slots**: `title`, `message`


### Torn Paper Card (`tornPaperCard`)

**Description**: Card with torn/ripped paper edge effect

**Parameters**:
- `padding` (select): Padding

**Variants**: default, vintage, colorful

**Slots**: `children`


### Layered Stack (`layeredStack`)

**Description**: Stacked layers with slight offset for depth

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, scattered, neat

**Slots**: `children`


### Cutout Badge (`cutoutBadge`)

**Description**: Badge styled like a magazine cutout

**Parameters**:
- `size` (select): Size

**Variants**: red, blue, yellow, mixed

**Slots**: `label`


### Masking Tape Divider (`maskingTapeDivider`)

**Description**: Divider styled like masking/washi tape

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, colorful, vintage

**Slots**: `children`


### Scrapbook Frame (`scrapbookFrame`)

**Description**: Photo frame with scrapbook decoration

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, polaroid, vintage

**Slots**: `children`, `caption`


### Corrupted Image (`corruptedImage`)

**Description**: Image frame with RGB shift and corruption effect classes

**Parameters**:
- `padding` (select): Padding

**Variants**: default, heavy, subtle

**Slots**: `children`


### Static Noise (`staticNoise`)

**Description**: Panel with static noise texture overlay

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, dense, sparse

**Slots**: `children`


### Glitch Text (`glitchText`)

**Description**: Text container with glitch animation classes and RGB channel split

**Parameters**:
- `visible` (boolean): Visible

**Variants**: cyan, magenta, yellow

**Slots**: `text`


### Broken Grid (`brokenGrid`)

**Description**: Container with intentionally misaligned grid aesthetic

**Parameters**:
- `padding` (select): Padding

**Variants**: default, shifted, fragmented

**Slots**: `children`


### Signal Meter (`signalMeter`)

**Description**: Signal strength meter with segmented bars

**Parameters**:
- `level` (select): Level

**Variants**: default, weak, strong

**Slots**: `children`


### Dialogue Box (`dialogueBox`)

**Description**: VN-style dialogue box with semi-transparent background

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, narrator, thought

**Slots**: `speaker`, `message`


### Choice Panel (`choicePanel`)

**Description**: Choice selection panel with hover highlight

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, highlighted, locked

**Slots**: `children`


### Character Slot (`characterSlot`)

**Description**: Character portrait frame/slot

**Parameters**:
- `position` (select): Position

**Variants**: default, active, faded

**Slots**: `children`


### Save Slot Card (`saveSlotCard`)

**Description**: Save/load slot card with timestamp area

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, empty, current

**Slots**: `title`, `timestamp`, `preview`


### Scene Fade (`sceneFade`)

**Description**: Scene transition overlay panel

**Parameters**:
- `visible` (boolean): Visible

**Variants**: fadeBlack, fadeWhite, dissolve

**Slots**: `children`


### Sakura Badge (`sakuraBadge`)

**Description**: Circular badge with soft pink gradient and petal-like border

**Parameters**:
- `size` (select): Size

**Variants**: pink, lavender, gold

**Slots**: `icon`


### Sparkle Panel (`sparklePanel`)

**Description**: Panel with sparkle/glitter border decoration

**Parameters**:
- `padding` (select): Padding

**Variants**: default, romantic, dreamy

**Slots**: `title`, `children`


### Ribbon Banner (`ribbonBanner`)

**Description**: Decorative ribbon-shaped banner

**Parameters**:
- `visible` (boolean): Visible

**Variants**: pink, lavender, gold

**Slots**: `label`


### Heart Progress (`heartProgress`)

**Description**: Progress bar with heart-shaped fill aesthetic

**Parameters**:
- `value` (select): Value

**Variants**: love, friendship, magic

**Slots**: `children`


### Flow Frame (`flowFrame`)

**Description**: Decorative frame with flowing floral border

**Parameters**:
- `padding` (select): Padding

**Variants**: default, sakura, rose

**Slots**: `children`


### HUD Status Bar (`hudStatusBar`)

**Description**: Horizontal status bar with segmented indicators and neon glow

**Parameters**:
- `segments` (select): Segments

**Variants**: default, alert, success

**Slots**: `label`, `value`


### Hologram Panel (`hologramPanel`)

**Description**: Translucent panel with holographic shimmer border effect

**Parameters**:
- `padding` (select): Padding

**Variants**: default, cyan, pink

**Slots**: `title`, `children`


### Cockpit Nav (`cockpitNav`)

**Description**: Navigation bar styled like mecha cockpit controls

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, compact

**Slots**: `children`


### Data Stream (`dataStream`)

**Description**: Vertical data stream display with monospace scrolling text feel

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, cyan, pink

**Slots**: `children`


### Mission Briefing (`missionBriefing`)

**Description**: Alert/notification panel with military briefing aesthetic

**Parameters**:
- `visible` (boolean): Visible

**Variants**: info, warning, critical

**Slots**: `title`, `message`


### Sprite Frame (`spriteFrame`)

**Description**: Card with pixel-art border, stepped corners, no border-radius

**Parameters**:
- `padding` (select): Padding

**Variants**: default, golden, dark

**Slots**: `children`


### Pixel Badge (`pixelBadge`)

**Description**: Small pixel-art badge/tag with hard borders

**Parameters**:
- `size` (select): Size

**Variants**: blue, red, yellow, green

**Slots**: `label`


### HP Bar (`hpBar`)

**Description**: HP/health bar with stepped pixel segments

**Parameters**:
- `value` (select): Value

**Variants**: hp, mp, exp

**Slots**: `children`


### Menu Panel (`menuPanel`)

**Description**: RPG menu panel with pixel-art frame

**Parameters**:
- `padding` (select): Padding

**Variants**: default, dark, golden

**Slots**: `title`, `children`


### Katana Slash (`katanaSlash`)

**Description**: Decorative divider with diagonal slash line and neon glow, evoking a katana cut

**Parameters**:
- `visible` (boolean): Visible

**Variants**: red, purple, blue

**Slots**: `children`


### Kamon Badge (`kamonBadge`)

**Description**: Circular badge styled like a Japanese family crest with neon outline

**Parameters**:
- `size` (select): Size

**Variants**: fire, water, wind

**Slots**: `icon`


### Dojo Panel (`dojoPanel`)

**Description**: Panel with traditional dojo aesthetic and neon accents

**Parameters**:
- `padding` (select): Padding

**Variants**: default, combat, meditation

**Slots**: `title`, `children`


### Bushido Alert (`bushidoAlert`)

**Description**: Alert box with samurai honor code aesthetic and neon accents

**Parameters**:
- `visible` (boolean): Visible

**Variants**: honor, warning, defeat

**Slots**: `title`, `message`


### Blade Progress (`bladeProgress`)

**Description**: Progress bar styled like a katana blade being drawn from its sheath

**Parameters**:
- `value` (select): Value

**Variants**: steel, flame, lightning

**Slots**: `children`


### Rune Glyph (`runeGlyph`)

**Description**: Circular glyph badge with golden border and mystical feel

**Parameters**:
- `size` (select): Size

**Variants**: gold, silver, indigo

**Slots**: `icon`


### Summoning Panel (`summoningPanel`)

**Description**: Panel with concentric circle border decoration

**Parameters**:
- `padding` (select): Padding

**Variants**: default, golden, ethereal

**Slots**: `title`, `children`


### Spellbook Tab (`spellbookTab`)

**Description**: Tab button with arcane styling

**Parameters**:
- `visible` (boolean): Visible

**Variants**: active, inactive, locked

**Slots**: `icon`, `label`


### Mana Bar (`manaBar`)

**Description**: Magical energy bar with gradient fill and glow

**Parameters**:
- `value` (select): Value

**Variants**: mana, health, stamina

**Slots**: `children`


### Enchantment Alert (`enchantmentAlert`)

**Description**: Alert box with mystical border and glow effects

**Parameters**:
- `visible` (boolean): Visible

**Variants**: blessing, curse, neutral

**Slots**: `title`, `message`


### Shoji Screen (`shojiScreen`)

**Description**: Panel styled like a shoji sliding door with circuit pattern overlay

**Parameters**:
- `padding` (select): Padding

**Variants**: default, illuminated, dark

**Slots**: `children`


### Seigaiha Banner (`seigaihaBanner`)

**Description**: Banner with seigaiha wave pattern border accents

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, golden, cyan

**Slots**: `title`, `subtitle`


### Origami Card (`origamiCard`)

**Description**: Card with folded paper aesthetic and digital circuit accents

**Parameters**:
- `padding` (select): Padding

**Variants**: default, crane, lotus

**Slots**: `title`, `children`


### Torii Divider (`toriiDivider`)

**Description**: Horizontal divider styled like a torii gate silhouette

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, golden, neon

**Slots**: `children`


### Furoshiki Wrap (`furoshikiWrap`)

**Description**: Container with wrapping cloth aesthetic and tied corner accents

**Parameters**:
- `padding` (select): Padding

**Variants**: default, silk, digital

**Slots**: `children`


### Gear Badge (`gearBadge`)

**Description**: Badge with gear/cog border decoration and metallic finish

**Parameters**:
- `size` (select): Size

**Variants**: brass, copper, iron

**Slots**: `icon`


### Brass Panel (`brassPanel`)

**Description**: Panel with brass/copper frame and rivets in Victorian industrial style

**Parameters**:
- `padding` (select): Padding

**Variants**: default, aged, polished

**Slots**: `title`, `children`


### Clockwork Progress (`clockworkProgress`)

**Description**: Progress bar with clockwork/gear aesthetic and metallic finish

**Parameters**:
- `value` (select): Value

**Variants**: brass, copper, iron

**Slots**: `children`


### Halftone Card (`halftoneCard`)

**Description**: Card with halftone dot pattern background and bold pop-art borders

**Parameters**:
- `padding` (select): Padding

**Variants**: default, red, blue, yellow

**Slots**: `title`, `children`


### Bold Caption (`boldCaption`)

**Description**: Large bold caption text container with pop-art styling

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, outline, shadow

**Slots**: `text`


### Wow Badge (`wowBadge`)

**Description**: Comic-style explosion badge with starburst shape

**Parameters**:
- `size` (select): Size

**Variants**: wow, pow, bam

**Slots**: `label`


### Leaf Panel (`leafPanel`)

**Description**: Panel with organic leaf-shaped border and nature-inspired styling

**Parameters**:
- `padding` (select): Padding

**Variants**: default, lush, minimal

**Slots**: `title`, `children`


### Solar Progress (`solarProgress`)

**Description**: Progress bar with solar energy aesthetic and warm gradients

**Parameters**:
- `value` (select): Value

**Variants**: solar, wind, water

**Slots**: `children`


### Eco Alert (`ecoAlert`)

**Description**: Alert component with eco-friendly nature aesthetic

**Parameters**:
- `visible` (boolean): Visible

**Variants**: info, growth, warning

**Slots**: `title`, `message`


### Status Window (`statusWindow`)

**Description**: RPG status window with ornate double-border and gradient background

**Parameters**:
- `padding` (select): Padding

**Variants**: default, dark, golden

**Slots**: `title`, `children`


### Menu List (`menuList`)

**Description**: RPG-style menu list container with beveled border

**Parameters**:
- `visible` (boolean): Visible

**Variants**: default, compact, wide

**Slots**: `children`


### Gold Frame (`goldFrame`)

**Description**: Ornate golden frame for important content with metallic gradient border

**Parameters**:
- `padding` (select): Padding

**Variants**: gold, silver, bronze

**Slots**: `children`


### Grid Section (`section`)

**Description**: Asymmetric grid section with unequal columns

**Parameters**:
- `split` (select): Column Split

**Variants**: default, inverted

**Slots**: `left`, `right`


### Transition Divider (`divider`)

**Description**: Gradient divider between parallax sections

**Parameters**:
- `height` (select): Height

**Variants**: gradient, solid, fade

**Slots**: `text`


### Sidebar (`sidebar`)

**Description**: Semi-transparent white sidebar with blur effect

**Parameters**:
- `width` (select): Width

**Variants**: default

**Slots**: `logo`, `children`


### Stat Card (`statCard`)

**Description**: Dashboard statistic card with label, value and trend

**Parameters**:
- `size` (select): Size

**Variants**: default, withIndicator

**Slots**: `label`, `value`, `trend`


### Nav Item (`navItem`)

**Description**: Sidebar navigation item with active state

**Parameters**:
- `size` (select): Size

**Variants**: default, active

**Slots**: `icon`, `label`


### Channel Card (`channelCard`)

**Description**: Bottom channel statistics card with gradient background

**Parameters**:
- `padding` (select): Padding

**Variants**: default

**Slots**: `title`, `children`


### Floating Card (`floatingCard`)

**Description**: Rotated floating card for hero sections

**Parameters**:
- `rotation` (select): Rotation

**Variants**: purplePink, cyanGreen, pinkRose

**Slots**: `icon`, `label`


### Decorator (`decorator`)

**Description**: Animated decorative icons for backgrounds

**Parameters**:
- `size` (select): Size

**Variants**: star, rocket, sparkles

**Slots**: `icon`


### Glass Panel (`glassPanel`)

**Description**: Large liquid glass panel for sections and containers

**Parameters**:
- `padding` (select): Padding

**Variants**: default

**Slots**: `children`


### Refraction Badge (`refractionBadge`)

**Description**: Small glass capsule badge with rainbow edge and pulse animation

**Parameters**:
- `size` (select): Size
- `pulse` (boolean): Pulse Animation

**Variants**: default, success, warning, error

**Slots**: `icon`, `label`


### Glass Stack (`glassStack`)

**Description**: Multiple glass layers stacked with offset for depth effect

**Parameters**:
- `layers` (select): Layers

**Variants**: default

**Slots**: `children`


---
