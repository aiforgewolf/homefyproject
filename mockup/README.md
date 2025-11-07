# Homefy Design System
## Complete Brand Identity & UI Design Proposal

![Homefy Logo](logos/homefy-logo-primary.svg)

---

## Project Overview

**Homefy** is a comprehensive home life management application designed to help families and individuals organize household tasks, schedules, shopping lists, and home maintenance. This design system provides everything needed to build a warm, accessible, and highly functional application.

**Design Philosophy**: Make home life management feel warm, organized, and accessible to everyone in the family—not another cold, corporate productivity tool.

---

## What's Included

This design package contains:

### 1. Brand Identity
- Complete logo system (primary, icon-only, wordmark, reversed)
- Comprehensive color palette with semantic meanings
- Typography system (Inter + Archivo)
- Spacing and layout guidelines
- Icon style specifications

### 2. UI Components
- Button system (primary, secondary, tertiary, ghost)
- Form elements (inputs, checkboxes, radio buttons, toggles, dropdowns)
- Card variations (standard, flat, stats, events)
- Navigation components (bottom tabs, top bar)

### 3. Screen Designs
- Home Dashboard
- Task Management
- Calendar View
- Shopping Lists

### 4. Documentation
- Brand Identity Guide (complete specifications)
- Design Rationale (every decision explained)
- Implementation Guide (developer-ready)
- Design Tokens (CSS custom properties)

---

## Quick Start

### For Designers

1. **Review the Brand Guide**: Start with `/documentation/brand-identity-guide.md`
2. **Understand the Rationale**: Read `/documentation/design-rationale.md` to understand the "why"
3. **Reference Components**: Use `/components/` SVGs as templates
4. **Study Screens**: Examine `/screens/` for layout patterns

### For Developers

1. **Import Design Tokens**: Add `/documentation/design-tokens.css` to your project
2. **Follow Implementation Guide**: Reference `/documentation/implementation-guide.md`
3. **Build Components**: Use code examples from implementation guide
4. **Reference Mockups**: Use screen designs for layout structure

---

## File Structure

```
mockup/
├── README.md (this file)
│
├── logos/
│   ├── homefy-logo-primary.svg          # Full color logo with icon + text
│   ├── homefy-icon-only.svg             # App icon (60×60px, suitable for mobile)
│   ├── homefy-wordmark.svg              # Text-only version
│   └── homefy-logo-reversed.svg         # White version for dark backgrounds
│
├── components/
│   ├── button-system.svg                # All button states and variations
│   ├── form-elements.svg                # Input fields, checkboxes, toggles, etc.
│   └── cards-system.svg                 # Card components and variations
│
├── screens/
│   ├── 01-home-dashboard.svg            # Main home screen (375×812px mobile)
│   ├── 02-task-management.svg           # Task list and filtering
│   ├── 03-calendar-view.svg             # Monthly calendar + daily schedule
│   └── 04-shopping-lists.svg            # Shopping list management
│
└── documentation/
    ├── brand-identity-guide.md          # Complete brand specifications
    ├── design-rationale.md              # Design decisions explained
    ├── implementation-guide.md          # Developer implementation guide
    └── design-tokens.css                # CSS custom properties (colors, spacing, etc.)
```

---

## Design System Highlights

### Color Palette

**Primary Colors**:
- Terracotta Warm `#E07856` - Primary actions, brand color
- Sage Calm `#8BA888` - Secondary actions, success states
- Cream Foundation `#FAF7F2` - Main background

**Accent Colors**:
- Sky Blue `#5B9BD5` - Calendar events, information
- Sunshine Yellow `#F4C542` - Highlights, achievements
- Blush Pink `#F4A6A0` - Personal touches, family events

**Neutral Palette**:
- Charcoal `#2C3539` - Primary text
- Slate Gray `#6B7680` - Secondary text
- Silver Mist `#D9DDE0` - Borders, dividers
- Pure White `#FFFFFF` - Card surfaces

### Typography

**Primary Typeface**: Inter (UI, body text, navigation)
- Highly legible at all sizes
- Excellent screen rendering
- Neutral personality

**Display Typeface**: Archivo (headlines, logo)
- Geometric warmth
- Strong at large sizes
- Creates clear hierarchy

**Type Scale** (Mobile):
- Display: 32px
- H1: 24px
- H2: 20px
- H3: 18px
- Body: 14px
- Caption: 12px

### Spacing System

Based on 8px grid:
- XS: 4px
- SM: 8px
- MD: 16px (card padding, screen margins)
- LG: 24px
- XL: 32px
- 2XL: 48px
- 3XL: 64px

---

## Key Design Principles

### 1. Warmth Without Clutter
Every element serves a purpose. White space is active design—it creates calm and allows content to breathe.

### 2. Accessibility First
- WCAG 2.1 AA compliant contrast ratios
- 44×44px minimum touch targets
- Color-independent information (never color alone)
- Screen reader optimized

### 3. Hierarchy Through Contrast
- Size: Larger = more important
- Weight: Bolder = more important
- Color: Terracotta = action, Charcoal = content, Slate = metadata

### 4. Consistency Breeds Trust
Reusable patterns throughout the app. Users learn once, apply everywhere.

### 5. Mobile-First Responsive
Designed for 375px width first, scales up gracefully to tablet (768px) and desktop (1024px+).

---

## Core Features by Screen

