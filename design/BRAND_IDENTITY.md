# Scentient — Brand Identity & Design System

> *A fragrance as unique as you are.*

---

## 1. Brand Essence

| Attribute | Description |
|-----------|-------------|
| **Mission** | To make bespoke fragrance accessible, personal, and intelligent — using AI to decode your personality into scent. |
| **Vision** | A world where everyone can wear a fragrance that truly represents who they are. |
| **Tagline** | *"You, distilled."* |
| **Brand Personality** | Sophisticated, warm, intuitive, mysterious, tech-forward, personal |
| **Archetype** | The Magician + The Creator — transformative, individualistic, visionary |

## 2. Brand Voice & Tone

| Context | Tone | Example |
|---------|------|---------|
| Onboarding | Warm & inviting | "Let's discover what makes you *you*." |
| Quiz Questions | Playful & curious | "Do you burn the midnight oil or rise with the sun?" |
| Blend Results | Poetic & celebratory | "Amber Ember — warmth wrapped in mystery. Yours alone." |
| Error/System | Calm & reassuring | "Give us a moment to perfect your blend." |
| Notifications | Gentle & personalized | "Your signature is ready. Come home to your scent." |

**Do:** Use em-dashes — they feel literary. Use second-person ("you"). Use lowercase for warmth in casual contexts.
**Don't:** Sound clinical, use jargon, be overly salesy, use exclamation marks excessively.

## 3. Color Palette

### Primary Palette

```
 🫎 Deep Amethyst   #2D1B3D   ——  Primary brand color. Mystery, luxury, depth.
    Warm Amber      #C88A5B   ——  Warmth, sensuality, the glow of a candle.
    Cream           #F5F0EB   ——  Softness, approachability, canvas.
    Ink Navy        #1A1D2B   ——  Strength, stability, digital-native feel.
```

### Secondary Palette

```
    Rose Gold       #E8B4A2   ——  Premium accent, femininity, elegance.
    Sage            #A3B5A1   ——  Freshness, nature, balance.
    Electric Violet #7C3AED   ——  AI/tech accent for interactive elements.
    Warm Sand       #D4C5B2   ——  Neutral warmth, grounding.
    Midnight        #0F0A1A   ——  Deepest shade for dark mode foundations.
```

### Functional Colors

```
    Success         #4CAF7A   ——  Blend complete, confirmation.
    Error           #D94A5F   ——  Problems, issues.
    Warning         #E8A838   ——  Low cartridge, attention needed.
    Info            #6B8DD4   ——  Tips, hints.
```

### Usage Guidelines

