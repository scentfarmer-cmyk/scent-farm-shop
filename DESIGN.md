---
name: SCENT FARM
description: A brand-store storefront for a 감성캠핑 and interior goods shop on Cafe24, with one yellow that turns red and pine at Christmas.
colors:
  ink: "#1a1a1a"
  ink-sub: "#5f5f5b"
  ink-faint: "#6b6b67"
  line: "#e4e3df"
  band: "#f3f3f1"
  tile: "#ecebe7"
  paper: "#ffffff"
  hero-night: "#151515"
  signal-yellow: "#ffd23f"
  logo-mustard: "#d9a51f"
  sale-amber: "#a15c00"
  xmas-red: "#d4202c"
  xmas-sale-red: "#c41d28"
  pine: "#1d5a3e"
  xmas-hero-night: "#0e1418"
typography:
  display:
    fontFamily: "Noto Sans KR, Apple SD Gothic Neo, Malgun Gothic, system-ui, sans-serif"
    fontSize: "32px"
    fontWeight: 900
    lineHeight: 1.2
    letterSpacing: "0.02em"
  headline:
    fontFamily: "Noto Sans KR, Apple SD Gothic Neo, Malgun Gothic, system-ui, sans-serif"
    fontSize: "30px"
    fontWeight: 900
    lineHeight: 1.2
  title:
    fontFamily: "Noto Sans KR, Apple SD Gothic Neo, Malgun Gothic, system-ui, sans-serif"
    fontSize: "19px"
    fontWeight: 400
    lineHeight: 1.4
  price:
    fontFamily: "Noto Sans KR, Apple SD Gothic Neo, Malgun Gothic, system-ui, sans-serif"
    fontSize: "18px"
    fontWeight: 900
    letterSpacing: "-0.01em"
    fontFeature: "tnum"
  nav:
    fontFamily: "Noto Sans KR, Apple SD Gothic Neo, Malgun Gothic, system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 500
  body:
    fontFamily: "Noto Sans KR, Apple SD Gothic Neo, Malgun Gothic, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.45
  label:
    fontFamily: "Noto Sans KR, Apple SD Gothic Neo, Malgun Gothic, system-ui, sans-serif"
    fontSize: "13px"
    fontWeight: 700
rounded:
  chip: "3px"
  button: "6px"
  ticket: "8px"
  card-mobile: "10px"
  card: "12px"
  card-feature: "16px"
  pill: "999px"
spacing:
  gutter: "24px"
  gutter-mobile: "16px"
  container: "1280px"
  grid-row: "44px"
  grid-col: "16px"
  section: "104px"
  section-mobile: "64px"
  band-gap: "120px"
components:
  button-outline:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.nav}"
    rounded: "{rounded.button}"
    padding: "0 30px"
    height: "52px"
  button-outline-hover:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
  header-pill:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "0 16px"
    height: "38px"
  header-pill-hover:
    backgroundColor: "{colors.band}"
  product-image:
    backgroundColor: "{colors.tile}"
    rounded: "{rounded.card}"
  cart-button:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    size: "42px"
  cart-button-hover:
    backgroundColor: "{colors.signal-yellow}"
    textColor: "{colors.ink}"
  cart-button-done:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
  count-badge:
    backgroundColor: "{colors.signal-yellow}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    height: "18px"
  ticket:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.ticket}"
    padding: "24px 22px"
  toast:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    rounded: "{rounded.pill}"
    padding: "12px 20px"
---

# Design System: SCENT FARM

## Overview

**Creative North Star: "The Brand Store Shelf"**

A Naver-brand-store-style storefront: the brand moves in a full-bleed video banner, the store's own header is laid over that banner, and then the page turns into shelves of real products with real prices. The world is white paper, near-black ink and warm grey bands, with exactly one signature colour carrying the logo, the slogan band, highlights and the cart count. Mood comes from the owner's video and product photos, not from decoration; everything the system draws itself is flat, square-photo, pill-control and heavy-caps.

