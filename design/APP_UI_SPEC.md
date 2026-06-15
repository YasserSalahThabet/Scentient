# Scentient Mobile App — UI/UX Specification

> For the Mobile App Engineer. This document details every screen, flow, and interaction needed for the Scentient app.

---

## App Architecture

**Platform**: Cross-platform (React Native / Flutter)  
**Theme**: Dark mode default with light mode support. **Eastern & Western sub-themes** for blend cards (see Section 7).  
**Navigation**: Bottom tab navigation (5 tabs) + modal stack for quiz

### Navigation Structure

```
Tab 1: Home / Dashboard       — Current blend, quick actions
Tab 2: Discover / Quiz        — Personality quiz, scent exploration
Tab 3: My Scents              — Blend history, saved profiles
Tab 4: Studio                 — Connect to mixer, blend status
Tab 5: Profile                — Account, subscriptions, settings
```

---

## Screen Flows

### 1. Onboarding Flow (First Launch)

```
Splash Screen → Intro Carousel → Personality Quiz → Blend Reveal → Dashboard
```

#### Splash Screen
- **Design**: Deep Amethyst (#2D1B3D) background with subtle gradient animation
- **Logo**: The Alchemist Mark (symbol) centered, animated to pulse gently
- **Tagline**: "You, distilled." fades in below after 1s
- **Transition**: Logo morphs upward, tagline becomes "Let's discover you."

#### Intro Carousel (3 slides, swipable)
1. **"Your scent, decoded"** — AI profiling visual (neural net / molecule pattern)
2. **"A blend that's yours alone"** — Mixer device illustration
3. **"Mixed fresh, every time"** — Cartridge + bottle visual
- **CTA**: "Begin Your Journey" button (Warm Amber #C88A5B, 12px radius, full width)

#### Personality Quiz
- **Progress**: Thin pill-shaped bar at top, animated segments (amber on dark bg)
- **Question types**:
  - *Multiple choice*: 3-4 text options, clean cards
  - *Mood selection*: Visual icons/moods as circular buttons
  - *Slider*: Scale from "Calm" to "Adventurous" with gradient thumb
  - *Image select*: Which scene feels most like you? (4 image cards)
- **Question count**: 12-15 questions, ~3 minutes to complete
- **Transition**: Each question fades/slides to next
- **Back button**: Allowed, with previous answer preserved
- **Loading state**: After last question, show "Analyzing your personality..." with swirling amber particle animation (3-5 seconds)

#### Blend Reveal Screen 🎉
- **Celebration**: Confetti-like particle burst in amber and rose gold
- **Blend Name**: Large serif font (Playfair Display Bold Italic) — dynamically generated
- **Bottle Visual**: 3D-rendered custom bottle with the blend's color
- **Scent Notes**: 3-tier breakdown (Top, Heart, Base) with small circular color indicators
- **Strength Meter**: Arc/circular gauge showing intensity
- **Personality Match**: "98% match to your profile"
- **CTAs**: "Mix Now" (primary) | "Save for Later" (secondary)

---

### 2. Home Dashboard (Tab 1)

```
Header (blend name + date) → Current Blend Card → Quick Actions → Scent Mood
```

#### Header
- User's current blend name in Sora SemiBold
- Subtitle: "Mixed on [date]" in Inter Regular Small
- Settings icon (top-right)

#### Current Blend Card
- Large card (16px radius, soft shadow Level 1)
- Background: Subtle gradient based on blend's color profile
- Bottle illustration on the left
- Scent notes breakdown in 3 columns (Top | Heart | Base)
- "Remix" button (ghost style, amber text)

#### Quick Actions (horizontal scroll)
- "New Blend" — personality quiz shortcut
- "Order Cartridges" — reorder flow
- "Mix Now" — if mixer is connected
- "Gift This" — share/send blend

#### Scent Mood
- Small circular mood indicator showing current mood/aura
- Daily scent suggestion based on time of day

---

### 3. Quiz / Discover (Tab 2)

- **"Create New Blend"** — start fresh quiz
- **"Yesterday's Mood"** — quick remix based on current mood
- **Question bank**: 50+ questions, randomized for uniqueness
- **Mixer status**: Shows if Scentient Studio is connected via Bluetooth

---

### 4. My Scents Library (Tab 3)

- **Grid view**: 2-column grid of past blend cards
- **Each card**: Blend name, date created, small color swatch
- **Tap**: Opens blend detail (scent notes, strength, personality match)
- **Long press**: Options (rename, reorder cartridges, delete)
- **Favorites**: Heart icon to favorite blends
- **Search**: Filter by name, notes, or mood

#### Blend Detail Screen
- Full-screen hero with blend color
- Large blend name
- Scent pyramid visualization (animated bar chart)
- "Remix this" button
- "Order refill pack" 
- "Set as current"

---

### 5. Studio Connect (Tab 4)

- **Bluetooth status**: "Searching..." → "Connected" → "Ready to mix"
- **Mixer illustration**: Live 3D render of Scentient Studio device
- **Cartridge status**: Shows loaded cartridges (color-coded) with remaining %  
- **Mix button**: Large amber circle "Mix Your Blend" — pulsing when ready
- **Mixing animation**: Progress ring fills as device mixes
- **Completion**: "Your blend is ready!" with animated sparkle
- **Scent QR**: Option to generate a scannable QR code to share the blend

---

### 6. Profile / Account (Tab 5)

- **User avatar**: Generated based on personality profile (abstract art)
- **Personality summary**: "The Creative Introvert" / "The Bold Romantic" etc.
- **Subscription status**: Free / Premium, with upgrade CTA
- **Device management**: Connect/disconnect mixer
- **Settings**:
  - Notifications (blend ready, cartridge low, new questions)
  - Dark/Light mode toggle
  - Units (ml/oz)
  - Privacy & data
- **Gift History**: Sent/received blends
- **Referral code**: Share with friends

---

## UI Component Specs

### Buttons
| Type | Height | Radius | Color | Text |
|------|--------|--------|-------|------|
| Primary (CTA) | 56px | 12px | Warm Amber #C88A5B | Inter SemiBold 16, White |
| Secondary | 56px | 12px | Transparent, border 2px #C88A5B | Inter SemiBold 16, Amber |
| Ghost | 48px | 12px | Transparent | Inter Medium 14, Amber |
| Icon | 44px | 50% | Deep Amethyst light | Icon + tooltip |

### Cards
- **Radius**: 16px
- **Background**: Dark mode: #1A1D2B with 0.5 opacity; Light mode: #FFFFFF
- **Shadow**: Level 1 (0 2px 8px rgba(45,27,61,0.08))
- **Padding**: 20px

### Input Fields
- **Radius**: 12px
- **Background**: Dark mode: rgba(255,255,255,0.05); Light mode: rgba(0,0,0,0.03)
- **Border**: 1px solid rgba(200,138,91,0.2) on focus, transparent otherwise
- **Text**: Inter Regular 16, Cream on dark / Ink Navy on light
- **Placeholder**: Inter Regular 16, 40% opacity

### Bottom Tab Bar
- **Background**: Dark mode: #1A1D2B (solid); Light mode: #F5F0EB
- **Active icon**: Warm Amber #C88A5B
- **Inactive icon**: 40% opacity of text color
- **Label**: Inter Medium 10
- **Shape**: Slightly elevated with top shadow/elevation
- **Height**: 64px (safe area aware)

### Loading States
- **Skeleton loading**: Shimmer animation in brand gradients
- **Quiz processing**: Amber spinning ring + "Analyzing your personality..."
- **Mixer connecting**: Bluetooth symbol pulse animation
- **Image loading**: Fade-in with blur-up effect

### Empty States
- **No blends yet**: "Your first signature awaits" with quiz CTA
- **No mixer**: "Bring your Scentient Studio to life" with setup guide
- **No cartridges**: "Time to restock" with shop link

---

## Animations & Transitions

| Element | Animation | Duration | Easing |
|---------|-----------|----------|--------|
| Screen transitions | Slide up + fade | 300ms | ease-in-out |
| Quiz questions | Cross-fade / slide left | 350ms | ease-out |
| Blend reveal | Scale up + sparkle burst | 600ms | spring (damping 0.7) |
| Button press | Scale 0.95 → 1.0 | 100ms | ease |
| Tab switch | Instant / cross-fade | 200ms | ease |
| Particle effects | Continuous drift | — | linear |
| Scent pyramid | Bar grows from bottom | 400ms | ease-out (stagger 80ms) |

---

## Error States

| Scenario | Display |
|----------|---------|
| Network error | Toast: "Connection lost. Your blends are saved locally." |
| Mixer disconnected | Card: "Mixer not found" with retry button |
| Quiz save failed | "Don't worry, we saved your progress" — auto-retry |
| Cartridge empty | Inline warning: "[Cartridge name] is running low" with amber icon |
| Server error | "Give us a moment to perfect your blend" — calming message |

---

## Notifications

| Type | Trigger | Design |
|------|---------|--------|
| Blend ready | Mixer complete | Banner slide-down: "Amber Ember is ready" |
| Cartridge low | <20% remaining | In-app toast + (optional) push notification |
| New quiz | Weekly | Push: "Your mood has changed. Let's remix." |
| Gift received | Friend shares blend | Full-screen: "You've been gifted a scent!" |
| Subscription | Renewal/expiry | Modal sheet |

---

## Design Tokens (Reference for Code)

```json
{
  "colors": {
    "primary": {
      "amethyst": "#2D1B3D",
      "amber": "#C88A5B",
      "cream": "#F5F0EB",
      "navy": "#1A1D2B"
    },
    "secondary": {
      "roseGold": "#E8B4A2",
      "sage": "#A3B5A1",
      "violet": "#7C3AED",
      "sand": "#D4C5B2",
      "midnight": "#0F0A1A"
    },
    "functional": {
      "success": "#4CAF7A",
      "error": "#D94A5F",
      "warning": "#E8A838",
      "info": "#6B8DD4"
    }
  },
  "typography": {
    "family": {
      "heading": "Sora",
      "body": "Inter",
      "accent": "Playfair Display"
    },
    "heading": {
      "h1": { "size": 64, "lineHeight": 72, "weight": "ExtraBold" },
      "h2": { "size": 40, "lineHeight": 48, "weight": "Bold" },
      "h3": { "size": 28, "lineHeight": 36, "weight": "SemiBold" },
      "h4": { "size": 20, "lineHeight": 28, "weight": "Medium" }
    },
    "body": {
      "large": { "size": 18, "lineHeight": 28, "weight": "Regular" },
      "regular": { "size": 16, "lineHeight": 24, "weight": "Regular" },
      "small": { "size": 14, "lineHeight": 20, "weight": "Regular" },
      "caption": { "size": 12, "lineHeight": 16, "weight": "Medium" },
      "button": { "size": 16, "lineHeight": 24, "weight": "SemiBold" }
    }
  },
  "radius": {
    "card": 16,
    "button": 12,
    "input": 12,
    "modal": 20,
    "avatar": "50%"
  },
  "spacing": {
    "xs": 4,
    "sm": 8,
    "md": 16,
    "lg": 24,
    "xl": 32,
    "xxl": 48
  }
}
```

---

## Device Communication (for Mobile Engineer)

- **Protocol**: Bluetooth Low Energy (BLE) for local connection + WiFi for cloud sync
- **Services**: 
  - `blend_service` — send recipe, receive status
  - `cartridge_service` — read levels, types
  - `device_info` — firmware version, serial
- **Data format**: JSON over BLE characteristic
- **Authentication**: Pair on first connection, store securely

---

## Quiz Data Model (for AI/ML Engineer & Mobile Engineer)

```json
{
  "quiz_id": "uuid",
  "timestamp": "ISO8601",
  "questions": [
    {
      "id": "q_001",
      "type": "multiple_choice" | "mood" | "slider" | "image_select",
      "prompt": "How do you recharge?",
      "options": [
        {"id": "opt_a", "text": "Quiet night in", "traits": ["introvert", "thoughtful"]},
        {"id": "opt_b", "text": "Vibrant party", "traits": ["extrovert", "energetic"]},
        ...
      ],
      "answer": "opt_a",
      "weight": 1.0
    }
  ],
  "profile": {
    "traits": ["introvert", "creative", "romantic"],
    "mood": "contemplative",
    "persona": "The Thoughtful Dreamer"
  },
  "blend_recipe": {
    "name": "Amber Ember",
    "notes": {
      "top": ["bergamot", "saffron"],
      "heart": ["amber", "rose"],
      "base": ["sandalwood", "musk"]
    },
    "strength": 0.72,
    "color_profile": "#C88A5B"
  }
}
```

---

## 7. Dual-Blend Dashboard & Eastern / Western Themes

> Full theme specifications in `/home/team/shared/design/EASTERN_WESTERN_THEMES.md`  
> Mockup images in `/home/team/shared/design/theme-*-dashboard.png`

### Theme Concept

Scentient blends can be visually themed as **Eastern** (warm, amber/red/gold, oud-inspired) or **Western** (cool, green/blue/white, fresh-inspired) based on the user's quiz profile. The dual-blend dashboard shows both traditions side by side.

### Theme-Aware Blend Card Data Model

Each blend recipe returns a `theme` field:

```json
{
  "blend_recipe": {
    "name": "Oud Noir",
    "theme": "eastern",        // "eastern" | "western" | "fusion"
    "notes": {
      "top": ["saffron", "bergamot"],
      "heart": ["oud", "rose"],
      "base": ["amber", "musk"]
    },
    "strength": 0.84,
    "color_profile": "#8B2F3A"
  }
}
```

### Dual-Blend Dashboard (Tab 1 variant)

When a user has both an active Eastern and Western blend (or when "Show Both" mode is enabled in Profile settings), the dashboard displays a split layout:

```
┌─────────────────────────────────────┐
│        Your Scent Spectrum          │
│     ┌────────────┐ ┌───────────┐   │
│     │  EASTERN   │ │  WESTERN  │   │
│     │            │ │           │   │
│     │  Oud Noir  │ │Lavender   │   │
│     │  ════════  │ │ Sky ════  │   │
│     │ 84% match  │ │91% match  │   │
│     └────────────┘ └───────────┘   │
│         [ Explore More ]           │
└─────────────────────────────────────┘
```

### Card Specs Summary

| Element | Eastern Card | Western Card |
|---------|-------------|-------------|
| Background | `#2A2028 → #3D2018` gradient + henna pattern | `#F0EDE6 → #E8F0E8` gradient + linen weave |
| Border | Gold Leaf `#F0D480`, 2px | Sage Green `#7B9E7B`, 2px |
| Shadow | `0 8px 32px rgba(212,160,74,0.2)` | `0 8px 32px rgba(123,158,123,0.15)` |
| Blend name | Playfair Display Bold Italic, `#F0D480` | Inter Bold, `#4A6B4A` |
| Badge | "EASTERN" — gold foil | "WESTERN" — sage |
| Strength meter | Cinnabar Red `#8B2F3A` | Lavender Blue `#7B8FA1` |

### Interactions
- **Swipe left** on Eastern card → more Eastern blends
- **Swipe right** on Western card → more Western blends
- **Tap any card** → expand to full blend detail screen
- **"Mix Opposite"** button → creates a fusion blend combining both traditions
- **Pinch gesture** → comparison overlay with side-by-side scent pyramids

### Theme Toggle (Profile Settings)
- **"Let AI decide"** — auto-assigns theme based on quiz data (default)
- **"Eastern"** — prefer Eastern visuals and recommendations
- **"Western"** — prefer Western visuals and recommendations
- **"Show both"** — dual-blend dashboard mode

### Quiz Data Model Update (for AI/ML Engineer)

The quiz response should now include a `scent_tradition` field:

```json
{
  "profile": {
    "traits": ["traditional", "mysterious", "warm"],
    "mood": "contemplative",
    "persona": "The Thoughtful Dreamer",
    "scent_tradition": "eastern",    // "eastern" | "western" | "balanced"
    "scores": {
      "eastern": 0.78,
      "western": 0.22
    }
  }
}
```

---

*Scentient App UI/UX Spec v1.1 — For Mobile App Engineer & AI/ML Engineer reference*
