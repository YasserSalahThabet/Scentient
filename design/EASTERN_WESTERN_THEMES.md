# Scentient — Eastern & Western Visual Themes

> *Expanding the Scentient design system to encompass dual visual identities — Eastern and Western fragrance heritage.*

---

## Overview

Scentient's AI profiling engine can create blends inspired by two distinct olfactory traditions. This document defines the visual language for each theme, including dedicated color palettes, textures, typography treatments, imagery style, and UI component theming.

### When Each Theme Appears

| Context | Theme Used |
|---------|-----------|
| User's quiz results indicate "Eastern" scent preferences | Eastern theme for blend card, bottle, animations |
| User's quiz results indicate "Western" scent preferences | Western theme for blend card, bottle, animations |
| Dashboard showing current blend | Matches user's blend profile |
| "My Scents" library | Each blend card shows its theme's visual identity |
| Dual-blend comparison view | Side-by-side Eastern | Western layout |
| Marketing / discovery section | Rotating hero featuring both themes |

---

## 1. Eastern Theme — "The Enigmatic"

### Essence
Ancient, warm, mysterious, resinous, meditative. Inspired by Middle Eastern and South Asian perfume traditions — ouds, ambers, spices, bakhoor (incense), rose, and saffron.

### Color Palette

```
🟥 Cinnabar Red      #8B2F3A   ——  Deep, ancient red. Passion, tradition, intensity.
   Amber Gold        #D4A04A   ——  Burnished gold. Opulence, warmth, aged richness.
   Oud Wood          #3D2018   ——  Dark, resinous brown. Depth, earth, mystery.
   Saffron Orange    #E8923A   ——  Bright spice. Warmth, sun, exotic energy.
   Incense Smoke     #2A2028   ——  Smoky charcoal. Mystery, temple air, night.
```

```
   Rose Petal        #C4697A   ——  Damask rose. Romance, tradition, floral heart.
   Sandalwood        #C4A882   ——  Pale sandalwood. Creamy wood, meditation, calm.
   Henna Green       #4A5B3A   ——  Earthy green. Nature, herbs, balance.
   Gold Leaf         #F0D480   ——  Bright metallic. Celebration, luxury, detail.
   Bakhoor Ember     #6E3030   ——  Glowing ember. Warmth, incense, ritual.
```

### Gradients

```
Primary Gradient:     linear-gradient(135deg, #3D2018 0%, #8B2F3A 50%, #D4A04A 100%)
Card Gradient:        linear-gradient(180deg, #2A2028 0%, #3D2018 100%)
Glow Effect:          0 0 30px rgba(212, 160, 74, 0.25)
Accent Overlay:       linear-gradient(135deg, #D4A04A 0%, #E8923A 100%)
```

### Textures & Patterns
- **Henna/Mandala motifs** — delicate, repeating geometric floral patterns for card backgrounds
- **Hammered metal texture** — for premium badges and borders
- **Silk damask** — subtle fabric weave pattern for blend cards
- **Incense smoke** — soft, wispy overlay effects for hero sections
- **Gold foil** — metallic shimmer for blend names and premium indicators

### Typography Adjustments
- **Blend names**: Playfair Display Bold Italic — feels Old World, literary
- **Accent script**: Optional Arabic-inspired calligraphy for "Eastern" label badges
- **Pull quotes**: Set in Playfair Display with increased letter-spacing (0.05em) for elegance

### Imagery Style
- **Lighting**: Warm golden hour / candlelit — low key, dramatic shadows
- **Subjects**: Oud chips smoldering, rose petals on marble, gold jewelry, carved wooden chests, copper vessels, frankincense smoke
- **Color grading**: Warm tint (CT +15), elevated contrast, slight sepia tone
- **Depth**: Shallow depth of field, macro textures

### UI Component Theming

