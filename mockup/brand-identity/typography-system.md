# Homefy - Typography System

## Type Philosophy

Typography carries 95% of the information architecture burden. It must be:
- **Readable**: Generous line height, appropriate sizing for mobile and desktop
- **Hierarchical**: Clear distinction between heading levels and body text
- **Warm**: Humanist qualities without sacrificing clarity
- **Reliable**: Widely available, performs well on all platforms

---

## Typeface Selection

### Primary: **Inter** (Display & UI)

**Rationale**:
- Near-universal availability (Google Fonts, system fallback on modern devices)
- Designed specifically for screens with exceptional legibility at small sizes
- Humanist qualities in curves prevent coldness while maintaining professionalism
- Variable font support enables fine-tuned weight control
- Extensive character set for internationalization
- Tall x-height improves readability in dense layouts
- Tabular numbers perfect for financial data

**Fallback stack**:
```css
font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI',
             'Roboto', 'Oxygen', 'Ubuntu', 'Helvetica Neue',
             Arial, sans-serif;
```

**Weights used**:
- 400 (Regular) - Body text, default
- 500 (Medium) - Subtle emphasis, secondary buttons
- 600 (Semi-Bold) - Subheadings, button labels, navigation
- 700 (Bold) - Primary headings, strong emphasis

**Variable font settings** (when available):
- Use font-variation-settings for optical sizing

---

### Secondary: **System Default** (Meta text, labels)

**Rationale**:
For ultra-small text (timestamps, input labels, captions), defer to system fonts for maximum crispness at tiny sizes. This also improves performance.

**Implementation**: Use fallback stack without Inter for text <14px

---

## Typography Scale

### Mobile Scale (base: 16px)

**H1 - Page Title**
- Size: 28px (1.75rem)
- Weight: 700 (Bold)
- Line height: 1.2 (34px)
- Letter spacing: -0.02em
- Color: #2C2C2C
- Usage: Main page headings (Dashboard, Tasks, Calendar)

**H2 - Section Heading**
- Size: 22px (1.375rem)
- Weight: 600 (Semi-Bold)
- Line height: 1.3 (29px)
- Letter spacing: -0.01em
- Color: #2C2C2C
- Usage: Card titles, modal headings

**H3 - Subsection Heading**
- Size: 18px (1.125rem)
- Weight: 600 (Semi-Bold)
- Line height: 1.4 (25px)
- Letter spacing: 0
- Color: #2C2C2C
- Usage: List section headers, grouped content titles

**Body Large**
- Size: 17px (1.0625rem)
- Weight: 400 (Regular)
- Line height: 1.5 (26px)
- Letter spacing: 0
- Color: #4A4A4A
- Usage: Feature descriptions, onboarding copy

**Body Regular (Default)**
- Size: 16px (1rem)
- Weight: 400 (Regular)
- Line height: 1.5 (24px)
- Letter spacing: 0
- Color: #4A4A4A
- Usage: Primary content, list items, descriptions

**Body Small**
- Size: 14px (0.875rem)
- Weight: 400 (Regular)
- Line height: 1.5 (21px)
- Letter spacing: 0
- Color: #787878
- Usage: Secondary information, meta data

**Caption**
- Size: 13px (0.8125rem)
- Weight: 500 (Medium)
- Line height: 1.4 (18px)
- Letter spacing: 0.01em
- Color: #787878
- Usage: Timestamps, helper text, input labels

**Overline (All-Caps Label)**
- Size: 12px (0.75rem)
- Weight: 600 (Semi-Bold)
- Line height: 1.3 (16px)
- Letter spacing: 0.08em
- Text transform: uppercase
- Color: #787878
- Usage: Section labels, category tags

---

### Desktop Scale (base: 16px)

Scale up headings for desktop while keeping body text at 16px:

**H1 - Page Title**
- Size: 36px (2.25rem)
- Weight: 700 (Bold)
- Line height: 1.2 (43px)
- Letter spacing: -0.02em

**H2 - Section Heading**
- Size: 28px (1.75rem)
- Weight: 600 (Semi-Bold)
- Line height: 1.3 (36px)
- Letter spacing: -0.01em

**H3 - Subsection Heading**
- Size: 22px (1.375rem)
- Weight: 600 (Semi-Bold)
- Line height: 1.4 (31px)
- Letter spacing: 0

