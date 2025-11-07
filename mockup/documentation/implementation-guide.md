# Homefy Implementation Guide

## Getting Started with the Homefy Design System

This guide provides practical instructions for developers and designers implementing the Homefy brand identity and UI components.

---

## Table of Contents

1. [Project Structure](#project-structure)
2. [Setting Up Design Tokens](#setting-up-design-tokens)
3. [Typography Implementation](#typography-implementation)
4. [Component Library](#component-library)
5. [Layout Guidelines](#layout-guidelines)
6. [Responsive Implementation](#responsive-implementation)
7. [Accessibility Checklist](#accessibility-checklist)
8. [Testing & QA](#testing--qa)

---

## Project Structure

### Design Asset Organization

```
mockup/
├── logos/
│   ├── homefy-logo-primary.svg      # Full logo (icon + wordmark)
│   ├── homefy-icon-only.svg         # App icon, social media
│   ├── homefy-wordmark.svg          # Text-only version
│   └── homefy-logo-reversed.svg     # For dark backgrounds
├── components/
│   ├── button-system.svg            # Button states and variants
│   ├── form-elements.svg            # Input fields, checkboxes, etc.
│   └── cards-system.svg             # Card variations
├── screens/
│   ├── 01-home-dashboard.svg        # Home screen mockup
│   ├── 02-task-management.svg       # Task list screen
│   ├── 03-calendar-view.svg         # Calendar screen
│   └── 04-shopping-lists.svg        # Shopping lists screen
└── documentation/
    ├── brand-identity-guide.md      # Complete brand guide
    ├── design-rationale.md          # Design decisions explained
    ├── design-tokens.css            # CSS custom properties
    └── implementation-guide.md      # This file
```

---

## Setting Up Design Tokens

### Step 1: Import Design Tokens

Include the design tokens CSS file in your project's global stylesheet:

```html
<!-- In your HTML head -->
<link rel="stylesheet" href="path/to/design-tokens.css">
```

Or import in your CSS/SCSS:

```css
@import 'path/to/design-tokens.css';
```

### Step 2: Verify Token Loading

Create a test component to verify tokens are working:

```html
<div style="
  background: var(--color-bg-primary);
  color: var(--color-text-primary);
  padding: var(--spacing-md);
  font-family: var(--font-family-primary);
">
  If you see cream background with dark text in Inter font, tokens are working!
</div>
```

### Step 3: Use Tokens Consistently

**DO**:
```css
.button-primary {
  background-color: var(--color-primary-terracotta);
  color: var(--color-text-inverse);
  padding: var(--spacing-button-vertical) var(--spacing-button-horizontal);
  border-radius: var(--radius-md);
}
```

**DON'T**:
```css
.button-primary {
  background-color: #E07856;  /* Hard-coded value */
  color: white;
  padding: 12px 24px;  /* Hard-coded spacing */
  border-radius: 8px;
}
```

---

## Typography Implementation

### Step 1: Load Fonts

#### Google Fonts (Recommended for Web)

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
```

#### Self-Hosted (Better Performance)

Download Inter and Archivo from their respective GitHub repositories and host locally:

```css
@font-face {
  font-family: 'Inter';
  src: url('/fonts/Inter-Regular.woff2') format('woff2');
  font-weight: 400;
  font-display: swap;
}

@font-face {
  font-family: 'Inter';
  src: url('/fonts/Inter-Medium.woff2') format('woff2');
  font-weight: 500;
  font-display: swap;
}

/* Repeat for all weights and Archivo */
```

### Step 2: Apply Typography Classes

Use the utility classes provided in design-tokens.css:

```html
<h1 class="text-h1">Section Heading</h1>
<p class="text-body">This is body text that users will read.</p>
<span class="text-caption">Metadata or timestamp</span>
```

### Step 3: Custom Typography Styles

For custom components, use design tokens:

```css
.task-title {
  font-family: var(--font-family-primary);
  font-size: var(--font-size-body-large);
  line-height: var(--line-height-body-large);
  font-weight: var(--font-weight-semibold);
  color: var(--color-text-primary);
}
```

---

## Component Library

### Buttons

#### HTML Structure

```html
<!-- Primary Button -->
<button class="btn btn-primary">
  Add Task
</button>

<!-- Secondary Button -->
<button class="btn btn-secondary">
  Save Changes
</button>

<!-- Tertiary Button -->
<button class="btn btn-tertiary">
  Cancel
</button>

<!-- Ghost Button -->
<button class="btn btn-ghost">
  View Details
</button>
```

#### CSS Implementation

```css
.btn {
  /* Base button styles */
  font-family: var(--font-family-primary);
  font-size: var(--font-size-body);
  font-weight: var(--font-weight-semibold);
  padding: var(--spacing-button-vertical) var(--spacing-button-horizontal);
  border-radius: var(--radius-md);
  border: 2px solid transparent;
  cursor: pointer;
  transition: all var(--transition-fast) var(--easing-standard);
  min-height: var(--height-button-default);

  /* Ensure touch target */
  min-width: 44px;
}

.btn-primary {
  background-color: var(--color-primary-terracotta);
  color: var(--color-text-inverse);
}

.btn-primary:hover {
  background-color: #CC6A47; /* 10% darker */
}

.btn-primary:active {
  background-color: #B85E3E; /* 15% darker */
}

.btn-primary:disabled {
  opacity: var(--opacity-disabled);
  cursor: not-allowed;
}

.btn-secondary {
  background-color: var(--color-primary-sage);
  color: var(--color-text-inverse);
}

.btn-secondary:hover {
  background-color: #7A967A;
}

.btn-tertiary {
  background-color: transparent;
  border-color: var(--color-primary-terracotta);
  color: var(--color-primary-terracotta);
}

.btn-tertiary:hover {
  background-color: rgba(224, 120, 86, 0.08);
}

.btn-ghost {
  background-color: transparent;
  color: var(--color-text-secondary);
}

.btn-ghost:hover {
  background-color: rgba(217, 221, 224, 0.3);
}
```

### Cards

#### HTML Structure

```html
<!-- Standard Card (with shadow) -->
<div class="card card-standard">
  <h3 class="card-title">Card Title</h3>
  <p class="card-description">Card content goes here</p>
  <div class="card-footer">
    <span class="card-meta">Metadata</span>
  </div>
</div>

<!-- Flat Card (with border) -->
<div class="card card-flat">
  <!-- Same content structure -->
</div>
```

#### CSS Implementation

```css
.card {
  background: var(--color-bg-surface);
  border-radius: var(--radius-lg);
  padding: var(--spacing-card-padding);
}

.card-standard {
  box-shadow: var(--shadow-md);
  transition: box-shadow var(--transition-fast) var(--easing-standard);
}

.card-standard:hover {
  box-shadow: var(--shadow-lg);
}

.card-flat {
  border: 1px solid var(--color-border-default);
}

.card-title {
  font-family: var(--font-family-primary);
  font-size: var(--font-size-h3);
  line-height: var(--line-height-h3);
  font-weight: var(--font-weight-semibold);
  color: var(--color-text-primary);
  margin: 0 0 var(--spacing-sm) 0;
}

.card-description {
  font-size: var(--font-size-body-small);
  color: var(--color-text-secondary);
  margin: 0 0 var(--spacing-md) 0;
}

.card-footer {
  display: flex;
  align-items: center;
  gap: var(--spacing-sm);
  margin-top: var(--spacing-md);
}

.card-meta {
  font-size: var(--font-size-caption);
  color: var(--color-text-secondary);
}
```

### Form Elements

#### Input Fields

```html
<div class="form-group">
  <label for="task-name" class="form-label">Task Name</label>
  <input
    type="text"
    id="task-name"
    class="form-input"
    placeholder="Enter task name..."
  >
  <span class="form-helper">Optional helper text</span>
</div>

<!-- Error state -->
<div class="form-group form-group-error">
  <label for="email" class="form-label">Email</label>
  <input
    type="email"
    id="email"
    class="form-input form-input-error"
    value="invalid-email"
  >
  <span class="form-error">Please enter a valid email address</span>
</div>
```

```css
.form-group {
  margin-bottom: var(--spacing-lg);
}

.form-label {
  display: block;
  font-size: var(--font-size-body-small);
  font-weight: var(--font-weight-medium);
  color: var(--color-text-primary);
  margin-bottom: var(--spacing-xs);
}

.form-input {
  width: 100%;
  background: var(--color-bg-surface);
  border: 2px solid var(--color-border-default);
  border-radius: var(--radius-md);
  padding: var(--spacing-input-vertical) var(--spacing-input-horizontal);
  font-family: var(--font-family-primary);
  font-size: var(--font-size-body);
  color: var(--color-text-primary);
  transition: border-color var(--transition-fast) var(--easing-standard);
  min-height: var(--height-input-default);
}

.form-input:focus {
  outline: none;
  border-color: var(--color-border-focus);
}

.form-input-error {
  border-color: var(--color-border-error);
}

.form-helper {
  display: block;
  font-size: var(--font-size-caption);
  color: var(--color-text-secondary);
  margin-top: var(--spacing-xs);
}

.form-error {
  display: block;
  font-size: var(--font-size-caption);
  color: var(--color-error);
  margin-top: var(--spacing-xs);
}
```

#### Checkboxes

```html
<label class="checkbox">
  <input type="checkbox" class="checkbox-input">
  <span class="checkbox-custom"></span>
  <span class="checkbox-label">Task label</span>
</label>
```

```css
.checkbox {
  display: inline-flex;
  align-items: center;
  cursor: pointer;
  position: relative;
  min-height: var(--touch-target-min);
}

.checkbox-input {
  position: absolute;
  opacity: 0;
  cursor: pointer;
}

.checkbox-custom {
  width: 20px;
  height: 20px;
  border: 2px solid var(--color-border-default);
  border-radius: var(--radius-sm);
  background: var(--color-bg-surface);
  transition: all var(--transition-fast) var(--easing-standard);
  position: relative;
  flex-shrink: 0;
}

.checkbox-input:checked + .checkbox-custom {
  background: var(--color-primary-terracotta);
  border-color: var(--color-primary-terracotta);
}

.checkbox-input:checked + .checkbox-custom::after {
  content: '';
  position: absolute;
  left: 5px;
  top: 1px;
  width: 6px;
  height: 10px;
  border: solid var(--color-neutral-white);
  border-width: 0 2px 2px 0;
  transform: rotate(45deg);
}

.checkbox-label {
  margin-left: var(--spacing-sm);
  font-size: var(--font-size-body);
  color: var(--color-text-primary);
}
```

---

## Layout Guidelines

### Container System

```css
.container {
  width: 100%;
  margin: 0 auto;
  padding: 0 var(--spacing-screen-margin-mobile);
}

@media (min-width: 768px) {
  .container {
    padding: 0 var(--spacing-screen-margin-tablet);
  }
}

@media (min-width: 1024px) {
  .container {
    max-width: 1200px;
    padding: 0 var(--spacing-screen-margin-desktop);
  }
}
```

### Grid System

```css
.grid {
  display: grid;
  gap: var(--spacing-md);
}

/* Mobile: 1 column */
.grid {
  grid-template-columns: 1fr;
}

/* Tablet: 2 columns */
@media (min-width: 768px) {
  .grid {
    grid-template-columns: repeat(2, 1fr);
    gap: var(--spacing-lg);
  }
}

/* Desktop: 3 columns */
@media (min-width: 1024px) {
  .grid {
    grid-template-columns: repeat(3, 1fr);
    gap: var(--spacing-xl);
  }
}
```

### Section Spacing

```css
.section {
  margin-bottom: var(--spacing-xl);
}

.section-header {
  margin-bottom: var(--spacing-md);
}

.section-title {
  font-size: var(--font-size-h2);
  line-height: var(--line-height-h2);
  font-weight: var(--font-weight-semibold);
  color: var(--color-text-primary);
  margin: 0 0 var(--spacing-xs) 0;
}

.section-description {
  font-size: var(--font-size-body-small);
  color: var(--color-text-secondary);
  margin: 0;
}
```

---

## Responsive Implementation

### Mobile-First Media Queries

Always write mobile styles first, then enhance for larger screens:

```css
/* Mobile (default) */
.component {
  font-size: var(--font-size-body);
  padding: var(--spacing-md);
}

/* Tablet and up */
@media (min-width: 768px) {
  .component {
    padding: var(--spacing-lg);
  }
}

/* Desktop and up */
@media (min-width: 1024px) {
  .component {
    padding: var(--spacing-xl);
  }
}
```

### Touch Target Considerations

Ensure all interactive elements are at least 44×44px:

```css
.interactive-element {
  min-width: 44px;
  min-height: 44px;

  /* If visual element is smaller, add transparent padding */
  padding: calc((44px - 20px) / 2); /* For 20px icon */
}
```

### Responsive Typography

Typography scales automatically via design tokens and media queries already defined in `design-tokens.css`.

---

## Accessibility Checklist

### Color Contrast

- [ ] All text meets WCAG AA contrast ratios (4.5:1 for normal, 3:1 for large)
- [ ] Interactive elements visible against backgrounds
- [ ] Focus states have sufficient contrast

### Keyboard Navigation

- [ ] All interactive elements are keyboard accessible
- [ ] Tab order is logical (follows visual flow)
- [ ] Focus indicators are clearly visible
- [ ] No keyboard traps (can tab out of modals/dropdowns)

### Screen Readers

- [ ] Semantic HTML used (`<button>`, `<nav>`, `<main>`, etc.)
- [ ] Images have alt text
- [ ] Form inputs have associated labels
- [ ] ARIA labels on icon-only buttons
- [ ] Status messages use aria-live regions

### Touch Targets

- [ ] All interactive elements are minimum 44×44px
- [ ] Adequate spacing between touch targets (8px minimum)
- [ ] Entire card/list-item is tappable, not just icon

### Motion

- [ ] Animations respect `prefers-reduced-motion`
- [ ] No autoplay videos with sound
- [ ] Parallax/scroll effects are subtle

### Testing Tools

- **Chrome DevTools**: Lighthouse audit
- **WAVE**: Browser extension for accessibility scanning
- **axe DevTools**: Comprehensive accessibility testing
- **Screen Readers**: Test with VoiceOver (Mac/iOS), NVDA (Windows), TalkBack (Android)

---

## Testing & QA

### Visual Regression Testing

**Recommended Tools**:
- **Percy**: Visual diff testing in CI/CD
- **Chromatic**: Storybook visual testing
- **BackstopJS**: Open-source alternative

**Test Scenarios**:
1. All component states (default, hover, active, disabled)
2. Light and dark backgrounds
3. Long text content (overflow handling)
4. Empty states
5. Error states

### Cross-Browser Testing

**Minimum Browser Support**:
- Chrome (last 2 versions)
- Safari (last 2 versions)
- Firefox (last 2 versions)
- Edge (last 2 versions)
- Safari iOS (last 2 versions)
- Chrome Android (last 2 versions)

**Test Cases**:
- [ ] Typography renders correctly
- [ ] Colors display accurately
- [ ] Border radius appears rounded
- [ ] Shadows render properly
- [ ] Transitions are smooth
- [ ] Touch targets work on mobile

### Responsive Testing

**Test Devices**:
- iPhone SE (375px)
- iPhone 13 Pro (390px)
- iPad (768px)
- Desktop (1280px, 1920px)

**Test Points**:
- [ ] Layout doesn't break at any size
- [ ] Text remains readable (no tiny fonts)
- [ ] Buttons remain tappable
- [ ] Images scale appropriately
- [ ] Horizontal scrolling doesn't occur

### Performance Testing

**Metrics to Monitor**:
- **LCP** (Largest Contentful Paint): < 2.5s
- **FID** (First Input Delay): < 100ms
- **CLS** (Cumulative Layout Shift): < 0.1

**Optimization Checklist**:
- [ ] Fonts loaded efficiently (`font-display: swap`)
- [ ] Images optimized (WebP, correct sizes)
- [ ] CSS minified in production
- [ ] Unused CSS removed
- [ ] Design tokens don't cause flash of unstyled content

---

## Common Implementation Patterns

### Task Card (Complete Example)

```html
<div class="task-card">
  <label class="task-card-checkbox">
    <input type="checkbox" class="checkbox-input">
    <span class="checkbox-custom"></span>
  </label>

  <div class="task-card-content">
    <h3 class="task-card-title">Clean the Kitchen</h3>
    <p class="task-card-description">Wipe down counters and organize</p>

    <div class="task-card-meta">
      <span class="task-time">
        <svg class="icon-clock" width="16" height="16"><!-- clock icon --></svg>
        2:00 PM
      </span>
      <span class="task-tag tag-household">Household</span>
    </div>
  </div>
</div>
```

```css
.task-card {
  display: flex;
  align-items: flex-start;
  gap: var(--spacing-md);
  padding: var(--spacing-md);
  background: var(--color-bg-surface);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-md);
  transition: box-shadow var(--transition-fast) var(--easing-standard);
}

.task-card:hover {
  box-shadow: var(--shadow-lg);
}

.task-card-checkbox {
  flex-shrink: 0;
  margin-top: 2px; /* Optical alignment with title */
}

.task-card-content {
  flex: 1;
  min-width: 0; /* Allows text truncation */
}

.task-card-title {
  font-size: var(--font-size-body-large);
  font-weight: var(--font-weight-semibold);
  color: var(--color-text-primary);
  margin: 0 0 var(--spacing-xs) 0;
}

.task-card-description {
  font-size: var(--font-size-body-small);
  color: var(--color-text-secondary);
  margin: 0 0 var(--spacing-sm) 0;
}

.task-card-meta {
  display: flex;
  align-items: center;
  gap: var(--spacing-sm);
  flex-wrap: wrap;
}

.task-time {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  font-size: var(--font-size-caption);
  color: var(--color-text-secondary);
}

.task-tag {
  display: inline-block;
  padding: 2px 12px;
  border-radius: var(--radius-full);
  font-size: 11px;
  font-weight: var(--font-weight-medium);
}

.tag-household {
  background: rgba(224, 120, 86, 0.12);
  color: var(--color-primary-terracotta);
}
```

---

## Troubleshooting

### Fonts Not Loading

**Issue**: Fonts appear as system default.

**Solutions**:
1. Check font URL is correct
2. Verify CORS headers if self-hosting
3. Check browser console for 404 errors
4. Ensure `font-display: swap` is set

### Colors Look Wrong

**Issue**: Colors don't match design mockups.

**Solutions**:
1. Verify design tokens CSS is loaded (check browser DevTools)
2. Check for CSS specificity conflicts
3. Ensure hex codes match exactly
4. Calibrate monitor if needed

### Spacing Feels Off

**Issue**: Components don't have expected spacing.

**Solutions**:
1. Use browser DevTools to inspect computed values
2. Check for conflicting margin/padding
3. Verify 8px grid alignment
4. Look for global CSS resets affecting spacing

### Touch Targets Too Small

**Issue**: Buttons hard to tap on mobile.

**Solutions**:
1. Add `min-width: 44px; min-height: 44px;`
2. Increase padding if visual size is correct
3. Use transparent padding to expand tap area
4. Test on actual devices, not just browser resize

---

## Resources

### Design Files
- All SVG assets: `/mockup/logos/`, `/mockup/components/`, `/mockup/screens/`
- Brand guide: `/mockup/documentation/brand-identity-guide.md`
- Design rationale: `/mockup/documentation/design-rationale.md`
- Design tokens: `/mockup/documentation/design-tokens.css`

### External Tools
- **Inter font**: https://rsms.me/inter/
- **Archivo font**: https://fonts.google.com/specimen/Archivo
- **Color contrast checker**: https://webaim.org/resources/contrastchecker/
- **Accessibility checker**: https://wave.webaim.org/

### Further Reading
- WCAG 2.1 Guidelines: https://www.w3.org/WAI/WCAG21/quickref/
- Mobile Touch Targets: https://www.w3.org/WAI/WCAG21/Understanding/target-size.html
- Design Tokens W3C Spec: https://design-tokens.github.io/community-group/format/

---

## Support & Feedback

For questions about implementing the Homefy design system, refer to:
1. This implementation guide
2. Brand identity guide for visual specifications
3. Design rationale for understanding "why" decisions were made

**Remember**: The design system exists to create consistency and efficiency. When in doubt, use existing components and patterns rather than inventing new ones.

---

**Document Version**: 1.0
**Last Updated**: November 7, 2025
**Maintained By**: Homefy Design Team
