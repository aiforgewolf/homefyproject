# Homefy - Visual Design System

## Spacing System

Consistent spacing creates visual rhythm and reduces decision fatigue. We use an 8-point grid system with common multipliers.

### Base Unit: 8px

**Scale**:
- **4px** (0.25rem) - Minimal spacing, tight grouping
- **8px** (0.5rem) - Default spacing between related elements
- **12px** (0.75rem) - Small breathing room
- **16px** (1rem) - Standard spacing (most common)
- **24px** (1.5rem) - Section spacing
- **32px** (2rem) - Large section breaks
- **48px** (3rem) - Major section separation
- **64px** (4rem) - Page-level spacing (rare)

**Usage Guidelines**:
- **Within components**: 8px, 12px
- **Between components**: 16px, 24px
- **Between sections**: 32px, 48px
- **Page margins**: 16px (mobile), 24px (tablet), 32px (desktop)

### Responsive Spacing

Mobile scales down 0.75× for compact layouts:
- 32px → 24px
- 48px → 32px
- 64px → 48px

---

## Corner Radius

Rounded corners soften the interface and align with the warm minimalism direction.

### Scale:
- **4px** - Small elements (tags, badges)
- **8px** - Default (buttons, inputs, small cards)
- **12px** - Medium cards, modals
- **16px** - Large cards, containers
- **24px** - Extra-large surfaces (rare, special contexts)
- **9999px** - Pill shapes (full rounding)

**Rule**: Larger surfaces get larger radii. Never use sharp corners unless intentionally creating contrast (e.g., divider lines).

---

## Elevation & Shadows

Shadows create hierarchy and depth. Use sparingly—flat is default, elevation indicates importance or interactivity.

### Shadow Levels:

**Level 0 - Flat** (no shadow)
- Usage: Default state, background elements
- Example: Page background, flush cards

**Level 1 - Subtle Lift**
```css
box-shadow: 0 1px 3px rgba(44, 44, 44, 0.08);
```
- Usage: Cards at rest, hover states on flat elements
- Example: Task cards, calendar day cells on hover

**Level 2 - Clear Elevation**
```css
box-shadow: 0 4px 12px rgba(44, 44, 44, 0.10);
```
- Usage: Dropdowns, popovers, interactive cards
- Example: Date picker, notification dropdown, primary buttons on hover

**Level 3 - Maximum Depth**
```css
box-shadow: 0 8px 24px rgba(44, 44, 44, 0.12);
```
- Usage: Modals, overlays, critical UI
- Example: Full-screen modal, confirmation dialogs

**Colored Shadow (Special)**
```css
box-shadow: 0 4px 16px rgba(123, 158, 137, 0.20);
```
- Usage: Primary action buttons (uses Primary Sage tint)
- Rationale: Subtle brand color in shadow creates cohesion without being obvious

### Elevation Rules:
1. **Never stack shadows**: Only one elevated element per visual region
2. **Animate shadow on interaction**: Buttons lift on hover (Level 0 → Level 2)
3. **Use backdrop**: Modals at Level 3 should have semi-transparent backdrop
4. **Respect dark mode**: Shadows less effective on dark backgrounds—use borders or brightness instead

---

## Borders & Dividers

### Border Widths:
- **1px** - Default (most dividers, card outlines)
- **2px** - Emphasis (focus states, selected items)
- **4px** - Heavy (rare, used for accent bars on cards)

### Border Colors:
- **Default**: #E8E8E8 (Light Gray)
- **Hover**: #C4C4C4 (Medium-Light Gray)
- **Focus/Active**: #7B9E89 (Primary Sage)
- **Error**: #D47B6A (Error Coral)

### Divider Styles:

**Subtle Divider** (most common)
```css
border-bottom: 1px solid #E8E8E8;
```

**Section Divider** (heavier)
```css
border-bottom: 1px solid #C4C4C4;
```

**Accent Bar** (decorative)
```css
border-left: 4px solid #7B9E89;
padding-left: 12px;
```
- Usage: Important callouts, category indicators on cards

---

## Iconography

### Style: Rounded Line Icons

**Characteristics**:
- **Stroke-based**: 2px stroke weight (consistent with warm, friendly aesthetic)
- **Rounded caps**: `stroke-linecap: round; stroke-linejoin: round;`
- **24×24px artboard**: Icons designed on 24px grid, 2px padding
- **Geometric simplicity**: Minimal detail, clear at small sizes
- **Consistency**: All icons same stroke weight, same level of detail

**Rationale**: Rounded line icons feel modern and approachable. Filled icons can feel heavy; outlined icons with rounded caps maintain lightness while improving clarity.

### Icon Library Recommendations:

**Option 1: Lucide Icons** (Preferred)
- Comprehensive, open-source, actively maintained
- Consistent 24px design system
- Rounded stroke style matches brand
- https://lucide.dev

**Option 2: Phosphor Icons**
- Excellent rounded variant
- Slightly more playful than Lucide
- https://phosphoricons.com