| Component | Eastern Treatment |
|-----------|------------------|
| Blend card background | Oud Wood gradient with subtle henna pattern overlay |
| CTA button | Amber Gold (#D4A04A) with gold shimmer on press |
| Progress indicator | Cinnabar Red fill on dark background |
| Badges | Gold Leaf (#F0D480) with hammered metal texture |
| Active tab icon | Amber Gold glow |
| Switch/toggle | Rose Petal pink when active |
| Bottom sheet handle | Gold accent |
| AI glow effect | Warm amber (#D4A04A) |

### Eastern Blend Naming Convention
*"Oud Noir" • "Saffron Rose" • "Amber Spice" • "Henna Smoke" • "Gold Oud" • "Ember Incense"*

### Personality Traits → Eastern Blend
*Traditional • Mysterious • Intense • Romantic • Spiritual • Bold • Warm*

---

## 2. Western Theme — "The Fresh"

### Essence
Bright, clean, herbaceous, citrus-forward, uplifting. Inspired by European and Mediterranean perfume traditions — lavender fields, citrus groves, sea spray, fresh-cut grass, light woods.

### Color Palette

```
🌿 Sage Green        #7B9E7B   ——  Herbaceous green. Freshness, nature, calm.
   Lavender Blue     #7B8FA1   ——  Soft lavender. Elegance, tranquility, fields.
   Lemon Zest        #E8D44A   ——  Bright citrus. Energy, sun, cleanliness.
   Sea Foam          #B5D6C4   ——  Aquatic pale green. Ocean breeze, lightness.
   Linen White       #F0EDE6   ——  Crisp linen. Cleanliness, simplicity, air.
```

```
   Cedar Bark        #8B7D6B   ——  Light wood. Structure, nature, warmth.
   Lavender Bloom    #A893B8   ——  Pale violet. Softness, dreams, romance.
   Bergamot Green    #8BA87B   ——  Citrus leaf. Zest, vibrancy, morning.
   Stone Grey        #B8B2A8   ——  Limestone. Architecture, timelessness, ground.
   Petal Pink        #D4B8B0   ——  Blush petal. Softness, delicacy, bloom.
```

### Gradients

```
Primary Gradient:     linear-gradient(135deg, #7B9E7B 0%, #7B8FA1 50%, #F0EDE6 100%)
Card Gradient:        linear-gradient(180deg, #E8F0E8 0%, #F0EDE6 100%)
Glow Effect:          0 0 30px rgba(232, 212, 74, 0.2)
Accent Overlay:       linear-gradient(135deg, #E8D44A 0%, #B5D6C4 100%)
```

### Textures & Patterns
- **Linen weave** — subtle cross-hatch fabric pattern for card backgrounds
- **Watercolor wash** — soft, diluted pigment blooms for hero sections
- **Citrus cross-section** — repeating geometric pattern for accent areas
- **Breeze lines** — gentle horizontal wave lines for dividers and decoration
- **Pressed flower** — delicate botanical silhouettes for borders

### Typography Adjustments
- **Blend names**: Inter Bold (not Playfair) — more modern, crisp, clean
- **Body text**: Slightly larger leading (+4px) for airy feel
- **Numbers/dates**: Tabular figures for clean alignment

### Imagery Style
- **Lighting**: Bright diffused daylight / overcast soft — high key, airy
- **Subjects**: Lavender fields in Provence, lemon groves, sea cliffs, fresh linen on a line, dew on grass, stone farmhouses
- **Color grading**: Cool tint (CT -5), slightly desaturated, elevated shadows
- **Depth**: Deep depth of field, expansive landscapes

### UI Component Theming

| Component | Western Treatment |
|-----------|------------------|
| Blend card background | Linen White with subtle linen weave overlay |
| CTA button | Sage Green (#7B9E7B) with fresh lift animation on press |
| Progress indicator | Lavender Blue fill on light background |
| Badges | Linen White with Sage Green border, subtle shadow |
| Active tab icon | Sage Green |
| Switch/toggle | Lavender Blue when active |
| Bottom sheet handle | Stone Grey |
| AI glow effect | Soft green (#7B9E7B) |

### Western Blend Naming Convention
*"Lavender Sky" • "Citrus Grove" • "Sea Salt & Sage" • "Linen Breeze" • "Morning Dew" • "Cedar & Stone"*

### Personality Traits → Western Blend
*Modern • Bright • Free-spirited • Calm • Adventurous • Fresh • Minimalist*

---

## 3. Dual-Blend Dashboard

### Concept
A split-view dashboard where the user can view their current blend alongside a contrasting recommendation from the opposite tradition. This encourages exploration and showcases the range of the Scentient system.

### Layout

```
┌─────────────────────────────────────┐
│        Your Scent Profile           │
│     ┌──────────┐ ┌──────────┐      │
│     │  Eastern  │ │  Western  │     │
│     │  Blend    │ │  Blend    │     │
│     │           │ │           │     │
│     │ Oud Noir  │ │Lavender   │     │
│     │ ═══════   │ │ Sky ═══   │     │
│     │ Warmth: 84│ │Fresh: 91  │     │
│     └──────────┘ └──────────┘      │
│        [Explore More]              │
└─────────────────────────────────────┘
```

### Dual-Blend Card Specs

| Element | Left Card (Eastern) | Right Card (Western) |
|---------|--------------------|----------------------|
| Background | Oud Wood gradient + henna pattern | Linen White + linen weave |
| Bottle color | Deep ruby/amber | Pale sage green |
| Border | Gold Leaf (#F0D480) 2px | Sage Green (#7B9E7B) 2px |
| Shadow | Warm amber glow | Cool green glow |
| Blend name | Playfair Display, Gold Leaf | Inter Bold, Sage Green |
| Notes style | Serif, italic | Sans-serif, regular |
| Badge | "EASTERN" in Gold foil | "WESTERN" in Sage |
| Strength meter | Cinnabar Red fill | Lavender Blue fill |

### Interaction
- **Swipe left** on the Eastern card to reveal more Eastern blends
- **Swipe right** on the Western card to reveal more Western blends
- **Tap any card** to expand into full blend detail
- **Pinch to compare** — both cards scale down to reveal a comparison overlay
- **"Mix Opposite"** button — creates a blend that merges both traditions

---

## 4. Theme-Aware UI Components

### Blend Card (Eastern)
```json
{
  "background": "linear-gradient(180deg, #2A2028 0%, #3D2018 100%)",
  "pattern": "henna-mandala-subtle.svg",
  "borderRadius": 16,
  "borderColor": "#F0D480",
  "borderWidth": 2,
  "shadow": "0 8px 32px rgba(212, 160, 74, 0.2)",
  "nameColor": "#F0D480",
  "nameFont": "Playfair Display Bold Italic",
  "notesColor": "#C4A882",
  "notesFont": "Inter Regular Italic",
  "accentColor": "#D4A04A"
}
```

### Blend Card (Western)
```json
{
  "background": "linear-gradient(180deg, #F0EDE6 0%, #E8F0E8 100%)",
  "pattern": "linen-weave-subtle.svg",
  "borderRadius": 16,
  "borderColor": "#7B9E7B",
  "borderWidth": 2,
  "shadow": "0 8px 32px rgba(123, 158, 123, 0.15)",
  "nameColor": "#4A6B4A",
  "nameFont": "Inter Bold",
  "notesColor": "#7B8FA1",
  "notesFont": "Inter Regular",
  "accentColor": "#7B9E7B"
}
```

### Theme Toggle (App Settings)
A "Scent Preference" section in Profile settings allows users to:
- **"Let AI decide"** — based on quiz results (default)
- **"Eastern"** — prefer Eastern-themed visuals and recommendations
- **"Western"** — prefer Western-themed visuals and recommendations
- **"Show both"** — dual-blend dashboard mode

---

## 5. Marketing & Discovery Section

### "Discover the Spectrum" — Hero Section
A rotating hero banner on the Discover tab showing:

**Slide 1 — The East**
> *"Oud, amber, and ancient warmth. Discover the perfumery of the East."*
> Background: Deep red/amber gradient with incense smoke overlay
> CTA: "Explore Eastern Blends" (Gold button)

**Slide 2 — The West**
> *"Citrus, lavender, and fresh air. The spirit of the West."*
> Background: Soft green/blue gradient with breeze animation
> CTA: "Explore Western Blends" (Sage button)

**Slide 3 — Fusion**
> *"Why choose? Scentient blends both worlds."*
> Background: Split gradient — Eastern left, Western right
> CTA: "Create Your Fusion" (Amber gradient button)

---

## 6. Design Assets Summary

| File | Description |
|------|-------------|
| `theme-eastern-moodboard.png` | Eastern visual mood board |
| `theme-western-moodboard.png` | Western visual mood board |
| `theme-eastern-dashboard.png` | Eastern blend dashboard mockup |
| `theme-western-dashboard.png` | Western blend dashboard mockup |
| `theme-dual-dashboard.png` | Dual-blend side-by-side dashboard mockup |

---

*Scentient Eastern & Western Themes v1.0 — Agent Product Designer*