- **Dark mode default**: Backgrounds use Deep Amethyst (#2D1B3D) to Midnight gradient
- **Light mode**: Cream backgrounds with Ink Navy text
- **Primary actions**: Warm Amber CTA buttons
- **AI/tech elements**: Electric Violet glow effects
- **Premium accents**: Rose Gold for borders, badges, premium tier UI

## 4. Typography

### Primary: "Sora" (Headings) — [Google Fonts](https://fonts.google.com/specimen/Sora)
A modern, geometric sans-serif with subtle curves — feels both premium and approachable.

```
H1: Sora ExtraBold 64/72    ——  Hero text, splash screens
H2: Sora Bold 40/48         ——  Section headers
H3: Sora SemiBold 28/36     ——  Card titles, quiz section titles
H4: Sora Medium 20/28       ——  Blend names, feature titles
```

### Body: "Inter" (Text) — [Google Fonts](https://fonts.google.com/specimen/Inter)
Highly legible, excellent for UI at all sizes.

```
Body Large:    Inter Regular 18/28     ——  Card body text
Body:          Inter Regular 16/24     ——  Primary reading text
Body Small:    Inter Regular 14/20     ——  Secondary text, captions
Caption:       Inter Medium 12/16      ——  Labels, timestamps
Button:        Inter SemiBold 16/24    ——  All button text
```

### Accent: "Playfair Display" (Special)
For the Scentient wordmark logo and special occasion text.

```
Wordmark:    Playfair Display Bold Italic  ——  Logo
Pull Quote:   Playfair Display Regular Italic 28/36  ——  Quiz results, blend descriptions
```

## 5. Logo System

### Primary Logo — "The Alchemist Mark"
A custom lettermark combining "S" with a swirling scent trail / DNA helix motif.
- **Symbol**: Abstract S-curve that evokes a scent molecule, a swirling ribbon, and a DNA helix
- **Wordmark**: "Scentient" in Playfair Display Bold Italic

### Logo Variations
1. Full logo (symbol + wordmark) — primary usage
2. Symbol only (the mark) — app icon, favicon, avatar
3. Wordmark only — navigation headers, loading states

### Logo Clear Space
Minimum clear space = height of the "S" on all sides.

### Logo Do's & Don'ts
- ✅ Use on brand-approved backgrounds only
- ✅ Lockup should always have the mark to the left of the wordmark
- ❌ Never recolor the logo — use brand-approved black, white, or amethyst versions
- ❌ Never distort, rotate, or add effects

### Logo Colors
On light backgrounds: Deep Amethyst + Warm Amber
On dark backgrounds: Cream + Rose Gold
Monochrome: Solid Cream (on dark) or Solid Deep Amethyst (on light)

## 6. UI Design Language

### Shapes & Corners
- Cards: 16px border radius (generous, friendly)
- Buttons: 12px border radius
- Input fields: 12px border radius
- Modal sheets: 20px top corners only
- Avatars/thumbnails: Circular (50%)

### Shadows & Elevation
```
Level 1 (cards):    0 2px 8px rgba(45, 27, 61, 0.08)
Level 2 (modals):   0 8px 32px rgba(45, 27, 61, 0.12)
Level 3 (toasts):   0 16px 48px rgba(45, 27, 61, 0.16)
Glow (accent):      0 0 20px rgba(200, 138, 91, 0.3)
Tech (AI glow):     0 0 24px rgba(124, 58, 237, 0.25)
```

### Iconography
- Line style: 2px stroke, rounded caps and joins
- Scent-specific icons: perfume bottle, molecule, flower, spice, wood, citrus
- Always use consistent stroke width across the system

### Gradient (Primary)
`linear-gradient(135deg, #2D1B3D 0%, #1A1D2B 100%)` — for backgrounds
`linear-gradient(135deg, #C88A5B 0%, #E8B4A2 100%)` — for accent overlays

## 7. Imagery & Photography

### Style Guide
- **Warm, diffused lighting** with amber/golden tones
- **Macro photography** of raw scent ingredients (vanilla pods, citrus cross-sections, rose petals, cedar bark, amber stones)
- **Abstract fluid art** — ink drops in water, smoke swirls, pigment dispersion
- **Human moments** — close-ups of skin, wrist, collarbone where fragrance is applied
- **Tech minimalism** — clean product shots on dark backgrounds with subtle lighting

### Mood Keywords
Warm, hazy, intimate, close-up, textured, organic, glowing, cinematic

---

## 8. App Icon

The Scentient app icon features the Alchemist Mark (the abstract S/swirl) in Rose Gold on a Deep Amethyst gradient background, with a subtle warm glow emanating from the center.

## 9. Scentient Studio (Hardware) Design Language

- **Form**: A sleek, rounded capsule shape — like a futurist's perfume bottle
- **Material**: Matte black/dark amethyst body with rose gold metallic accents
- **Interface**: A single circular OLED display that shows the AI profile animation during blending
- **Lighting**: Warm amber LED glow that pulses during the blending process
- **Top**: Clear glass chamber revealing the mixing process
- **Base**: Non-slip, weighted with subtle brand engraving
- **Cartridge slot**: Hidden magnetic attachment underneath the top cap
- **Dimensions**: Approximately 4" wide × 8" tall × 4" deep

## 10. Scent Capsule Packaging

- **Material**: Matte black carton with rose gold foil stamping
- **Shape**: Hexagonal tube (evokes a perfume bottle / chemistry)
- **Label**: Minimal — scent family name (e.g., "WOOD", "FLORAL", "SPICE"), cartridges per pack
- **Interior**: Individual recyclable plastic cartridges color-coded by scent family
- **Unboxing**: Reveal tray with tissue paper in cream with gold foil flecks

---

## 11. Design Assets Summary

| File | Description |
|------|-------------|
| `logo-full.svg` | Full logo (symbol + wordmark) |
| `logo-symbol.svg` | Symbol-only (the Alchemist Mark) |
| `logo-wordmark.svg` | Wordmark only |
| `color-palette.png` | Visual color palette swatches |
| `app-icon.png` | Mobile app icon |
| `moodboard-app.png` | App UI visual mood board |
| `moodboard-hardware.png` | Hardware/product visual mood board |
| `design-system-preview.png` | Overview of the design system |

---

## 12. Eastern & Western Theme Extensions

> Full theme documentation in `EASTERN_WESTERN_THEMES.md`  
> Mockups in `theme-eastern-dashboard.png`, `theme-western-dashboard.png`, `theme-dual-dashboard.png`

### Overview
Scentient supports two distinct visual sub-themes that reflect different fragrance traditions. These themes affect blend cards, bottles, mood boards, and UI component styling.

### Theme 1: Eastern ("The Enigmatic")
- **Mood**: Ancient, warm, mysterious, meditative
- **Palette**: Cinnabar Red #8B2F3A, Amber Gold #D4A04A, Oud Wood #3D2018
- **Texture**: Henna patterns, hammered metal, incense smoke
- **Typography**: Playfair Display (serif, literary)

### Theme 2: Western ("The Fresh")
- **Mood**: Bright, clean, uplifting, airy
- **Palette**: Sage Green #7B9E7B, Lavender Blue #7B8FA1, Linen White #F0EDE6
- **Texture**: Linen weave, watercolor wash, pressed flowers
- **Typography**: Inter (sans-serif, modern, crisp)

### Dual-Blend Dashboard
A split-view dashboard showing Eastern and Western blends side by side, enabling users to explore and compare both traditions. See `EASTERN_WESTERN_THEMES.md` for full specs.

---

*Scentient Design System v1.1 — Agent Product Designer*
