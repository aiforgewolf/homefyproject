## Manual Accessibility Testing Checklist

Comprehensive manual testing checklist for WCAG 2.1 AA compliance.

**Tester**: ________________
**Date**: ________________
**Browser**: ________________
**Assistive Tech**: ________________

---

## 1. Keyboard Navigation

### General Keyboard Access
- [ ] All interactive elements are keyboard accessible
- [ ] Tab order is logical and follows visual flow
- [ ] Focus indicator is clearly visible on all elements
- [ ] No keyboard traps (can navigate in and out of all components)
- [ ] Skip links provided for main content

### Specific Pages
- [ ] Login page: Can tab through all form fields and submit
- [ ] Dashboard: Can navigate all widgets and links
- [ ] Documents: Can navigate list, filters, and upload
- [ ] Tasks: Can create, edit, complete tasks via keyboard
- [ ] Expenses: Can add, edit, delete expenses via keyboard
- [ ] Calendar: Can navigate dates and events via keyboard

### Keyboard Shortcuts
- [ ] Tab: Moves focus forward
- [ ] Shift+Tab: Moves focus backward
- [ ] Enter: Activates buttons and links
- [ ] Space: Activates buttons and checkboxes
- [ ] Escape: Closes modals and dropdowns
- [ ] Arrow keys: Navigate lists and menus

---

## 2. Screen Reader Testing

Test with:
- macOS: VoiceOver (Cmd+F5)
- Windows: NVDA or JAWS
- Mobile: TalkBack (Android) or VoiceOver (iOS)

### General Screen Reader Support
- [ ] All images have alt text (or aria-label if decorative)
- [ ] Page title is descriptive
- [ ] Headings are properly nested (H1 → H2 → H3)
- [ ] Form fields have associated labels
- [ ] Error messages are announced
- [ ] Success messages are announced
- [ ] Loading states are announced
- [ ] Dynamic content changes are announced (aria-live)

### Specific Components
- [ ] Navigation menu: Landmarks properly identified
- [ ] Forms: Field labels read correctly
- [ ] Buttons: Purpose is clear from label
- [ ] Links: Destination is clear from text
- [ ] Tables: Headers properly associated with cells
- [ ] Modals: Focus moves to modal, trapped, announced
- [ ] Dropdowns: Expanded/collapsed state announced
- [ ] Checkboxes/Radio: State announced (checked/unchecked)

### Screen Reader Navigation
- [ ] Headings list is logical (Rotor/Elements List)
- [ ] Landmarks are properly labeled (main, nav, aside, etc.)
- [ ] Form fields can be navigated by label
- [ ] Links list is useful and descriptive

---

## 3. Visual Accessibility

### Color Contrast
- [ ] Text has minimum 4.5:1 contrast (normal text)
- [ ] Large text has minimum 3:1 contrast (18pt+ or 14pt+ bold)
- [ ] UI components have 3:1 contrast
- [ ] Focus indicators have 3:1 contrast
- [ ] Error messages meet contrast requirements
- [ ] Disabled elements are visually distinguishable

Test with: Chrome DevTools Color Picker, WebAIM Contrast Checker

### Color Independence
- [ ] Information not conveyed by color alone
- [ ] Form errors indicated by icon + text (not just red border)
- [ ] Charts/graphs have patterns or labels
- [ ] Links distinguishable without color (underline)
- [ ] Status indicators have text or icons

### Zoom and Reflow
- [ ] Page usable at 200% zoom
- [ ] No horizontal scrolling at 200% zoom (320px width)
- [ ] Content reflows properly on narrow viewports
- [ ] Text remains readable when zoomed
- [ ] No content cut off or overlapping

### Text Spacing
- [ ] Can increase line height to 1.5x
- [ ] Can increase paragraph spacing to 2x
- [ ] Can increase letter spacing to 0.12x
- [ ] Can increase word spacing to 0.16x
- [ ] No loss of content or functionality

---

## 4. Forms and Input

### Form Labels
- [ ] All inputs have visible labels
- [ ] Labels properly associated (for/id or aria-labelledby)
- [ ] Required fields indicated (text + asterisk)
- [ ] Optional fields indicated if needed
- [ ] Placeholder text not used as sole label

### Form Validation
- [ ] Errors announced to screen readers
- [ ] Error messages are clear and specific
- [ ] Errors appear near relevant field
- [ ] Form can be submitted after fixing errors
- [ ] Success confirmation announced

### Input Types
- [ ] Appropriate input types used (email, tel, number)
- [ ] Date pickers are keyboard accessible
- [ ] File uploads show selected file name
- [ ] Multi-select controls clearly indicate selected items

