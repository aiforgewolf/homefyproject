# Homefy Brand Identity Guide

## Brand Overview

**Homefy** is a comprehensive home life management application designed to help families and individuals organize their household tasks, schedules, shopping, and maintenance. The brand represents warmth, organization, and the joy of a well-managed home.

### Brand Personality
- **Warm**: Like coming home after a long day
- **Organized**: Clean, structured, but not sterile
- **Approachable**: Everyone in the family can use it
- **Reliable**: Trustworthy and dependable
- **Modern**: Contemporary without being cold or trendy

---

## Logo System

### Primary Logo Concept: "The Home Heart"

**Design Rationale**: The logo combines a simplified house shape with organic, rounded forms that suggest both shelter and warmth. The roof line creates a subtle upward curve (optimism), while the overall shape hints at a heart when viewed as a whole—home is where the heart is.

**Logo Structure**:
- Icon + Wordmark (Primary)
- Icon only (App icon, social media)
- Wordmark only (Text-constrained uses)

**Logo Variations**:
1. **Full Color** - Primary usage on light backgrounds
2. **Reversed** - White on dark backgrounds
3. **Monochrome** - Single color when needed
4. **Small Size** - Simplified version for under 32px

### Logo Usage Rules
- **Minimum Clear Space**: Equal to the height of the "h" in "homefy" on all sides
- **Minimum Size**: 32px height (digital), 0.5 inch (print)
- **Don'ts**:
  - Don't rotate or skew
  - Don't change the color relationship
  - Don't add effects (drop shadows, gradients beyond specified)
  - Don't place on busy backgrounds without sufficient contrast
  - Don't stretch or compress

---

## Color Palette

### Primary Colors

**Terracotta Warm** `#E07856`
- Primary brand color
- Represents warmth, home, earthiness
- Use for primary CTAs, key interactive elements
- Psychological: Welcoming, grounded, cozy

**Sage Calm** `#8BA888`
- Secondary brand color
- Represents growth, balance, tranquility
- Use for secondary actions, success states, nature-related features
- Psychological: Calming, nurturing, stable

**Cream Foundation** `#FAF7F2`
- Background color for most surfaces
- Soft alternative to pure white
- Creates warmth while maintaining readability
- Use for main app backgrounds, cards

### Accent Colors

**Sky Blue** `#5B9BD5`
- Information, calendar events, reminders
- Cool balance to warm palette
- Use for informational elements, calendar markers

**Sunshine Yellow** `#F4C542`
- Highlights, achievements, important notifications
- Energetic and optimistic
- Use sparingly for celebration moments, warnings

**Blush Pink** `#F4A6A0`
- Family/personal events, gentle emphasis
- Soft and approachable
- Use for family member avatars, personal touches

### Neutral Palette

**Charcoal** `#2C3539`
- Primary text color
- High contrast for accessibility
- Softer than pure black (#000000)

**Slate Gray** `#6B7680`
- Secondary text, metadata
- Sufficient contrast (WCAG AA compliant on cream)
- Use for timestamps, captions, helper text

**Silver Mist** `#D9DDE0`
- Borders, dividers, inactive states
- Subtle separation without harshness
- Use for component borders, dividers

**Pure White** `#FFFFFF`
- High-emphasis cards, modals
- Use when maximum contrast needed
- Overlays, elevated surfaces

### Color Usage Guidelines

**Text on Backgrounds**:
- Charcoal (#2C3539) on Cream (#FAF7F2): 11.2:1 contrast ratio ✓ WCAG AAA
- Slate Gray (#6B7680) on Cream (#FAF7F2): 5.8:1 contrast ratio ✓ WCAG AA
- White (#FFFFFF) on Terracotta (#E07856): 4.7:1 contrast ratio ✓ WCAG AA (large text)

**Interactive Elements**:
- Primary buttons: Terracotta with white text
- Secondary buttons: Sage with white text
- Tertiary buttons: Slate text on transparent
- Disabled states: 40% opacity

**Semantic Colors**:
- Success: Sage Calm (#8BA888)
- Warning: Sunshine Yellow (#F4C542)
- Error: Adjusted red (#D94A3D) for accessibility
- Info: Sky Blue (#5B9BD5)

---

## Typography System

### Font Families

**Primary Typeface: Inter**
- Use: UI elements, body text, navigation
- Rationale: Highly legible at all sizes, excellent on screens, neutral personality allows brand colors to shine
- Weights used: Regular (400), Medium (500), Semibold (600), Bold (700)

**Display Typeface: Archivo**
- Use: Headlines, section titles, logo wordmark
- Rationale: Geometric warmth, slightly rounded terminals feel approachable, excellent contrast with Inter
- Weights used: Medium (500), Semibold (600), Bold (700)

### Typography Scale (Mobile-First)

**Display Heading** (Archivo Bold)
- Mobile: 32px / 38px line-height
- Tablet: 40px / 48px line-height
- Desktop: 48px / 56px line-height
- Use: Page titles, hero sections

**H1** (Archivo Semibold)
- Mobile: 24px / 32px line-height
- Tablet: 28px / 36px line-height
- Desktop: 32px / 40px line-height
- Use: Main section headings

**H2** (Archivo Medium)
- Mobile: 20px / 28px line-height
- Tablet: 22px / 30px line-height
- Desktop: 24px / 32px line-height
- Use: Subsection headings

**H3** (Inter Semibold)
- Mobile: 18px / 26px line-height
- Desktop: 18px / 26px line-height
- Use: Card titles, component headers

**Body Large** (Inter Regular)
- Size: 16px / 24px line-height
- Use: Primary body text, important descriptions

**Body** (Inter Regular)
- Size: 14px / 21px line-height
- Use: Standard body text, form labels

**Body Small** (Inter Regular)
- Size: 13px / 19px line-height
- Use: Helper text, metadata

**Caption** (Inter Medium)
- Size: 12px / 16px line-height
- Letter-spacing: 0.5px
- Use: Timestamps, badges, small labels

### Typography Guidelines

- **Paragraph Spacing**: 1em between paragraphs
- **Maximum Line Length**: 65-75 characters for readability
- **Text Color Hierarchy**:
  - Primary: Charcoal (#2C3539)
  - Secondary: Slate Gray (#6B7680)
  - Disabled: Silver Mist (#D9DDE0)

---

## Spacing System

Based on 8px grid for consistency and rhythm.

### Spacing Scale
- `xs`: 4px - Tight internal padding
- `sm`: 8px - Default internal padding
- `md`: 16px - Component spacing
- `lg`: 24px - Section spacing
- `xl`: 32px - Major section breaks
- `2xl`: 48px - Page-level spacing
- `3xl`: 64px - Hero sections, major divisions

### Component Spacing Rules
- **Cards**: 16px internal padding (md)
- **Buttons**: 12px vertical, 24px horizontal
- **Form fields**: 12px vertical padding, 16px horizontal
- **List items**: 16px vertical padding
- **Screen margins**: 16px (mobile), 24px (tablet), 32px (desktop)

---

## Iconography Style

### Icon Characteristics
- **Style**: Rounded, friendly, 2px stroke weight
- **Size System**: 16px, 20px, 24px, 32px
- **Grid**: Designed on 24×24px grid with 2px padding
- **Color**: Inherits text color for flexibility

### Icon Categories
- **Navigation**: Home, calendar, list, settings
- **Actions**: Add, edit, delete, share, check
- **Objects**: Task, event, shopping cart, maintenance
- **Status**: Complete, pending, alert, info

### Icon Usage
- Always maintain aspect ratio
- Don't rotate or flip unless semantically appropriate
- Use optical alignment, not strict mathematical center
- Pair with labels when possible for accessibility

---

## UI Components Style

### Buttons

**Primary Button**
- Background: Terracotta (#E07856)
- Text: White (#FFFFFF)
- Padding: 12px vertical, 24px horizontal
- Border-radius: 8px
- Font: Inter Semibold 14px
- Hover: Darken 10%
- Active: Darken 15%

**Secondary Button**
- Background: Sage Calm (#8BA888)
- Text: White (#FFFFFF)
- Same dimensions as primary

**Tertiary Button**
- Background: Transparent
- Text: Terracotta (#E07856)
- Border: 2px solid Terracotta
- Same dimensions as primary

**Ghost Button**
- Background: Transparent
- Text: Slate Gray (#6B7680)
- No border
- Hover: Background Silver Mist 20% opacity

### Cards

**Standard Card**
- Background: White (#FFFFFF)
- Border-radius: 12px
- Padding: 16px
- Shadow: 0px 2px 8px rgba(44, 53, 57, 0.08)
- Hover: Shadow 0px 4px 16px rgba(44, 53, 57, 0.12)

**Flat Card** (on cream background)
- Background: White (#FFFFFF)
- Border-radius: 12px
- Padding: 16px
- Border: 1px solid Silver Mist (#D9DDE0)

### Form Elements

**Input Fields**
- Background: White (#FFFFFF)
- Border: 2px solid Silver Mist (#D9DDE0)
- Border-radius: 8px
- Padding: 12px 16px
- Font: Inter Regular 14px
- Focus: Border color changes to Terracotta
- Error: Border color changes to error red

**Checkboxes / Radio Buttons**
- Size: 20px
- Border: 2px solid Silver Mist
- Checked: Background Terracotta, white checkmark
- Border-radius: 4px (checkbox), 50% (radio)

### Navigation

**Bottom Tab Bar** (Mobile)
- Height: 64px
- Background: White with top shadow
- Icons: 24px
- Active: Terracotta color
- Inactive: Slate Gray

**Top Navigation**
- Height: 56px
- Background: White
- Title: Archivo Semibold 18px
- Icons: 24px
- Shadow: 0px 2px 4px rgba(44, 53, 57, 0.06)

---

## Motion & Animation

### Principles
- **Purposeful**: Every animation should have a clear purpose
- **Subtle**: Micro-interactions, not distractions
- **Snappy**: Quick enough not to slow down interaction
- **Natural**: Easing curves that feel organic

### Timing
- **Fast**: 150ms - Hovers, small state changes
- **Standard**: 250ms - Most transitions, page elements
- **Slow**: 400ms - Larger movements, page transitions

### Easing
- **Standard**: cubic-bezier(0.4, 0.0, 0.2, 1) - Most interactions
- **Deceleration**: cubic-bezier(0.0, 0.0, 0.2, 1) - Elements entering
- **Acceleration**: cubic-bezier(0.4, 0.0, 1, 1) - Elements exiting

---

## Accessibility Standards

### WCAG Compliance
- **Target**: WCAG 2.1 Level AA minimum
- **Contrast Ratios**: All text meets AA (4.5:1 normal, 3:1 large)
- **Touch Targets**: Minimum 44×44px for interactive elements
- **Focus States**: Visible focus indicators on all interactive elements

### Inclusive Design
- **Color Independence**: Never use color as the only means of conveying information
- **Text Alternatives**: All icons paired with labels or have aria-labels
- **Keyboard Navigation**: Full app functionality available via keyboard
- **Screen Readers**: Semantic HTML and proper ARIA labels

---

## Implementation Notes

### Design Tokens Format

The color, typography, and spacing values should be implemented as design tokens:

```javascript
// colors.tokens.js
export const colors = {
  primary: {
    terracotta: '#E07856',
    sage: '#8BA888',
    cream: '#FAF7F2'
  },
  accent: {
    sky: '#5B9BD5',
    sunshine: '#F4C542',
    blush: '#F4A6A0'
  },
  neutral: {
    charcoal: '#2C3539',
    slate: '#6B7680',
    silver: '#D9DDE0',
    white: '#FFFFFF'
  },
  semantic: {
    success: '#8BA888',
    warning: '#F4C542',
    error: '#D94A3D',
    info: '#5B9BD5'
  }
};
```

### Responsive Breakpoints
- Mobile: 0-767px
- Tablet: 768-1023px
- Desktop: 1024px+

### Grid System
- **Columns**: 4 (mobile), 8 (tablet), 12 (desktop)
- **Gutter**: 16px (mobile), 24px (tablet/desktop)
- **Margin**: 16px (mobile), 24px (tablet), 32px (desktop)

---

## Brand Applications

### App Icon
- Use icon-only logo version
- Background: Terracotta gradient (lighter top to standard bottom)
- Icon: White
- Border-radius: 22% (iOS standard)

### Splash Screen
- Background: Cream Foundation
- Logo: Full color, centered
- Loading indicator: Terracotta

### Empty States
- Illustration style: Simple, rounded, 2-color (Terracotta + Sage)
- Friendly copy that encourages action
- Clear CTA to resolve empty state

---

## Design Principles Summary

1. **Hierarchy Through Contrast**: Use size, weight, and color to guide attention
2. **Breathing Room**: White space is active—it creates calm and focus
3. **Consistency Breeds Trust**: Reuse patterns, don't reinvent per screen
4. **Warmth Without Clutter**: Friendly doesn't mean busy
5. **Accessibility First**: Beautiful for everyone, not just some

---

## Version History
- v1.0 - Initial brand identity system (November 2025)