**Custom Icons**: When creating custom icons (categories, unique features):
- Match stroke weight (2px)
- Use 24×24px artboard with 2px padding
- Round all line caps and joins
- Test at 16px and 20px sizes for clarity

### Icon Sizes:
- **16px** - Inline with text, small buttons
- **20px** - Standard UI icons
- **24px** - Large touch targets, navigation
- **32px** - Feature icons, empty states
- **48px+** - Hero/illustration contexts

### Icon Colors:
- **Default**: #787878 (Medium Gray)
- **Active/Selected**: #5A7C67 (Primary Dark)
- **Disabled**: #C4C4C4 (Light Gray)
- **On colored backgrounds**: White (#FFFFFF)

---

## Buttons

### Button Hierarchy:

**Primary Button** (main action)
```
Background: #7B9E89 (Primary Sage)
Text: #FFFFFF (White)
Border: none
Padding: 12px 24px
Border radius: 8px
Font: Inter Semi-Bold (600), 16px
Shadow: 0 1px 3px rgba(44, 44, 44, 0.08)

Hover:
  Background: #5A7C67 (Primary Dark)
  Shadow: 0 4px 12px rgba(123, 158, 137, 0.20)
  Transform: translateY(-1px)

Active/Pressed:
  Background: #5A7C67
  Opacity: 0.9
  Shadow: 0 1px 2px rgba(44, 44, 44, 0.12)
  Transform: translateY(0)
```

**Secondary Button** (alternative action)
```
Background: transparent
Text: #5A7C67 (Primary Dark)
Border: 2px solid #7B9E89
Padding: 10px 22px (adjusted for border)
Border radius: 8px
Font: Inter Semi-Bold (600), 16px

Hover:
  Background: #F7F7F5 (Off-White)
  Border: 2px solid #5A7C67

Active:
  Background: #E8E8E8
```

**Tertiary/Ghost Button** (low-emphasis action)
```
Background: transparent
Text: #5A7C67 (Primary Dark)
Border: none
Padding: 12px 16px
Border radius: 8px
Font: Inter Medium (500), 16px

Hover:
  Background: #F7F7F5
  Text: #5A7C67

Active:
  Background: #E8E8E8
```

**Destructive Button** (dangerous action)
```
Background: #D47B6A (Error Coral)
Text: #FFFFFF
Border: none
Padding: 12px 24px
Border radius: 8px
Font: Inter Semi-Bold (600), 16px

Hover:
  Background: #C06859 (darker coral)
  Shadow: 0 4px 12px rgba(212, 123, 106, 0.20)
```

### Button Sizes:

**Large** (mobile primary actions)
- Height: 48px
- Padding: 12px 24px
- Font: 16px

**Medium** (default)
- Height: 40px
- Padding: 10px 20px
- Font: 15px

**Small** (compact UI)
- Height: 32px
- Padding: 6px 16px
- Font: 14px

### Icon Buttons:
- **Size**: 40×40px (default), 48×48px (large), 32×32px (small)
- **Icon**: Centered, 20px (default size)
- **Background**: Ghost style (transparent → hover fill)
- **Hover**: Background #F7F7F5

---

## Form Inputs

### Text Input (Default)
```
Background: #FFFFFF
Border: 1px solid #E8E8E8
Border radius: 8px
Padding: 12px 16px
Height: 44px
Font: Inter Regular (400), 16px
Color: #2C2C2C

Placeholder:
  Color: #C4C4C4
  Font: Inter Regular (400), 16px

Focus:
  Border: 2px solid #7B9E89
  Outline: none
  Box-shadow: 0 0 0 3px rgba(123, 158, 137, 0.10)

Error:
  Border: 2px solid #D47B6A
  Box-shadow: 0 0 0 3px rgba(212, 123, 106, 0.10)

Disabled:
  Background: #F7F7F5
  Border: 1px solid #E8E8E8
  Color: #C4C4C4
  Cursor: not-allowed
```

### Label
```
Font: Inter Medium (500), 13px
Color: #4A4A4A
Letter-spacing: 0.01em
Margin-bottom: 6px
```

### Helper Text / Error Message
```
Font: Inter Regular (400), 13px
Color: #787878 (helper) / #D47B6A (error)
Margin-top: 6px
```

### Checkbox / Radio
- **Size**: 20×20px
- **Border**: 2px solid #C4C4C4
- **Border radius**: 4px (checkbox) / 50% (radio)
- **Checked**:
  - Background: #7B9E89
  - Border: #7B9E89
  - Checkmark: White, 14px icon
- **Focus**: 3px rgba(123, 158, 137, 0.10) outline

### Toggle Switch
```
Width: 44px
Height: 24px
Background (off): #C4C4C4
Background (on): #7B9E89
Border radius: 12px (pill)
Knob: 18px circle, white, 3px margin
Transition: 0.2s ease
```

---

## Cards

### Standard Card
```
Background: #FFFFFF
Border: 1px solid #E8E8E8
Border radius: 12px
Padding: 20px
Shadow: none (default)
Shadow (hover): 0 4px 12px rgba(44, 44, 44, 0.10)
Transition: all 0.2s ease
```

### Interactive Card (clickable)
```
Cursor: pointer

Hover:
  Transform: translateY(-2px)
  Shadow: 0 4px 12px rgba(44, 44, 44, 0.10)

Active:
  Transform: translateY(0)
  Shadow: 0 1px 3px rgba(44, 44, 44, 0.08)
```

### Card with Accent
```
Border-left: 4px solid [category-color]
Padding-left: 16px (adjusted for accent)
```

---

## Layout Grid

### Breakpoints:
- **Mobile**: <768px
- **Tablet**: 768px - 1024px
- **Desktop**: >1024px
- **Large Desktop**: >1440px

### Container Max-widths:
- **Mobile**: 100% (16px margins)
- **Tablet**: 720px
- **Desktop**: 1140px
- **Large Desktop**: 1320px

### Grid Columns:
- **Mobile**: 4 columns
- **Tablet**: 8 columns
- **Desktop**: 12 columns

**Gutter**: 16px (mobile/tablet), 24px (desktop)

---

## Animation & Transitions

### Timing:
- **Fast** (0.15s) - Small UI changes (hover states, tooltips)
- **Default** (0.2s - 0.3s) - Most transitions (button presses, card movements)
- **Slow** (0.4s - 0.5s) - Page transitions, large movements

### Easing:
- **ease-out** - Elements entering/appearing (starts fast, slows down)
- **ease-in** - Elements exiting/disappearing (starts slow, speeds up)
- **ease-in-out** - Hover states, reversible interactions

### Common Transitions:
```css
/* Button hover */
transition: all 0.2s ease-out;

/* Card lift */
transition: transform 0.2s ease-out, box-shadow 0.2s ease-out;

/* Modal fade in */
animation: fadeIn 0.3s ease-out;

/* Slide drawer */
transition: transform 0.3s ease-out;
```

### Animation Principles:
1. **Purpose over decoration**: Animate to communicate state change, not for spectacle
2. **Consistent duration**: Similar actions should have similar timing
3. **Respect prefers-reduced-motion**: Disable non-essential animations for accessibility
4. **Performance**: Use transform and opacity (GPU-accelerated), avoid animating width/height

---

## Empty States & Illustrations

### Style: Minimalist Line Illustrations

**Characteristics**:
- Simple geometric shapes
- Same stroke style as icons (2px, rounded)
- Limited color (Primary Sage + Warm Clay accents)
- Clean, uncluttered composition

**Usage**:
- Empty task list: Simple clipboard or checkmark illustration
- No calendar events: Calendar icon with gentle smile or peaceful element
- No budget data: Piggy bank or minimal coin stack

**Tone**: Friendly but not childish. Reassuring, not alarming.

**Size**:
- Mobile: 120-160px
- Desktop: 200-240px

### Empty State Text:
```
Heading: Inter Semi-Bold, 22px, #2C2C2C
Body: Inter Regular, 16px, #787878
Action: Primary button below
Spacing: 24px between illustration and heading
```

---

## Mobile-Specific Considerations

### Touch Targets:
- **Minimum**: 44×44px (Apple) / 48×48px (Material)
- **Preferred**: 48×48px for all interactive elements

### Bottom Navigation:
- **Height**: 56px (excluding safe area)
- **Icons**: 24px
- **Labels**: 11px (optional, shows on active)

### Swipe Gestures:
- **Swipe threshold**: 60px movement before trigger
- **Swipe actions**: Reveal actions (archive, delete) with color coding
  - Delete: Error Coral background
  - Complete: Success Green background
  - Archive: Medium Gray background

### Safe Areas (iOS):
- **Top**: Account for status bar + notch (44px - 59px)
- **Bottom**: Account for home indicator (34px)

---

## Accessibility Standards

### WCAG 2.1 Level AA Compliance:

1. **Color Contrast**: All text meets 4.5:1 (normal) or 3:1 (large text)
2. **Focus Indicators**: 3px outline with sufficient contrast
3. **Touch Targets**: Minimum 44×44px
4. **Text Resizing**: Layout accommodates 200% zoom
5. **Color Independence**: Never rely on color alone (use icons, labels, patterns)

### Focus States:
```css
outline: 2px solid #7B9E89;
outline-offset: 2px;
border-radius: 8px;
```

### Screen Reader Considerations:
- All interactive elements have descriptive labels
- Icon-only buttons have aria-label
- Form inputs have associated labels (visible or aria-label)
- Loading states announce "Loading..." to screen readers

---

## Design System Governance

### When to Extend the System:
Only add new patterns when:
1. Existing patterns genuinely don't solve the problem
2. The new pattern will be reused 3+ times
3. It doesn't conflict with established patterns

### When to Break the Rules:
Rules can bend for:
1. Unique onboarding/marketing moments
2. Seasonal/promotional contexts (with brand team approval)
3. Accessibility improvements (always break rules for better access)

**Process**: Document exceptions and rationale. Review quarterly.