---

## 5. Images and Media

### Images
- [ ] Decorative images have empty alt="" or aria-hidden
- [ ] Informative images have descriptive alt text
- [ ] Complex images (charts) have long description
- [ ] Icon buttons have aria-label
- [ ] Image links have alt text describing destination

### Video/Audio
- [ ] Videos have captions
- [ ] Audio has transcripts
- [ ] Media players are keyboard accessible
- [ ] Auto-play can be paused

---

## 6. Navigation and Structure

### Landmarks
- [ ] Page has main landmark
- [ ] Navigation in nav landmark
- [ ] Header in header landmark
- [ ] Footer in footer landmark
- [ ] Complementary content in aside

### Headings
- [ ] Page has single H1
- [ ] Heading hierarchy is logical (no skipped levels)
- [ ] Headings describe section content
- [ ] Empty headings are avoided

### Links
- [ ] Link purpose clear from text alone
- [ ] "Click here" and "Read more" avoided (or have context)
- [ ] Current page indicated in navigation
- [ ] External links indicated
- [ ] Links opening new windows/tabs announced

---

## 7. Interactive Components

### Modals/Dialogs
- [ ] Focus moves to modal when opened
- [ ] Focus trapped within modal
- [ ] Can close with Escape key
- [ ] Focus returns to trigger when closed
- [ ] Modal has role="dialog"
- [ ] Modal has aria-label or aria-labelledby

### Dropdowns/Menus
- [ ] Keyboard accessible (arrow keys to navigate)
- [ ] Expanded/collapsed state indicated
- [ ] aria-expanded used
- [ ] Selected item indicated
- [ ] Can close with Escape

### Tabs
- [ ] Tab list has role="tablist"
- [ ] Tabs have role="tab"
- [ ] Tab panels have role="tabpanel"
- [ ] Arrow keys navigate between tabs
- [ ] Selected tab indicated (aria-selected)

### Tooltips
- [ ] Keyboard accessible (focus trigger shows tooltip)
- [ ] Dismissible (Escape key)
- [ ] Not reliant on hover only
- [ ] aria-describedby associates tooltip with trigger

---

## 8. Mobile Accessibility

### Touch Targets
- [ ] Minimum 44x44 CSS pixels
- [ ] Adequate spacing between targets
- [ ] Easy to tap without accidentally hitting adjacent targets

### Gestures
- [ ] All functionality available without complex gestures
- [ ] Swipe actions have alternative (buttons)
- [ ] Pinch-to-zoom not disabled

### Orientation
- [ ] Works in portrait and landscape
- [ ] Content not locked to single orientation

---

## 9. Content Accessibility

### Language
- [ ] Page language set (lang attribute)
- [ ] Language changes marked (lang attribute)
- [ ] Plain language used (reading level appropriate)

### Text
- [ ] Line length not too long (<80 characters)
- [ ] Text not justified (left-aligned)
- [ ] Adequate line spacing (1.5x minimum)
- [ ] Text can be resized without assistive technology

### Instructions
- [ ] Don't rely on sensory characteristics ("click the green button")
- [ ] Instructions are clear and specific
- [ ] Examples provided where helpful

---

## 10. Error Prevention and Recovery

### Error Prevention
- [ ] Confirmation for destructive actions (delete)
- [ ] Ability to undo actions
- [ ] Form data retained on error
- [ ] Clear instructions before submission

### Timeouts
- [ ] User warned before timeout
- [ ] Ability to extend session
- [ ] No unexpected timeouts

### Focus Management
- [ ] Focus not lost on page updates
- [ ] Focus moved logically after deletion
- [ ] Focus indicated when page loads

---

## Testing Tools Used

- [ ] Automated: axe DevTools
- [ ] Automated: Lighthouse
- [ ] Automated: WAVE
- [ ] Screen Reader: VoiceOver
- [ ] Screen Reader: NVDA
- [ ] Screen Reader: JAWS
- [ ] Keyboard only (no mouse)
- [ ] Browser zoom (200%)
- [ ] High contrast mode
- [ ] Color blindness simulator

---

## Issues Found

| Page/Component | Issue | WCAG Criterion | Severity | Status |
|----------------|-------|----------------|----------|--------|
| | | | | |
| | | | | |
| | | | | |

---

## Overall Assessment

**Compliance Level**:
- [ ] WCAG 2.1 A
- [ ] WCAG 2.1 AA
- [ ] WCAG 2.1 AAA

**Critical Issues**: _____
**High Issues**: _____
**Medium Issues**: _____
**Low Issues**: _____

**Ready for Release**: [ ] Yes [ ] No

**Notes**:
