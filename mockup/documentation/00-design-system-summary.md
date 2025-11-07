# Homefy - Design System Summary

## Executive Overview

**Homefy** is a comprehensive home life management application designed to help households organize tasks, schedules, finances, and family coordination. The visual identity balances **warm minimalism**—clean, organized interfaces with human-centric design choices that prevent the coldness of typical productivity software.

---

## Brand Essence

**Positioning**: The central nervous system for modern homes
**Promise**: "Home life, beautifully organized"
**Personality**: Organized, warm, capable, modern, trustworthy

### Target Audience
- Primary: 28-45 year old adults managing households
- Tech comfort: Moderate to high
- Pain points: Overwhelm, scattered information, coordination challenges

### Emotional Goals
Users should feel: **Relief, Control, Connection, Calm**

---

## Visual Identity

### Design Philosophy: "Warm Minimalism"
Threading the needle between sterile productivity apps and overly cute consumer apps. Think Scandinavian home design—minimal but inviting.

### Visual Metaphor
A well-organized, sunlit kitchen counter—everything has its place, but it still feels like home.

---

## Color System

### Primary Palette
- **Soft Sage** (#7B9E89) - Primary brand color
  - Light: #9CB5A6
  - Dark: #5A7C67
  - Rationale: Calm, growth, balance. Nature-inspired without being literal.

- **Warm Clay** (#C89F8F) - Secondary accent
  - Light: #D9B5A8
  - Dark: #A67C6D
  - Rationale: Warmth, domestic feeling, balances coolness of sage

- **Soft Amber** (#E8B563) - Attention/Alert
  - Light: #F2CC8F
  - Dark: #C99849
  - Rationale: Warmer alternative to harsh yellow for alerts

### Neutrals
- Near Black: #2C2C2C (primary text)
- Charcoal: #4A4A4A (secondary text)
- Medium Gray: #787878 (tertiary text)
- Light Gray: #C4C4C4 (borders)
- Pale Gray: #E8E8E8 (dividers)
- Off-White: #F7F7F5 (main background)
- White: #FFFFFF (cards, surfaces)

### Semantic Colors
- Success: #6B9E7D
- Error: #D47B6A (softer than typical red)
- Info: #7A9BAE
- Warning: #E8B563 (uses Amber)

### Accessibility
- All colors meet WCAG 2.1 AA standards
- Primary Sage on white: Use dark variant (#5A7C67) for text
- Never use color alone (always + icon/label)

---

## Typography

### Typeface: Inter
**Primary font for all text**

**Rationale**:
- Exceptional screen legibility
- Humanist qualities prevent coldness
- Variable font support
- Excellent for data (tabular numbers)
- Wide availability

### Weights Used
- 400 Regular (body text)
- 500 Medium (subtle emphasis)
- 600 Semi-Bold (headings, buttons)
- 700 Bold (primary headings)

### Type Scale (Mobile)
- **H1**: 28px, Bold, -0.02em tracking
- **H2**: 22px, Semi-Bold, -0.01em tracking
- **H3**: 18px, Semi-Bold
- **Body**: 16px, Regular, 1.5 line-height
- **Body Small**: 14px, Regular
- **Caption**: 13px, Medium
- **Overline**: 12px, Semi-Bold, uppercase, 0.08em tracking

### Type Scale (Desktop)
- **H1**: 36px
- **H2**: 28px
- **H3**: 22px
- **Body**: 16px (same as mobile—optimal for both)

---

## Spacing System

### 8-Point Grid
- 4px (tight grouping)
- 8px (default related elements)
- 12px (small breathing room)
- **16px** (standard—most common)
- 24px (section spacing)
- 32px (large sections)
- 48px (major separation)
- 64px (page-level)

### Responsive Scaling
Mobile scales down 0.75× for larger spacers:
- 48px → 32px
- 64px → 48px

---

## Corner Radius

- 4px (tags, badges)
- **8px** (default: buttons, inputs, small cards)
- 12px (medium cards, modals)
- 16px (large cards, containers)
- 24px (extra-large surfaces—rare)
- 9999px (pill shapes)

**Rule**: Larger surfaces get larger radii

---

## Elevation & Shadows

### Three Levels
1. **Subtle Lift**: `0 1px 3px rgba(44, 44, 44, 0.08)`
   - Cards at rest, hover states

2. **Clear Elevation**: `0 4px 12px rgba(44, 44, 44, 0.10)`
   - Dropdowns, popovers, button hovers

3. **Maximum Depth**: `0 8px 24px rgba(44, 44, 44, 0.12)`
   - Modals, overlays

4. **Colored Shadow** (special): `0 4px 16px rgba(123, 158, 137, 0.20)`
   - Primary buttons (brand color tint)

**Rule**: Use sparingly. Flat is default.

---

## Iconography

### Style: Rounded Line Icons
- **Stroke-based**: 2px weight
- **Rounded caps**: `stroke-linecap: round`
- **24×24px artboard** with 2px padding
- **Geometric simplicity**: Clear at small sizes

### Recommended Libraries
- **Lucide Icons** (preferred)
- Phosphor Icons (alternative)

### Icon Sizes
- 16px (inline with text)
- 20px (standard UI)
- 24px (large touch targets)
- 32px (feature icons)
- 48px+ (hero contexts)

### Icon Colors
- Default: #787878
- Active: #5A7C67
- Disabled: #C4C4C4
- On colored BG: #FFFFFF

---

## Button System

### Hierarchy

**Primary Button**
```
Background: #7B9E89
Text: #FFFFFF
Border-radius: 8px
Padding: 12px 24px
Font: Semi-Bold, 16px
Shadow: Subtle
Hover: Lift + colored shadow
```

**Secondary Button**
```
Background: transparent
Text: #5A7C67
Border: 2px solid #7B9E89
Padding: 10px 22px
```

**Tertiary/Ghost Button**
```
Background: transparent
Text: #5A7C67
Padding: 12px 16px
Hover: #F7F7F5 background
```

**Destructive Button**
```
Background: #D47B6A
Text: #FFFFFF
Use sparingly for dangerous actions
```

### Button Sizes
- Large: 48px height (mobile primary)
- Medium: 40px (default)
- Small: 32px (compact UI)

---

## Form Inputs

### Text Input
```
Background: #FFFFFF
Border: 1px solid #E8E8E8
Border-radius: 8px
Padding: 12px 16px
Height: 44px
Font: Regular, 16px

Focus: 2px #7B9E89 border + subtle shadow
Error: 2px #D47B6A border + subtle shadow
```

### Checkbox/Radio
- Size: 20×20px
- Border: 2px solid #C4C4C4
- Checked: Background #7B9E89, white checkmark

### Toggle Switch
- Size: 44×24px
- Off: #C4C4C4 background
- On: #7B9E89 background
- Knob: 18px white circle

---

## Card Design

### Standard Card
```
Background: #FFFFFF
Border: 1px solid #E8E8E8
Border-radius: 12px
Padding: 20px
Shadow: None (default)
Hover: Subtle lift shadow
```

### Card with Accent
```
Border-left: 4px solid [category-color]
Used for: Events, categorized tasks
```

---

## Layout Grid

### Breakpoints
- Mobile: <768px
- Tablet: 768px-1024px
- Desktop: >1024px
- Large Desktop: >1440px

### Container Max-widths
- Mobile: 100% (16px margins)
- Tablet: 720px
- Desktop: 1140px
- Large Desktop: 1320px

### Grid Columns
- Mobile: 4 columns
- Tablet: 8 columns
- Desktop: 12 columns

**Gutter**: 16px (mobile), 24px (desktop)

---

## Animation Timing

### Duration
- Fast: 0.15s (small UI changes)
- Default: 0.2-0.3s (most transitions)
- Slow: 0.4-0.5s (page transitions)

### Easing
- `ease-out`: Elements appearing
- `ease-in`: Elements disappearing
- `ease-in-out`: Hover states

### Principles
1. Animate to communicate state change, not for decoration
2. Use transform and opacity (GPU-accelerated)
3. Respect `prefers-reduced-motion`
4. Keep most interactions <300ms

---

## Logo System

### Primary Logo: "Home Hub" Mark
Three overlapping rounded rectangles forming a stylized house:
- Represents multiple layers of home life
- Geometric structure = organization
- Rounded corners = warmth
- Proportions: 64×80px (1.25:1 ratio)

### Wordmark: "Homefy"
- Font: Inter Bold
- Case: Sentence case (preferred)
- Tracking: -0.02em

### Color Variations
- Primary: Soft Sage (#7B9E89)
- Secondary: Warm Clay (#C89F8F)
- Monochrome Dark: #2C2C2C
- Monochrome Light: #FFFFFF
- Gradient: Sage → Clay (marketing only)

### Lock-ups
- Horizontal (primary): Icon + wordmark, 16px spacing
- Vertical (secondary): Stacked, 12px spacing
- Icon only (tertiary): App icon, favicon

### Clear Space
Minimum: Height of one rounded rectangle element (~26px)

### Minimum Sizes
- Horizontal: 120px wide
- Vertical: 100px wide
- Icon: 32×32px (16px acceptable for favicon)

---

## Accessibility Standards

### WCAG 2.1 Level AA Compliance

1. **Color Contrast**:
   - Normal text: 4.5:1 minimum
   - Large text: 3:1 minimum
   - All text in system meets standards

2. **Touch Targets**:
   - Minimum 44×44px (iOS)
   - Preferred 48×48px (Material)

3. **Focus Indicators**:
   - 2-3px solid outline
   - Sufficient contrast with background
   - Consistent across all interactive elements

4. **Text Resizing**:
   - Layout accommodates 200% zoom
   - Use relative units (rem, em)

5. **Color Independence**:
   - Never rely on color alone
   - Always pair with icons, labels, or patterns
   - Error states use iconography + color

6. **Screen Reader Support**:
   - All interactive elements have labels
   - Icon-only buttons have aria-label
   - Loading states announce to screen readers

7. **Keyboard Navigation**:
   - All functionality accessible via keyboard
   - Logical tab order
   - Visible focus indicators

---

## Design Principles

### 1. Clarity Over Cleverness
Every interface element must immediately communicate its purpose.

### 2. Breathable Density
Information-rich without feeling cramped. Strategic white space creates visual rest.

### 3. Warm Technology
Soften digital edges with rounded corners, warm neutrals, human-centric colors.

### 4. Respectful Hierarchy
Important information should be largest, but not shouty. Guide eyes naturally.

### 5. Consistent Rhythm
Spacing, alignment, repetition create visual predictability that reduces cognitive load.

---

## Component Inventory

### Core Components
✅ Buttons (4 variants)
✅ Inputs (text, checkbox, radio, toggle, dropdown)
✅ Cards (standard, accent, interactive)
✅ Navigation (bottom nav, header, sidebar)
✅ Lists (task list, grouped settings list)
✅ Calendar (month/week/day views)
✅ Modals (full-screen, bottom sheet)
✅ Toasts & Notifications
✅ Empty States
✅ Loading States (skeleton, spinner)
✅ Error States

### Patterns
✅ Swipe actions
✅ Pull-to-refresh
✅ Search & filter
✅ Form validation
✅ Multi-step flows
✅ Drag-and-drop (desktop)

---

## File Structure

```
/mockup/
├── brand-identity/
│   ├── brand-strategy.md
│   ├── color-system.md
│   ├── typography-system.md
│   ├── logo-specifications.md
│   └── visual-design-system.md
├── ui-screens/
│   ├── 01-dashboard-specification.md
│   ├── 02-task-management-specification.md
│   ├── 03-calendar-view-specification.md
│   └── 04-additional-screens-overview.md
├── design-tokens/
│   ├── colors.json
│   ├── typography.json
│   └── spacing.json
└── documentation/
    ├── 00-design-system-summary.md (this file)
    ├── 01-implementation-guide.md
    └── 02-design-rationale.md
```

---

## Key Screens Designed

1. **Dashboard** - Command center with at-a-glance summary
2. **Task Management** - List, filter, manage household to-dos
3. **Calendar View** - Month/week/day views with events + tasks
4. **Budget Tracker** - Simple expense tracking
5. **Family Members** - Household management
6. **Settings** - App configuration
7. **Onboarding** - First-time user flow

---

## Design Tokens (Machine-Readable)

All colors, typography, and spacing values available as JSON tokens in `/design-tokens/` for direct implementation in:
- CSS custom properties
- JavaScript/TypeScript constants
- iOS/Android native formats
- Design tools (Figma, Sketch)

---

## Next Steps for Implementation

1. **Design Tool Setup**
   - Import design tokens to Figma/Sketch
   - Create component library
   - Build template screens

2. **Asset Generation**
   - Logo files (SVG, PNG @1x/2x/3x)
   - Icon library selection (Lucide)
   - Illustration creation (empty states, onboarding)
   - App icon design (iOS/Android)

3. **Development Handoff**
   - Export design tokens to CSS
   - Document component specifications
   - Create interactive prototype
   - Define API contracts

4. **Testing**
   - Accessibility audit
   - Color contrast verification
   - Touch target measurements
   - Cross-device/browser testing

---

## Brand Applications Beyond App

### Marketing Website
- Hero section with gradient background
- Feature cards using design system
- Testimonial layout
- Pricing table (if applicable)

### Social Media
- Profile images: Logo icon on Sage background
- Post templates: Consistent color palette and typography
- Story templates: Vertical format with brand elements

### Email Templates
- Newsletter layout
- Transactional emails (welcome, reminders)
- Notification digests

### Print Materials (if needed)
- Business cards
- Flyers/handouts
- Stickers

---

## Design System Governance

### Extending the System
Only add new patterns when:
1. Existing patterns don't solve the problem
2. New pattern will be reused 3+ times
3. Doesn't conflict with established patterns

### Breaking the Rules
Acceptable for:
1. Unique onboarding/marketing moments
2. Seasonal/promotional contexts
3. Accessibility improvements (always break rules for better access)

**Process**: Document exceptions and rationale. Review quarterly.

---

## Maintenance & Evolution

### Regular Reviews
- Quarterly design system audit
- User feedback integration
- Accessibility check-ins
- Performance monitoring

### Version Control
- Document all changes
- Maintain changelog
- Communicate updates to team
- Deprecate old patterns gracefully

### Community
- Internal design critique sessions
- Cross-team collaboration
- Contribution guidelines
- Design system documentation site

---

## Contact & Support

For questions about the design system:
- Design lead: [Contact information]
- Design system documentation: [URL]
- Figma component library: [Link]
- Issue tracking: [System]

---

**This design system is a living document.** As Homefy evolves, so should this system. Maintain the core principles—warm minimalism, clarity, accessibility—while allowing flexibility for growth.

The goal is consistency without rigidity, organization without sterility, beauty without distraction. Every design decision should answer: **"Does this help users manage their home life with less stress and more confidence?"**

If yes, it belongs. If no, reconsider.