The system is seasonal by construction. One body class (`sf-season-xmas`) swaps the signature yellow for a Christmas red, brings in pine green for the benefit band, badges and marks, turns the logo white over the banner, and starts falling snow. Every seasonal surface reads its colour from the same small set of custom properties, so a season is a token swap, never a second stylesheet.

Density is retail: four product columns on desktop (five in the ALL PRODUCT grid, three large in MD PICK), two on mobile, product names at a readable 14px, prices at 18px/900. The header is a white bar on sub pages and goes transparent over the banner on the home page.

**Key Characteristics:**
- One signature accent, used as a fill under ink, never as body text on white.
- Seasons are a token swap on `<body>`: yellow by default; red, pine and snow at Christmas.
- Section titles are Latin caps at weight 900 (BEST ITEM, CAMPING, MD PICK).
- Square product photos with 12px corners on a warm tile, the cart button floating on the photo.
- Every control the shopper handles is a pill or a gently rounded box with a 1px to 1.5px outline.
- Depth only on things that float over content: the sticky bar, the cart button, the floating buttons.

## Colors

A near-monochrome warm-grey retail page with one loud seasonal accent.

### Primary
- **Signal Yellow** (`signal-yellow`): the season accent by default. Fills the brand band, the benefit band, the cart count, the 1,000P mark, the cart button hover and text selection; colours the logo mask over the dark banner. Always carries ink (`ink`) on top.
- **Christmas Red** (`xmas-red`): replaces Signal Yellow as the accent under `sf-season-xmas`. Fills the brand band (with white text), the cart count, the X-MAS section title, the sub-page logo and the sticky-bar logo.

### Secondary
- **Pine** (`pine`): Christmas only. Fills the benefit band, the 1,000P mark and the product badges. Focus rings are ink on light surfaces and white over the banner, in both seasons.

### Tertiary
- **Logo Mustard** (`logo-mustard`): the logo colour on the white sub-page header in the default season, a deeper gold than Signal Yellow so the wordmark holds on white.
- **Sale Amber** (`sale-amber`) / **Christmas Sale Red** (`xmas-sale-red`): discount rate, the top-bar point notice on white, and the ticket issuer line. Amber is the readable-on-white stand-in for yellow.

### Neutral
- **Ink** (`ink`): text, outline buttons, the toast, the "added" cart state, the sticky-bar logo in the default season.
- **Ink Sub** (`ink-sub`) / **Ink Faint** (`ink-faint`): section subtitles, "more" links, footer copy; struck-through original prices and copyright.
- **Line** (`line`): header and sticky-bar bottom rule, footer divider.
- **Band** (`band`): the member band, the footer, hover fill for header pills and ticket stubs.
- **Tile** (`tile`): the placeholder behind product photos.
- **Paper** (`paper`): page ground, sub-page header, sticky bar, tickets.
- **Hero Night** (`hero-night`) / **Christmas Hero Night** (`xmas-hero-night`): banner ground behind the video and the empty-slot note.

### Named Rules
**The One Accent Rule.** A season has one accent. Every accent use reads `--sf-accent` (and its `--sf-on-accent` partner); never hardcode the yellow or the red into a component.

**The Yellow Is a Ground Rule.** Signal Yellow is a fill under ink text or a colour on the dark banner. On white it never carries text; discount and notice text use Sale Amber instead.

**The Season Is a Class Rule.** Christmas is `sf-season-xmas` on `<body>`, which swaps accent, on-accent, logo, sale, badge, hero ground and adds pine. New seasonal surfaces add properties to that block; they do not fork components.

## Typography

**Display Font:** Noto Sans KR (with Apple SD Gothic Neo, Malgun Gothic, system-ui)
**Body Font:** Noto Sans KR, same stack, loaded at 400/500/700/900

**Character:** One family doing everything, carried by weight contrast: 900 for section titles, ticket figures, prices and the footer phone number; 400 to 500 for names and navigation. Hangul and Latin sit in the same face, so Korean copy and English section caps share one voice.