### Home Dashboard
- Personalized greeting
- At-a-glance stats (active tasks, completed, events)
- Today's task preview
- Quick action FAB (Floating Action Button)

### Task Management
- Filter tabs (All, Today, Upcoming)
- Grouped by time (Overdue, Today, This Week)
- Visual priority indicators
- Completion states

### Calendar View
- Monthly mini-calendar with event indicators
- Today's schedule detail view
- Color-coded events by type
- Add event quick action

### Shopping Lists
- Multiple active lists
- Progress tracking with visual bars
- Check-off functionality
- Completed lists archive

---

## Accessibility Features

- **WCAG AA Compliant**: All text meets or exceeds 4.5:1 contrast ratio
- **Touch Targets**: All interactive elements minimum 44×44px
- **Keyboard Navigation**: Full functionality without mouse
- **Screen Reader Support**: Semantic HTML, ARIA labels
- **Motion Respect**: Honors `prefers-reduced-motion`
- **Color Independence**: Information conveyed through text, icons, and color together

---

## Implementation Notes

### Fonts Required
- **Inter**: Weights 400, 500, 600, 700
- **Archivo**: Weights 500, 600, 700

Available via Google Fonts or self-hosted (see implementation guide).

### Browser Support
- Chrome (last 2 versions)
- Safari (last 2 versions)
- Firefox (last 2 versions)
- Edge (last 2 versions)
- Safari iOS (last 2 versions)
- Chrome Android (last 2 versions)

### Responsive Breakpoints
- Mobile: 0-767px (default)
- Tablet: 768-1023px
- Desktop: 1024px+

---

## Design Rationale Summary

### Why Terracotta?
Warm, earthy, evokes home and hearth. Gender-neutral. Differentiates from corporate blue productivity apps.

### Why Cream Background?
Softer on eyes than pure white. Maintains warmth. Allows white cards to "lift" from background.

### Why Inter + Archivo?
Inter is highly legible and screen-optimized. Archivo adds personality for headlines without competing. Both are open-source.

### Why 8px Grid?
Platform standard (iOS/Android). Mathematical simplicity for developers. Optical alignment for icons.

### Why Rounded Corners?
Sharp corners feel corporate and cold. Rounded edges communicate approachability, safety, warmth.

**For detailed rationale on every decision**, see `/documentation/design-rationale.md`.

---

## Usage Guidelines

### Logo Usage

**DO**:
- Use primary logo on light backgrounds
- Use reversed logo on dark backgrounds
- Maintain minimum clear space (height of "h" in "homefy")
- Use icon-only version for app icons and small sizes

**DON'T**:
- Rotate, skew, or distort the logo
- Change colors or color relationships
- Add effects (drop shadows, outlines, glows)
- Place on busy backgrounds without sufficient contrast

### Color Usage

**DO**:
- Use terracotta for primary actions (Add, Create, Submit)
- Use sage for secondary actions and success states
- Use semantic colors consistently (blue = info, yellow = warning)
- Maintain WCAG contrast ratios

**DON'T**:
- Use colors randomly without semantic meaning
- Create new accent colors (use provided palette)
- Use color as the only means of conveying information

### Typography

**DO**:
- Use Inter for UI and body text
- Use Archivo for headlines and emphasis
- Follow the type scale hierarchy
- Maintain line-height ratios for readability

**DON'T**:
- Mix additional typefaces
- Go below 12px font size
- Use all-caps for long text (accessibility issue)
- Ignore responsive type scaling

---

## Next Steps for Development

1. **Setup**: Import design tokens CSS into your project
2. **Fonts**: Load Inter and Archivo fonts (Google Fonts or self-hosted)
3. **Base Styles**: Apply global body styles, reset CSS
4. **Components**: Build button, card, and form components using implementation guide
5. **Screens**: Implement layouts referencing screen mockups
6. **Test**: Accessibility audit, responsive testing, cross-browser verification

---

## Design System Maintenance

### When to Update
- New features require new components
- User feedback reveals usability issues
- Accessibility standards change
- Brand evolution requires refresh

### How to Extend
1. **Follow Existing Patterns**: Use established spacing, colors, typography
2. **Document Decisions**: Update design rationale with new choices
3. **Maintain Consistency**: New components should feel like they belong
4. **Test Thoroughly**: Ensure new elements meet accessibility standards

---

## Credits & Tools

**Designed By**: Mira (Visual Identity Designer)
**Design Date**: November 2025
**Version**: 1.0

**Tools Used**:
- Typography: Inter, Archivo (both open-source)
- Color Testing: WebAIM Contrast Checker
- Accessibility: WCAG 2.1 Guidelines
- Vector Graphics: SVG format for scalability

---

## Contact & Support

For questions about this design system:
1. Review the documentation files in `/documentation/`
2. Reference the implementation guide for code examples
3. Study the design rationale for decision-making context

**Remember**: This design system exists to create beautiful, accessible, consistent experiences. When in doubt, refer back to the core principle—make home life management feel warm, organized, and welcoming to everyone.

---

## License

This design system was created specifically for the Homefy project. All assets, documentation, and specifications are proprietary to the Homefy brand.

**Fonts**:
- Inter: SIL Open Font License 1.1
- Archivo: SIL Open Font License 1.1

---

**Happy Building!** 🏠✨

If you have questions or need clarification on any design decisions, consult the design rationale document—every choice has been thoughtfully considered and documented.