**Body text**: Same as mobile (16px is optimal for both)

---

## Special Typography Treatments

### Numbers (Financial data, dates, counts)
- **Font feature settings**: `font-variant-numeric: tabular-nums;`
- **Rationale**: Tabular figures align vertically in columns and prevent layout shift when numbers update
- **Usage**: Budget amounts, task counts, calendar dates

### Emphasized Text
- **Weight**: 500 (Medium) for subtle emphasis, 600 (Semi-Bold) for strong
- **Avoid**: Never use italic Inter (not optimized for it). Use weight instead.

### Links
- **Color**: #5A7C67 (Primary Dark)
- **Decoration**: Underline on hover only
- **Weight**: 500 (Medium)

### Button Text
- **Weight**: 600 (Semi-Bold)
- **Size**: 16px (mobile) / 15px (desktop)
- **Letter spacing**: 0.01em
- **Text transform**: None (sentence case only)

---

## Text Hierarchy in Context

### Dashboard Card Example
```
[Overline: 12px, Semi-Bold, uppercase, #787878]
TODAY'S TASKS

[H3: 18px, Semi-Bold, #2C2C2C]
Complete budget review

[Body Small: 14px, Regular, #787878]
Due in 2 hours • Finance

[Body Regular: 16px, Regular, #4A4A4A]
Review monthly expenses and update budget categories for Q2 planning.
```

Visual rhythm: Large spacing between cards (24px), medium within sections (16px), tight between related lines (8px).

---

## Line Length & Measure

**Optimal characters per line**: 50-75 characters (responsive)
- Mobile: Naturally constrained by width
- Tablet/Desktop: Max-width on content blocks at 680px

**Rationale**: Prevents eye fatigue from excessive left-right scanning.

---

## Responsive Typography Strategy

### Breakpoints
- Mobile: <768px (base scale)
- Tablet: 768px-1024px (interpolate between mobile/desktop)
- Desktop: >1024px (desktop scale)

### Fluid Typography (Optional enhancement)
Use CSS `clamp()` for smooth scaling between breakpoints:

```css
/* H1 example: scales from 28px to 36px */
font-size: clamp(1.75rem, 1.5rem + 2vw, 2.25rem);
```

**Decision point**: Implement fluid type only if team is comfortable with calc-based sizing. Otherwise, use media query breakpoints.

---

## Accessibility Requirements

### WCAG 2.1 Compliance

1. **Minimum sizes**:
   - Body text: Never below 16px (1rem)
   - Meta text: Never below 13px (0.8125rem)

2. **Line height**:
   - Body text: Minimum 1.5
   - Headings: Minimum 1.2

3. **Text spacing** (user override must not break layout):
   - Line height: at least 1.5x font size
   - Paragraph spacing: at least 2x font size
   - Letter spacing: at least 0.12x font size
   - Word spacing: at least 0.16x font size

4. **Contrast**:
   - All text meets WCAG AA (4.5:1 for normal, 3:1 for large)
   - See color-system.md for specific ratios

5. **Resizable text**:
   - Layout must not break when text is zoomed to 200%
   - Use relative units (rem, em) not px in production

---

## Typography Don'ts

❌ **Never** use full justification (creates rivers of white space)
❌ **Never** use all-caps for more than 3-4 words (reduces readability)
❌ **Never** use italic Inter (use weight instead)
❌ **Never** use letter-spacing on body text (already optimized)
❌ **Never** use orphans/widows in headings (single word on last line)
❌ **Never** set line-height below 1.4 for body text

---

## Implementation Notes

### Font Loading Strategy
```css
/* Preload critical font files */
<link rel="preload" href="/fonts/inter-var.woff2" as="font"
      type="font/woff2" crossorigin>

/* Use font-display: swap to prevent invisible text */
@font-face {
  font-family: 'Inter';
  src: url('/fonts/inter-var.woff2') format('woff2-variations');
  font-weight: 100 900;
  font-display: swap;
}
```

### Performance
- Variable font file: ~140KB (covers all weights)
- Alternative: Load only 400, 600, 700 subset (~90KB total)
- Latin-extended only unless internationalization confirmed

### Design Tokens
See `/design-tokens/typography.json` for implementation-ready values.