### Hierarchy
- **Display** (900, 32px, 1.2, +0.02em): home section titles in Latin caps (BEST ITEM, X-MAS, CAMPING, MD PICK, ALL PRODUCT). 22px on mobile, left-aligned with the "more" link opposite.
- **Headline** (900, 30px): the benefit band title; ticket figures (900, 32px, -0.02em).
- **Title** (400, 19px, 1.4): MD PICK product names, one line.
- **Price** (900, 18px, -0.01em, tabular figures): selling price; discount rate beside it at 700/16px in the sale colour; MD PICK prices at 20px.
- **Nav** (500, 15px): category menu over the banner; 14px in the sticky bar and on tablet/mobile.
- **Body** (400, 14px, 1.45): product names, clamped to two lines with a reserved two-line height so rows align.
- **Label** (700, 13px): card brand line, footer headings (+0.04em), ticket stubs, top-bar store name (700, 12px, +0.1em).
- **Section subtitle** (400, 15px, `ink-sub`): an optional single Korean line under a display title, used where it adds meaning (BEST ITEM, MD PICK).

### Named Rules
**The Weight Carries It Rule.** Hierarchy comes from weight (400 / 500 / 700 / 900), not from a second family or from colour. A new heading level is a new weight or size in Noto Sans KR.

**The Numbers Line Up Rule.** Prices, counts and phone numbers use tabular figures.

## Layout

A centred 1280px container with 24px gutters (16px on mobile). The home page runs: 820px video banner with the header laid over it, a member band at the fold, product sections spaced 104px apart (88px for the first; 64px / 48px on mobile), a full-bleed brand band 120px below the shelves, MD PICK, a full-bleed benefit band, ALL PRODUCT, footer.

- **Header:** 38px top bar (store name left; login, join, cart count right), a 104px three-column mast (Kakao channel pill left, logo centred at 228px, search pill right), then the category menu spread edge to edge with `space-between`. Mobile: 34px top bar, 64px mast with icon-only pill and search, 158px logo, a horizontally scrolling menu strip faded out on the right.
- **Banner:** 820px on desktop; `min(62svh, 560px)` with a 440px floor on mobile. A 320px top gradient shade keeps the laid-over header legible.
- **Product grids:** 4 columns at 44px row / 16px column gaps; the 5-column ALL PRODUCT grid at 40px / 14px (4 columns under 1100px); MD PICK at 3 columns / 28px, which becomes a horizontal snap carousel at 78% card width on mobile; all other grids drop to 2 columns at 28px / 10px.
- **Sticky bar:** a 60px opaque white bar (52px on mobile) slides in once the banner leaves the viewport, carrying a small logo, the menu and cart. The floating buttons (top, share, chat) appear at the same moment.
- **Breakpoints:** 1100px (tablet) and 767px (mobile).

## Elevation & Depth

Flat by default. Content (cards, bands, tickets, header) sits on tonal grounds: white paper, warm grey band, warm tile. Shadows appear only on elements that float above the page.

### Shadow Vocabulary
- **Sticky lift** (`box-shadow: 0 6px 18px rgba(0,0,0,0.06)`): the sticky bar once it is on.
- **Float lift** (`box-shadow: 0 4px 14px rgba(0,0,0,0.14)`): the cart button over a product photo.
- **Float soft** (`box-shadow: 0 4px 14px rgba(0,0,0,0.08)`): the fixed top/share/chat buttons.

### Named Rules
**The Only Floaters Cast Shadows Rule.** A shadow means "this sits above the page and moves with you or over a photo". Cards, bands and tickets stay flat.

## Shapes

Three corner families. Photos and containers are gently rounded (12px product photos, 16px MD PICK photos, 10px on mobile, 8px tickets). Shopper controls are pills (999px): header pills, search, cart count, cart button, floating buttons, toast, play button, banner dots. Section call-to-action buttons are near-square (6px) with a 1.5px ink outline. Colour chips are 11px squares at 3px. The benefit tickets carry a dashed 1.5px perforation between body and stub. The logo is a single transparent mask (759:123) filled with a background colour, so every placement recolours it with one property.

