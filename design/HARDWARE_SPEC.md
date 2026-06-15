# Scentient Studio — Hardware Design Specification

> *The connected fragrance mixer: where AI meets perfumery.*

---

## 1. Overview

The Scentient Studio is a countertop fragrance mixing device that receives custom blend recipes from the Scentient app and mixes them from proprietary scent cartridges on demand.

**Dimensions**: ~4" W × 8" H × 4" D (100mm × 200mm × 100mm)  
**Weight**: ~1.5 lbs (680g)  
**Power**: USB-C PD (20W) + Wireless charging base  
**Connectivity**: BLE 5.0 + WiFi (2.4/5GHz)  
**Capacity**: 4 cartridge slots (mix up to 6 notes per blend)

---

## 2. Physical Design

### Form Factor
- **Shape**: Capsule / elongated ellipsoid — evocative of both a perfume bottle and a futuristic diffuser
- **Orientation**: Vertical, sits on a weighted circular base
- **Proportions**: 1:2 width-to-height ratio — elegant, not bulky

### Materials

| Component | Material | Finish | Color |
|-----------|----------|--------|-------|
| Body shell | Aluminum + polycarbonate composite | Matte sandblasted | Deep Amethyst (#2D1B3D) |
| Accent ring | Brushed stainless steel | Brushed, anodized | Rose Gold (#E8B4A2) |
| Mixing chamber | Borosilicate glass | Clear, high-gloss | Transparent |
| Display bezel | Glass | 2.5D curved | Black with anti-reflective |
| Base | Zinc alloy | Weighted, rubberized bottom | Midnight (#0F0A1A) |
| Cartridge slot | Delrin (acetal) | Matte | Charcoal |

### Colorways
1. **Signature**: Amethyst body + Rose Gold accents (flagship)
2. **Noir**: Midnight body + Warm Amber accents
3. **Pearl**: Cream body + Rose Gold accents (limited edition)

### Surface Details
- **Body**: Slightly curved, seamless with no visible screws or seams
- **Vents**: Hidden linear micro-vents on back panel for thermal management
- **Logo**: Laser-etched Alchemist Mark on the back, subtly visible in certain light
- **Branding**: "SCENTIENT" engraved on the underside of the base in sans-serif caps

### Weighted Base
- **Material**: Zinc alloy core with rubberized silicone outer ring
- **Diameter**: 5" (slightly wider than body for stability)
- **Bottom**: Branded with Scentient wordmark, regulatory markings
- **LED ring**: Thin 270° amber LED strip around the base edge — pulses during mixing

---

## 3. Display

### OLED Panel
- **Type**: 1.6" circular AMOLED
- **Resolution**: 360 × 360 px
- **Brightness**: 600 nits max
- **Always-on**: Low-power mode shows time, blend name, or status icon

### Display States

| State | Visual | Behavior |
|-------|--------|----------|
| Idle | Current blend name + time | Subtle ambient pulse |
| Connecting | Bluetooth pulsing icon | Pairs with app |
| Ready to mix | "Ready" + cartridge status icons | Tap to confirm |
| Mixing | Animated swirling particle ring | Full animation, ~30-60s |
| Complete | "Your blend is ready ✦" | Glow fades after 30s |
| Low cartridge | Amber warning triangle + cartridge name | Persistent until replaced |
| Error | Red indicator + error code | Requires app interaction |

---

## 4. Mixing Mechanism

### Cartridge System
- **Type**: Proprietary sealed cartridges, color-coded by scent family
- **Capacity**: 4 cartridge slots, loaded from the top under a magnetic cap
- **Cartridge volume**: 10ml each (~30 blends per cartridge at 0.3ml per blend)
- **Recognition**: NFC tag in each cartridge — auto-detects scent type, batch, and remaining volume

### Cartridge Color Coding
| Scent Family | Cartridge Color | Examples |
|-------------|----------------|----------|
| WOOD | Warm brown/cedar | Sandalwood, Cedar, Vetiver, Patchouli |
| FLORAL | Soft rose/pink | Rose, Jasmine, Lavender, Violet |
| SPICE | Deep red/amber | Saffron, Cinnamon, Cardamom, Clove |
| CITRUS | Bright orange/yellow | Bergamot, Grapefruit, Lemon, Mandarin |
| FRESH | Pale green/teal | Sea salt, Mint, Eucalyptus, Ozone |
| GOURMAND | Warm beige/cream | Vanilla, Tonka, Cocoa, Coffee |

### Mixing Process
1. **Recipe received** from app via BLE/WiFi
2. **Validation**: Device checks cartridge availability and volume
3. **Precision pump**: Each cartridge has a micro-peristaltic pump
4. **Mixing chamber**: Glass chamber fills with calculated micro-doses (0.1-0.5ml per note)
5. **Agitation**: Gentle ultrasonic vibration for 15s ensures even blend
6. **Dispense**: Open-bottom chamber releases into a standard 5ml or 10ml fragrance atomizer (user-provided or Scentient-branded bottle)
7. **Clean cycle**: 2ml ethanol flush to prevent cross-contamination

### Precision Specs
- **Dosing accuracy**: ±0.01ml per pump
- **Mix time**: 30-60 seconds depending on blend complexity
- **Max notes per blend**: 6 (from up to 4 cartridges)
- **Blend volume per session**: 2-5ml (adjustable in app)

---

## 5. Connectivity & Indicators

### Front Panel
- **OLED display**: Primary interaction surface
- **Capacitive touch**: Single tap to wake/display info; double-tap to remix last blend
- **LED ring**: Base-edge amber ring for ambient status

### Back Panel
- **USB-C**: Power delivery (20W PD input)
- **Reset pinhole**: Paperclip reset to factory defaults
- **Ventilation**: Micro-perforated vertical grille

### LED Color Codes
| Color | Meaning |
|-------|---------|
| Amber (steady) | Powered, idle, ready |
| Amber (pulse) | Mixing in progress |
| Rose Gold (breathe) | Bluetooth pairing mode |
| Green (pulse) | Connected to WiFi |
| White (flash) | Firmware update in progress |
| Red (pulse) | Error / cartridge empty |
| Off | Sleep / powered down |

---

## 6. User Experience Flow

### First-Time Setup
1. Unbox Scentient Studio → remove tape from cartridge slots
2. Place on flat surface → plug in USB-C power
3. Download Scentient app → create account
4. App detects device via BLE → "Scentient Studio found"
5. Pair → confirm with code shown on OLED
6. Insert cartridges → NFC auto-detects
7. Complete personality quiz in app
8. Tap "Mix Now" → first blend in ~45 seconds
9. 👃 Enjoy

### Daily Use
1. Walk near Studio → BLE auto-connects
2. Tap device or open app → see current blend
3. "Mix Now" → same blend or remix
4. Cartridge low → app notification + device warning
5. Reorder cartridges via app → delivered in hexagonal packaging tubes

---

## 7. Packaging & Unboxing

### Box Contents
1. Scentient Studio mixer
2. USB-C cable (braided, cream/amber)
3. 20W USB-C power adapter
4. 4 starter cartridges (1 each: WOOD, FLORAL, SPICE, CITRUS)
5. Welcome card with QR code to download app
6. Quick-start guide (folded, cream paper, rose gold ink)
7. Scentient-branded 10ml glass atomizer bottle

### Box Design
- **Outer**: Matte black rigid box with rose gold foil "SCENTIENT" wordmark
- **Inner**: Two-piece tray in cream paper pulp with gold flecks
- **Unboxing**: Layered reveal — welcome card → device → cartridges → accessories
- **Sustainability**: Box is 100% recyclable, inserts are recycled paper pulp

---

## 8. Technical Specs Summary

| Attribute | Specification |
|-----------|---------------|
| Dimensions | 100 × 200 × 100 mm |
| Weight | 680g (1.5 lbs) |
| Material | Aluminum + polycarbonate, borosilicate glass |
| Display | 1.6" circular AMOLED, 360×360 |
| Connectivity | BLE 5.0, WiFi 802.11 b/g/n |
| Power | USB-C PD 20W, wireless charging compatible |
| Cartridge slots | 4 (NFC-identified) |
| Cartridge volume | 10ml each |
| Dosing accuracy | ±0.01ml |
| Mix chamber | 5ml borosilicate glass |
| Mix time | 30-60s |
| Noise level | <35 dB during mix |
| Firmware | OTA update capable |
| Colors | Amethyst + Rose Gold (signature) |

---

*Scentient Studio Hardware Design v1.0 — For AI/ML & Backend Engineer reference*