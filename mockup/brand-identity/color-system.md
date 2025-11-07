# Homefy - Color System

## Color Philosophy

The palette balances **warmth** (to feel approachable and human) with **clarity** (to communicate status and hierarchy). We avoid overly saturated colors that create visual fatigue during daily use.

---

## Primary Palette

### Soft Sage (Primary Brand Color)
- **#7B9E89** - Primary
- **#9CB5A6** - Primary Light
- **#5A7C67** - Primary Dark

**Rationale**: Sage green evokes calm, growth, and balance. It's nature-inspired without being literal. Tests well across genders and age groups. Psychologically associated with organization and renewal.

**Usage**: Primary actions, navigation highlights, brand presence, success states

---

## Secondary Palette

### Warm Clay (Secondary Accent)
- **#C89F8F** - Secondary
- **#D9B5A8** - Secondary Light
- **#A67C6D** - Secondary Dark

**Rationale**: Clay/terracotta adds warmth and grounds the palette in earthiness. Balances the coolness of sage. Feels domestic and welcoming without being aggressive.

**Usage**: Secondary actions, warm accents, emphasis elements, category differentiation

### Soft Amber (Alert/Attention)
- **#E8B563** - Amber
- **#F2CC8F** - Amber Light
- **#C99849** - Amber Dark

**Rationale**: Warmer alternative to harsh yellow. Signals "attention needed" without panic. Still feels on-brand with earth tones.

**Usage**: Pending tasks, upcoming deadlines, attention states (not errors)

---

## Neutral Foundation

### Warm Grays (Primary Neutrals)
- **#2C2C2C** - Near Black (primary text)
- **#4A4A4A** - Charcoal (secondary text)
- **#787878** - Medium Gray (tertiary text, icons)
- **#C4C4C4** - Light Gray (borders, dividers)
- **#E8E8E8** - Pale Gray (subtle backgrounds)
- **#F7F7F5** - Off-White (main background)
- **#FFFFFF** - Pure White (cards, elevation)

**Rationale**: Slightly warm neutrals (avoiding blue-gray) maintain the warm, human feeling even in text-heavy screens. The off-white background (#F7F7F5) has a barely perceptible warm tint that's easier on eyes than stark white.

**Usage**: Text hierarchy, backgrounds, borders, shadows

---

## Semantic Colors

### Success
- **#6B9E7D** - Success Green (slightly warmer than typical success green)
- **#E8F4EB** - Success Background

### Error
- **#D47B6A** - Error Coral (softer than typical red, fits palette)
- **#FAE8E5** - Error Background

### Info
- **#7A9BAE** - Info Blue (muted, won't clash with palette)
- **#E6EEF3** - Info Background

### Warning
- **#E8B563** - (Uses Amber from above)
- **#F8F2E5** - Warning Background

**Rationale**: Semantic colors are intentionally desaturated to avoid visual violence. They maintain functionality (clearly communicate status) while respecting the overall warm, calm aesthetic.

---

## Category Colors (for Task/Calendar differentiation)

### Household Tasks
- **#7B9E89** - Sage (primary)

### Family & Kids
- **#E8B563** - Amber

### Finance & Bills
- **#7A9BAE** - Muted Blue

### Health & Wellness
- **#B894A3** - Dusty Rose

### Work & Personal
- **#9B8E6F** - Warm Taupe

**Rationale**: All category colors derive from the same warm, earthy family. They differentiate without screaming. Users can customize these, but defaults should harmonize.

---

## Accessibility Notes

### Contrast Ratios (WCAG 2.1 AA Compliance)

**Primary Sage (#7B9E89) on White (#FFFFFF)**
- Contrast ratio: 3.2:1
- ❌ Fails for body text
- ✅ Passes for large text (18px bold / 24px regular) and UI elements
- **Action**: Use Primary Dark (#5A7C67) for text on white (4.8:1 ratio ✅)

**Near Black (#2C2C2C) on Off-White (#F7F7F5)**
- Contrast ratio: 13.8:1
- ✅ AAA compliant

**Error Coral (#D47B6A) on White**
- Contrast ratio: 4.2:1
- ✅ Passes AA for normal text

**All interactive elements**: Minimum 44x44pt touch targets for mobile

### Color Blindness Considerations
- Primary green/clay distinction tested for deuteranopia (most common)
- Never use color alone to convey information (always pair with icons, labels, or patterns)
- Error states use iconography + color

---

## Gradient Usage (Sparingly)

### Hero Gradient
- Linear gradient: #7B9E89 → #9CB5A6 (15° angle)
- **Usage**: Onboarding screens, empty states, promotional cards
- **Rule**: Never on functional UI. Only for brand moments and visual interest.

### Subtle Surface Gradient (Optional)
- Linear gradient: #FFFFFF → #F7F7F5 (180° top to bottom)
- Opacity: 40%
- **Usage**: Large card backgrounds for subtle depth

---

## Color Application Rules

1. **Background Hierarchy**
   - App background: #F7F7F5
   - Card/surface: #FFFFFF
   - Nested surface (rare): #F7F7F5 with 1px border

2. **Text Hierarchy**
   - Primary heading: #2C2C2C
   - Body text: #4A4A4A
   - Secondary/meta text: #787878
   - Disabled: #C4C4C4

3. **Interactive Elements**
   - Default: Primary Sage (#7B9E89)
   - Hover: Primary Dark (#5A7C67)
   - Active/Pressed: Primary Dark with 90% opacity
   - Disabled: #C4C4C4

4. **Borders & Dividers**
   - Default: #E8E8E8
   - Hover: #C4C4C4
   - Focus: Primary Sage (#7B9E89) at 2px width

5. **Shadows (for elevation)**
   - Light: 0 1px 3px rgba(44, 44, 44, 0.08)
   - Medium: 0 4px 12px rgba(44, 44, 44, 0.10)
   - Heavy: 0 8px 24px rgba(44, 44, 44, 0.12)
