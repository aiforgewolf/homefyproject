# Homefy - Logo System

## Logo Concept

The Homefy logo balances geometric clarity with organic warmth—a visual representation of organized home life.

---

## Primary Logo: The "Home Hub" Mark

### Concept Description
A stylized house form created from overlapping rounded rectangles, suggesting:
- **Multiple layers**: The complexity of home life (tasks, schedules, people)
- **Organization**: Geometric structure brings order
- **Connection**: Overlapping shapes represent coordination
- **Warmth**: Rounded corners soften the geometry

### Visual Construction

```
    ┌─────────────┐
    │             │  ← Roof element (rounded rectangle)
    │   ┌─────────│───────┐
    │   │         │       │  ← Overlapping layers
    └───│─────────┘       │
        │                 │
        └─────────────────┘
```

**Technical Specifications**:
- **Base shape**: Three rounded rectangles
- **Corner radius**: 12px (at 80px height)
- **Proportions**:
  - Width: 64px
  - Height: 80px
  - Golden ratio influence (1.25:1)
- **Overlap**: 40% on horizontal, 30% on vertical
- **Stroke**: None (solid fill)

### Color Variations

**Primary (Full Color)**
- Fill: Primary Sage (#7B9E89)
- Usage: Main app icon, primary brand contexts

**Secondary (Warm Variant)**
- Fill: Warm Clay (#C89F8F)
- Usage: Alternative contexts, seasonal variations

**Monochrome Dark**
- Fill: Near Black (#2C2C2C)
- Usage: Print, single-color applications

**Monochrome Light**
- Fill: White (#FFFFFF)
- Usage: Dark backgrounds, reversed applications

**Gradient (Special)**
- Fill: Linear gradient #7B9E89 → #C89F8F (45° angle)
- Usage: Marketing materials, app store presence (sparingly)

---

## Wordmark: "Homefy"

### Typography
- **Typeface**: Inter Bold (700)
- **Customization**: Custom 'y' with slightly extended descender for personality
- **Sizing**:
  - Logotype height: 32px (at standard lock-up)
  - Tracking: -0.02em (tighter than default for cohesion)

### Case Treatment
- **Primary**: Sentence case - "Homefy"
  - **Rationale**: Approachable, modern, not shouty
- **Alternative**: All lowercase - "homefy"
  - **Usage**: Casual contexts, social media handles
- **Never**: All caps or "HomeFy" (camelCase feels tech-startup dated)

---

## Logo Lock-ups

### Horizontal Lock-up (Primary)
```
[ICON] Homefy
 ↑       ↑
 80px    32px height

 Spacing: 16px between icon and wordmark
 Total width: ~240px
 Alignment: Centered vertically
```

**Usage**: Desktop header, email signatures, wide formats

### Vertical Lock-up (Secondary)
```
   [ICON]
    80px

   Homefy
    32px

 Spacing: 12px between icon and wordmark
 Alignment: Centered horizontally
```

**Usage**: Mobile splash screen, square formats, app loading

### Icon Only (Tertiary)
```
[ICON]
 80x80px
```

**Usage**: App icon, favicon, social media avatar, navigation when space-constrained

---

## Clear Space & Minimum Sizes

### Clear Space
- **Minimum clear space**: Equal to the height of one 'rounded rectangle' element (≈26px at standard size)
- **Rule**: No other graphic elements, text, or edges within this boundary
- **Measurement**: Use the 'o' in "Homefy" as the clear space unit

```
         [clear space]
[clear]   [LOGO HERE]   [clear]
         [clear space]
```

### Minimum Sizes

**Digital Applications**:
- Horizontal lock-up: 120px wide minimum
- Vertical lock-up: 100px wide minimum
- Icon only: 32px × 32px minimum (favicon: 16px acceptable with simplified version)

**Print Applications**:
- Horizontal lock-up: 1.5 inches wide minimum
- Vertical lock-up: 1.25 inches wide minimum
- Icon only: 0.5 inches minimum

**Rationale**: Below these sizes, the overlapping details become muddy. At sub-minimum sizes, use icon-only simplified version.

---

## Logo Variants for Different Contexts

### App Icon (iOS/Android)
- **Size**: 1024×1024px (export to required sizes)
- **Treatment**: Icon only on solid background
- **Background**: Primary Sage (#7B9E89) OR gradient version
- **Icon color**: White (#FFFFFF) with subtle shadow for depth
- **Padding**: 20% margin on all sides (rounded rectangle extends to ~80% of canvas)
- **Safe zone**: Keep critical details within center 60% for system masks

### Favicon
- **16×16px**: Ultra-simplified version (single rounded square with roof suggestion)
- **32×32px**: Simplified icon (reduce overlap complexity)
- **SVG**: Full detail for modern browsers

### Social Media
- **Profile Image**: Icon only, centered, Primary Sage background
- **Cover Image**: Horizontal lock-up, left-aligned, on Off-White (#F7F7F5)

---

## Usage Guidelines (Do's and Don'ts)

### ✅ DO:
- Use approved color variations only
- Maintain aspect ratio when scaling
- Provide adequate clear space
- Use vector formats (SVG, PDF) when possible
- Place on solid, uncluttered backgrounds
- Ensure sufficient contrast with background

### ❌ DON'T:
- Rotate or skew the logo
- Add effects (drop shadows, glows, bevels)
- Outline or stroke the logo
- Use unapproved colors
- Place on busy photography without backdrop
- Stretch or distort proportions
- Rearrange elements in lock-ups
- Use low-resolution raster files when vector available
- Add extra text/elements to logo lock-up

---

## Incorrect Usage Examples

**Don't rotate**:
```
    /[LOGO]/  ← ❌ No diagonal placement
```

**Don't distort**:
```
[LOGO stretched wide]  ← ❌ Maintain aspect ratio
```

**Don't overcomplicate**:
```
[LOGO] with shadow/glow/gradient background  ← ❌ Keep it clean
```

**Don't use wrong colors**:
```
[LOGO in bright red or random colors]  ← ❌ Approved palette only
```

**Don't place on busy backgrounds**:
```
[LOGO on complex photo without backdrop]  ← ❌ Ensure visibility
```

---

## File Naming Convention

```
homefy-logo-[variant]-[color]-[size].[extension]

Examples:
- homefy-logo-horizontal-sage-standard.svg
- homefy-logo-icon-white-1024px.png
- homefy-logo-vertical-monochrome-dark.pdf
```

---

## Asset Delivery Checklist

### Vector Files (for production)
- [ ] SVG (optimized, no unnecessary groups)
- [ ] PDF (editable, preserved layers)
- [ ] AI/Sketch source files (if applicable)

### Raster Files (for digital use)
- [ ] PNG (transparent background, @1x, @2x, @3x)
- [ ] JPG (white background, for email/web where transparency not needed)
- [ ] ICO (favicon set: 16px, 32px, 48px)

### App-Specific
- [ ] iOS app icon set (all required sizes)
- [ ] Android adaptive icon (foreground + background layers)

### Sizes to Export
- 1024px (app store)
- 512px (high-res web)
- 256px (standard web)
- 128px, 64px, 32px (UI elements)
- 16px (favicon)

---

## Logo Animation (Optional Enhancement)

For app loading/onboarding:

**Concept**: "Layers settling into place"
1. Three rounded rectangles enter from different directions
2. Settle into overlapping position (0.4s elastic ease)
3. Wordmark fades in below (0.2s delay)
4. Total duration: 0.8s

**Rationale**: Reinforces brand metaphor of coordination and organization. Should feel satisfying, not distracting.

**Implementation**: CSS animation or Lottie JSON for cross-platform.

---

## Brand Mark Evolution Notes

This logo system is designed for longevity but can evolve:
- **Maintain**: Core geometric structure, rounded corners, overlapping concept
- **Flexible**: Color palette can expand/shift, proportions can refine
- **Test**: Before major changes, A/B test recognition among existing users

The mark should feel familiar even if it evolves. Think evolution, not revolution.