## Components

### Buttons
Plain, outlined, decisive.
- **Shape:** near-square (6px), 52px tall, 0 30px padding, 1.5px ink outline, 700/15px label.
- **Outline (default):** paper fill, ink text. **Hover:** fills ink, text turns white; 200ms colour transition.
- **On the brand band:** outline in the on-accent colour over the accent; the solid variant fills on-accent with accent text, and the two swap on hover. 220px minimum width; full width stacked on mobile.

### Header pills and search
- **Style:** 999px pills, 38px tall (search 40px), 1px outline at 16% ink on white, 60% white over the banner, with a 32% black fill over the banner so they hold on any video frame.
- **Hover / focus-within:** fill deepens (band on white, 55% black over the banner) and the outline goes full strength.
- **Mobile:** icon-only 40px circles; search expands to a full-width bar on tap.

### Product card
The signature retail unit.
- **Image:** 1:1 square, 12px corners, tile ground; the photo scales to 1.035 over 700ms on hover.
- **Cart button:** a 42px white circle with float lift, bottom-right of the photo; hidden until card hover or focus on desktop, always visible on mobile at 36px. Hover fills the accent; after adding it turns ink and a pill toast confirms.
- **Text stack:** brand line (label), name (body, two lines reserved), struck original price, discount rate in the sale colour beside the 900-weight price, optional colour chips.
- **MD PICK variant:** 16px corners, 19px one-line names, 20px prices.

### Count badge and mark
- **Count badge:** an 18px accent pill with on-accent 700/11px tabular figures, next to the cart link.
- **Mark:** an inline accent fill behind the benefit phrase in the member band ("적립금 1,000P"); pine with white text at Christmas.

### Benefit ticket
A white coupon on the accent (pine at Christmas) band: 8px corners, 132px tall, a 900-weight figure, a short description, and a 92px stub behind a dashed perforation holding a 40px ink circle icon and an action. Two per row on desktop, stacked on mobile.

### Navigation
- **Category menu:** 500/15px, spread full width, 2px underline on hover. The seasonal category is 700 with a 3px accent underline offset 6px (underline dropped over the banner in the default season, where yellow would not read).
- **Sticky bar:** opaque paper, 60px, 132px logo (ink by default, accent at Christmas), scrolling menu, cart link.

### Video banner
Slides cross-fade over 900ms; dots are 8px pills that stretch to 22px when current; a 32px pill play/pause sits after the dots. An empty slot shows a dashed note until the owner's video is in place. At Christmas, 50 white flakes fall behind the controls; snow and autoplay stop under reduced motion.

## Do's and Don'ts

### Do:
- **Do** read every seasonal colour from `--sf-accent`, `--sf-on-accent`, `--sf-logo`, `--sf-sale`, `--sf-badge-bg`/`--sf-badge-fg` and `--sf-pine`, so `sf-season-xmas` restyles it for free.
- **Do** put ink on Signal Yellow and white on Christmas Red and Pine.
- **Do** keep product photos square at 12px corners on the tile ground, with names readable at 14px and prices at 900 weight.
- **Do** title home sections in Latin caps at 900; add a Korean subtitle only when it says something the title does not.
- **Do** make shopper controls pills with a 1px outline, and section actions 6px outlined buttons.
- **Do** colour the logo by changing the mask's background, never by swapping image files.
- **Do** ease with `cubic-bezier(0.16, 1, 0.3, 1)`: 200ms for colour, 260 to 420ms for movement, 700 to 900ms for photos and slides; turn transitions and snow off under reduced motion.

### Don't:
- **Don't** set Signal Yellow text on white; use Sale Amber for discount and notice text.
- **Don't** add a second accent alongside the season's accent; Pine exists only inside the Christmas season.
- **Don't** shadow cards, bands or tickets; shadows belong to the sticky bar, the cart button and the floating buttons.
- **Don't** hardcode products, prices or footer business details; they come from Cafe24 modules and shop-info variables.
- **Don't** introduce a second typeface; hierarchy is weight within Noto Sans KR.
