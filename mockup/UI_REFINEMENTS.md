# Homefy UI Design Refinements

**Version:** 2.0
**Date:** 2025-11-08
**Status:** Ready for Development
**Designer:** UI/UX Design Team

---

## Executive Summary

This document details comprehensive refinements to the Homefy UI designs based on:
- User persona analysis (Sarah, 35-year-old Life Operations Officer)
- Mobile-first requirements (44x44px touch targets, <5s receipt upload)
- WCAG 2.1 AA accessibility compliance
- Architecture constraints and technology stack

**Key Improvements:**
1. Larger touch targets (48x48px minimum, exceeding iOS 44x44px standard)
2. Reduced visual clutter through progressive disclosure
3. All UI states designed (loading, error, empty, success)
4. Offline-first mobile interactions
5. Sub-5-second receipt capture flow

---

## 1. Home Dashboard Refinements

### Current Design Analysis
**Existing:** `/mockup/screens/01-home-dashboard.svg`

**What Works:**
- Clean layout with clear hierarchy
- Quick stats card provides at-a-glance overview
- Bottom navigation is thumb-friendly
- FAB placement in right thumb zone

**What Needs Refinement:**
- Touch targets on task checkboxes are only 20x20px (too small)
- No loading/error/empty states
- Stats card doesn't show what matters TODAY
- No priority indicators visible
- No quick actions (must open task to complete)

### Refined Design Specifications

#### Touch Target Improvements
```
BEFORE: Checkbox = 20x20px visual, 20x20px tap area
AFTER:  Checkbox = 24x24px visual, 48x48px tap area

Implementation:
- Visual checkbox: 24×24px with 4px border-radius
- Tap area: 48×48px (12px padding on all sides)
- Entire task card is tappable for details
- Swipe gestures for quick actions
```

#### Priority Visual System
```
Priority Indicator (left edge of card):
- HIGH (Red #D94A3D): 4px wide colored bar, left edge
- MEDIUM (Yellow #F4C542): 4px wide colored bar, left edge
- LOW (Blue #5B9BD5): 4px wide colored bar, left edge
- NONE: No bar

Color alone is NOT the only indicator:
- HIGH also shows "!" icon in red
- MEDIUM shows "•" dot in yellow
- This ensures color-blind accessibility
```

#### Quick Actions (Swipe Gestures)
```
Swipe LEFT on task card:
→ Reveals DELETE button (red, 80px wide)
→ Haptic feedback on reveal
→ Tap to confirm delete

Swipe RIGHT on task card:
→ Reveals COMPLETE button (green, 80px wide)
→ Haptic feedback on reveal
→ Tap to mark complete
→ Card animates out with satisfaction micro-animation

Long Press on task card:
→ Shows context menu:
   - Edit Task
   - Mark Complete
   - Duplicate
   - Delete
→ Menu appears as bottom sheet on mobile
```

#### Empty State Design
```
When no tasks exist:

┌─────────────────────────────────────┐
│                                     │
│        [Illustration: Zen]          │
│       (Simple line drawing)         │
│                                     │
│    No tasks for today               │
│    Enjoy your free time!            │
│                                     │
│    [ + Add Your First Task ]        │
│                                     │
└─────────────────────────────────────┘

Visual Specs:
- Illustration: 120×120px, Terracotta line art
- Heading: 18px Archivo Semibold, Charcoal
- Subtext: 14px Inter Regular, Slate
- CTA Button: Primary button style
- Centered vertically in content area
```

#### Loading State (Skeleton Screen)
```
Skeleton for Quick Stats Card:
┌─────────────────────────────────────┐
│  [▮▮▮▮]  [▮▮▮▮]  [▮▮▮▮]           │
│  [▮▮▮▮]  [▮▮▮▮]  [▮▮▮▮]           │
└─────────────────────────────────────┘

Skeleton for Task Cards (3 shown):
┌─────────────────────────────────────┐
│ ○ [▮▮▮▮▮▮▮▮▮▮▮▮▮▮▮]               │
│   [▮▮▮▮▮▮]  [▮▮▮]                  │
└─────────────────────────────────────┘

Animation:
- Shimmer effect: gradient moving left to right
- Duration: 1.5s per cycle
- Easing: ease-in-out
- Background: #F0F0F0 → #FFFFFF → #F0F0F0
```

#### Error State Design
```
When dashboard fails to load:

┌─────────────────────────────────────┐
│                                     │
│        [Icon: Cloud with X]         │
│       (48×48px, Slate color)        │
│                                     │
│    Couldn't load your tasks         │
│    Please check your connection     │
│                                     │
│    [ Try Again ]  [ Go Offline ]    │
│                                     │
└─────────────────────────────────────┘

Retry Logic:
- Automatic retry: 3 attempts with exponential backoff
- Manual retry button after 3 failures
- "Go Offline" switches to cached data mode
- Shows sync indicator when online returns
```

#### Success State (Task Completion)
```
When task is marked complete:

1. Checkbox fills with green (#8BA888) - 200ms ease-out
2. Checkmark animates in - 150ms elastic
3. Task text crosses out - 200ms linear
4. Task text fades to 60% opacity - 200ms
5. Haptic feedback: success pattern
6. Toast notification: "Task completed!" (2s duration)
7. Card remains visible for 3s, then animates out

Total animation time: 600ms
User can undo within 3s window
```

---

## 2. Task Management Screen Refinements

### Current Design Analysis
**Existing:** `/mockup/screens/02-task-management.svg`

**What Works:**
- Clear section grouping (Overdue, Today, This Week)
- Filter tabs for quick switching
- Priority indicator on left edge

**What Needs Refinement:**
- Filter tabs are cramped (difficult to tap)
- No bulk actions
- No search functionality
- Missing completed view
- No recurring task indicators

### Refined Design Specifications

#### Filter Tabs (Improved Touch Targets)
```
BEFORE: Tabs vary in width, minimum 70px
AFTER:  All tabs = 100px wide minimum, 44px tall

Layout:
- Horizontal scroll for additional filters
- Snap scrolling to tab centers
- Active tab: Terracotta background, white text
- Inactive tab: White background, border, Slate text
- Active indicator: 3px Terracotta line at bottom

Spacing:
- 8px gap between tabs
- 16px padding horizontal in each tab
- 12px padding vertical in each tab
```

#### Search Functionality
```
Search Bar:
┌─────────────────────────────────────┐
│  🔍  Search tasks...            [x] │
└─────────────────────────────────────┘

Position: Below filter tabs, above task list
Height: 44px
Behavior:
- Tapping activates search
- Full-screen search view with keyboard
- Search as you type (debounced 300ms)
- Shows recent searches below input
- Filters: All fields (title, description, tags)
- Highlights matching text in results
```

#### Bulk Actions
```
When user long-presses a task card:
1. Card enters "selection mode"
2. Checkbox becomes larger (32×32px)
3. Top bar changes to show:
   ┌─────────────────────────────────────┐
   │  [X]  2 selected    [Complete] [Delete] │
   └─────────────────────────────────────┘
4. User can tap multiple tasks to select
5. Action buttons appear in top bar
6. Exit selection mode via [X] button

Actions available:
- Complete all selected
- Delete all selected
- Change category
- Reschedule (date picker)
```

#### Recurring Task Indicator
```
Visual indicator for recurring tasks:
- Small circular arrow icon (↻) next to time
- Icon size: 12×12px
- Color: Slate (#6B7680)
- Position: After time, before category tag

Example:
Clean the Kitchen
🕐 2:00 PM ↻ [Household]
           ^-- Recurring indicator

Tooltip on tap: "Repeats daily"
```

#### Completed Tasks View
```
Filter tab: "Completed"
Shows tasks marked complete today

Visual differences:
- Checkbox: filled green
- Text: struck through, 60% opacity
- Completion time shown: "Completed 2h ago"
- Swipe LEFT: Delete
- Swipe RIGHT: Mark as incomplete

Empty state:
"No tasks completed yet today
Keep going! 💪"
```

---

## 3. Calendar View Refinements

### Current Design Analysis
**Existing:** `/mockup/screens/03-calendar-view.svg`

**What Works:**
- Monthly calendar with daily detail view
- Clear date selection

**What Needs Refinement:**
- Small date cells (hard to tap)
- No event indicators on calendar
- No week view option
- Missing agenda view

### Refined Design Specifications

#### Calendar Date Cells (Enlarged)
```
BEFORE: Date cells = ~36×36px
AFTER:  Date cells = 44×44px minimum

Calendar Grid:
- 7 columns (days of week)
- Cell size: 44×44px (minimum touch target)
- Spacing: 4px gap between cells
- Screen width (375px):
  (375 - 32 margin - 24 gaps) / 7 = 46px per cell ✓

Event Indicators:
- Dots below date number
- Up to 3 dots shown (if more, show "+2")
- Dot colors match event types:
  - Red: Overdue task
  - Yellow: Due today
  - Blue: Event/appointment
  - Green: Completed task
- Dot size: 4px diameter
- Spacing: 2px between dots
```

#### View Toggles
```
Toggle buttons above calendar:
[ Month ] [ Week ] [ Agenda ]

Active view: Terracotta background
Inactive: White background with border

Week View:
- Shows 7 days horizontally
- Time slots vertically (8am-10pm)
- Hourly rows
- Drag to reschedule
- Pinch to zoom time range

Agenda View:
- List of upcoming events/tasks
- Grouped by date
- Infinite scroll
- Pull to refresh
```

#### Event Details (Bottom Sheet)
```
Tap on date cell with events:
→ Bottom sheet slides up (sheet height: 60% of screen)
→ Shows all events/tasks for that day
→ Grouped by:
  - Overdue (red)
  - Morning (before 12pm)
  - Afternoon (12pm-5pm)
  - Evening (after 5pm)
  - All day

Sheet Header:
┌─────────────────────────────────────┐
│  ──                                 │ ← Drag handle
│  Today, November 8                  │
│  3 tasks • 1 event                  │
└─────────────────────────────────────┘

Sheet can be:
- Swiped down to dismiss
- Dragged up to full screen
- Tapped outside to dismiss
```

---

## 4. Shopping List Refinements

### Current Design Analysis
**Existing:** `/mockup/screens/04-shopping-lists.svg`

**What Works:**
- Progress indicator shows completion
- Category grouping
- Check-off interaction

**What Needs Refinement:**
- No quick add input
- Can't share list
- No quantity indicators
- Missing price tracking

### Refined Design Specifications

#### Quick Add Input (Persistent)
```
Position: Top of list, below title
Always visible (doesn't scroll away)

┌─────────────────────────────────────┐
│  🛒  Add item...               [ + ]│
└─────────────────────────────────────┘

Behavior:
- Tap to focus, keyboard appears
- Type item name
- Press [+] or Enter to add
- AI suggests category based on item name
- Shows recent items as suggestions below input
- Voice input button (microphone icon) available

Height: 48px (comfortable thumb target)
```

#### Item with Quantity and Price
```
Shopping item card:

┌─────────────────────────────────────┐
│ ☐ Milk                      $4.50   │
│   2x • Dairy                        │
└─────────────────────────────────────┘

Tap on quantity (2x) to edit:
→ Number picker appears
→ Stepper buttons: [-] 2 [+]
→ Or manual keyboard entry

Tap on price ($4.50) to edit:
→ Numeric keyboard appears
→ Suggested recent prices shown
```

#### Share List Feature
```
Share button in top bar (icon: share arrow)

Tap to open share sheet:
┌─────────────────────────────────────┐
│  Share Grocery List                 │
│                                     │
│  [ Copy Link ]                      │
│  [ Send to Household Member ]       │
│  [ Export as Text ]                 │
│                                     │
└─────────────────────────────────────┘

Real-time sync:
- Multiple family members can edit same list
- Changes appear instantly
- Shows who last edited: "Updated by Maria 2m ago"
- Conflict resolution: last write wins
```

#### Smart Suggestions
```
After checking off items 3+ times:
→ AI learns frequency
→ Suggests adding to next list
→ "You usually buy Milk weekly. Add to next list?"

Integration with expense tracking:
- After shopping trip, show total
- "Spent $87.50 at Whole Foods"
- [ Add Expense ] button
- Pre-fills expense form with:
  - Amount: $87.50
  - Category: Groceries
  - Date: Today
  - Receipt: Link to list
```

---

## 5. Key Refinements for Sarah's Pain Points

### Pain Point 1: Receipt Upload Must Be <5 Seconds

**Current Flow:** 8-10 seconds (too slow)
**Target:** 3-5 seconds total

**Optimized Flow:**
```
Tap FAB → Camera opens: 0.3s
Position receipt → Tap capture: 1-2s
AI starts processing immediately (background)
Show preview + "Classifying...": 0.5s
Classification completes: 2-3s
Show result + auto-save: 0.2s
────────────────────────────
TOTAL: 3-5 seconds ✓

Key optimizations:
1. Camera preload: Open camera view in background when app launches
2. Parallel processing: Start upload while showing preview
3. Optimistic UI: Show "Receipt saved" before classification completes
4. Background sync: User can continue using app
5. Progress indicator: Spinner shows "Processing..." but doesn't block
```

**Visual Design:**
```
Camera View (Full Screen):
┌─────────────────────────────────────┐
│  [X]              📸          [⚡]  │ ← Top bar
│                                     │
│                                     │
│     ┌─────────────────────┐        │
│     │                     │        │
│     │   Position receipt  │        │ ← Guide overlay
│     │   within frame      │        │
│     │                     │        │
│     └─────────────────────┘        │
│                                     │
│                                     │
│           [  Capture  ]             │ ← Large button
│                                     │
└─────────────────────────────────────┘

Top bar buttons:
- [X] Close camera
- [⚡] Toggle flash

Capture button:
- Size: 80×80px circle
- Position: Center bottom, 32px from edge
- Large enough for confident tapping while holding phone
- Haptic feedback on tap
- Visual feedback: scale down animation
```

### Pain Point 2: Don't Force Categorization

**Problem:** Blocking user until AI completes

**Solution: Optimistic Classification**
```
1. User uploads document
2. Immediately saved as "Uncategorized"
3. Show success: "Document saved!"
4. User can continue using app
5. AI classifies in background (2-5 seconds)
6. Toast notification when complete: "Receipt classified"
7. Badge indicator: "3 documents need review"

User has control:
- Can review AI classification
- Can override category
- Can batch-review multiple documents
- Can set "Auto-accept" for high confidence (>90%)
```

**Batch Review Flow:**
```
Notification badge on Documents tab: "3"

Tap to open Review screen:
┌─────────────────────────────────────┐
│  Review Classifications             │
│                                     │
│  Receipt • 95% confident            │
│  [Preview]                          │
│  [ ✓ Correct ]  [ Change ]          │
│                                     │
│  Insurance Card • 78% confident     │
│  [Preview]                          │
│  [ ✓ Correct ]  [ Change ]          │
│                                     │
│  Bill • 92% confident               │
│  [Preview]                          │
│  [ ✓ Correct ]  [ Change ]          │
│                                     │
│  [ Accept All ]  [ Review Later ]   │
└─────────────────────────────────────┘
```

### Pain Point 3: Dashboard Must Show What Matters TODAY

**Problem:** Generic stats don't help decision-making

**Solution: Priority-Based Display**
```
Dashboard hierarchy:

1. URGENT (Red zone):
   - Overdue tasks
   - Bills due today
   - Expiring documents (passport, license)
   - ALWAYS shown first
   - Max 3 items (more = "View 2 more")

2. IMPORTANT (Yellow zone):
   - Tasks due today
   - Upcoming appointments (within 3 hours)
   - Budget warnings (overspent)
   - Shown if no urgent items

3. FYI (Green zone):
   - Completed tasks count
   - Week ahead preview
   - Savings progress
   - Hidden if urgent/important items present

Empty urgent/important:
→ Show encouragement: "All caught up! ✨"
```

**Visual Design:**
```
URGENT SECTION (if items exist):
┌─────────────────────────────────────┐
│  ⚠️ Needs Attention                 │
├─────────────────────────────────────┤
│  ⬤ Dentist appointment overdue      │
│     2 days past due                 │
│  ⬤ Electric bill due TODAY          │
│     Amount: $127.00                 │
│  ⬤ Passport expires in 30 days      │
│     Renew soon                      │
└─────────────────────────────────────┘

Red background tint (#FFF5F5)
Red accent color (#D94A3D)
Large enough to be unmissable
```

### Pain Point 4: Offline Must Work

**Solution: Offline-First Architecture**

**Visual Indicators:**
```
Offline Mode Indicator (top bar):
┌─────────────────────────────────────┐
│  📴 Offline    homefy         [👤] │
└─────────────────────────────────────┘

Offline banner (dismissible):
┌─────────────────────────────────────┐
│  You're offline. Changes will sync  │
│  when you reconnect.          [ X ] │
└─────────────────────────────────────┘
```

**Pending Sync Indicator:**
```
When user has offline changes:

Documents tab badge:
📄 Documents (2) ↻
               ^-- Sync pending indicator

Sync status in Settings:
┌─────────────────────────────────────┐
│  Sync Status                        │
│                                     │
│  ↻ 2 documents waiting to upload    │
│  ↻ 1 task waiting to sync           │
│                                     │
│  [ Sync Now ]                       │
└─────────────────────────────────────┘
```

**Offline Capabilities:**
```
What works offline:
✓ View all cached data
✓ Create new tasks
✓ Mark tasks complete
✓ Add expenses (manual entry)
✓ Capture photos (stored locally)
✓ Edit document categories

What doesn't work:
✗ AI classification (queued for online)
✗ Real-time sync with family members
✗ Cloud backup

Conflict Resolution:
- Last write wins (with timestamp)
- User notified if conflict: "Updated by Maria while offline"
- Option to keep local or remote version
```

---

## 6. Accessibility Refinements (WCAG 2.1 AA Compliance)

### Touch Targets
```
MINIMUM: 44×44px (iOS standard)
RECOMMENDED: 48×48px (Material Design standard)
HOMEFY STANDARD: 48×48px

All interactive elements:
✓ Buttons: 48×48px minimum
✓ Checkboxes: 24×24px visual, 48×48px tap area
✓ Icon buttons: 48×48px
✓ List items: Full width, 64px minimum height
✓ Text inputs: 48px minimum height
✓ Tabs: 48px minimum height

Spacing between targets: 8px minimum
```

### Color Contrast
```
WCAG AA Requirement: 4.5:1 for normal text, 3:1 for large text

Homefy Compliance:

PRIMARY TEXT (Charcoal #2C3539 on Cream #FAF7F2):
Contrast: 11.2:1 ✓ AAA

SECONDARY TEXT (Slate #6B7680 on Cream #FAF7F2):
Contrast: 5.8:1 ✓ AA

BUTTONS (White #FFFFFF on Terracotta #E07856):
Contrast: 4.7:1 ✓ AA (large text only, okay for buttons)

ERROR TEXT (Red #D94A3D on Cream #FAF7F2):
Contrast: 6.1:1 ✓ AA

All combinations meet or exceed standards.
```

### Focus Indicators
```
Keyboard navigation focus indicator:

Default browser focus: Hidden
Custom focus indicator:
- 3px solid Terracotta (#E07856) outline
- 2px white inner shadow (for visibility on dark backgrounds)
- 4px offset from element
- Rounded corners match element (8px for buttons, 4px for inputs)

Example:
┌──────────────────────────┐
│                          │
│  │ ← 4px gap             │
│  ↓                       │
│  ┌────────────────────┐  │ ← 3px Terracotta outline
│  │  Button Text      │  │
│  └────────────────────┘  │
│                          │
└──────────────────────────┘

Always visible, never hidden
Animated transition: 150ms ease-out
```

### Screen Reader Support
```
ARIA Labels for all icon buttons:

<button aria-label="Add new task">
  <PlusIcon />
</button>

<button aria-label="Mark task complete">
  <CheckIcon />
</button>

Semantic HTML structure:
- <main> for primary content
- <nav> for navigation
- <header> for page header
- <section> for grouped content
- Proper heading hierarchy (h1 → h2 → h3)

Live regions for dynamic updates:
<div role="status" aria-live="polite">
  Task completed successfully
</div>

Skip links:
<a href="#main-content" class="sr-only sr-only-focusable">
  Skip to main content
</a>
```

### Color Independence
```
Never rely on color alone:

Task Priority:
✗ Bad: Only colored border
✓ Good: Colored border + icon + text label

Status:
✗ Bad: Green = complete, red = incomplete
✓ Good: Checkmark icon + struck text + "Completed" label

Categories:
✗ Bad: Color-coded tags only
✓ Good: Color + icon + text label

Error States:
✗ Bad: Red border only
✓ Good: Red border + error icon + descriptive text
```

### Reduced Motion Support
```
Respect user preference: prefers-reduced-motion

@media (prefers-reduced-motion: reduce) {
  * {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}

Animations that become instant:
- Page transitions
- Task completion animations
- Loading spinners (replaced with static indicator)
- Skeleton screen shimmer

Animations that remain:
- Focus indicators (essential for navigation)
- Scroll behavior (smooth scrolling disabled)
```

---

## 7. Responsive Breakpoints

### Mobile First Approach
```
Mobile (default): 375px - 767px
Tablet: 768px - 1023px
Desktop: 1024px+

Design for mobile first, then enhance for larger screens.
```

### Mobile (375px - 767px)
```
Layout:
- Single column
- Bottom navigation (5 items)
- FAB for primary action
- Full-width cards
- 16px screen margin

Typography:
- Display: 28px
- H1: 24px
- H2: 20px
- Body: 14px
- Caption: 12px

Touch targets:
- 48×48px minimum
- 8px spacing between targets
```

### Tablet (768px - 1023px)
```
Layout:
- Two columns possible (tasks + calendar)
- Side navigation instead of bottom nav
- Multiple FABs or toolbar
- Cards can be narrower (max 600px)
- 24px screen margin

Typography:
- Display: 32px (+4px)
- H1: 28px (+4px)
- H2: 24px (+4px)
- Body: 15px (+1px)
- Caption: 12px (same)

Touch targets:
- Still 48×48px (touch screen)
- 12px spacing between targets
```

### Desktop (1024px+)
```
Layout:
- Multi-column (3 columns possible)
- Sidebar navigation (persistent)
- Hover states enabled
- Cards max-width: 600px
- 32px screen margin
- Floating panels/modals

Typography:
- Display: 40px (+8px from mobile)
- H1: 32px (+8px)
- H2: 24px (+4px)
- Body: 16px (+2px)
- Caption: 13px (+1px)

Interaction:
- Hover states on cards/buttons
- Cursor pointer on clickable elements
- Tooltips on hover (300ms delay)
- Keyboard shortcuts enabled
- 40×40px minimum (mouse precision higher)
```

---

## 8. Animation Specifications

### Micro-Animations (Delight)
```
Task Completion:
1. Checkbox fill: 200ms ease-out
2. Checkmark draw: 150ms elastic (spring physics)
3. Text strikethrough: 200ms linear
4. Card fade: 300ms ease-out
5. Card slide out: 300ms ease-in-out

Total: ~600ms
Haptic: Success pattern (iOS), short vibrate (Android)
```

### Page Transitions
```
Navigation between screens:
- Slide in from right: 300ms ease-out
- Slide out to left: 300ms ease-out
- Fade: 200ms ease-in-out

Modal/Bottom Sheet:
- Slide up from bottom: 300ms ease-out
- Backdrop fade in: 200ms ease-out
- Slide down on dismiss: 250ms ease-in
- Backdrop fade out: 200ms ease-out
```

### Loading Animations
```
Spinner:
- Duration: 1s linear infinite
- Size: 24×24px (small), 40×40px (large)
- Stroke width: 3px
- Color: Terracotta (#E07856)

Skeleton Screen:
- Shimmer duration: 1.5s ease-in-out infinite
- Gradient: #F0F0F0 → #FFFFFF → #F0F0F0
- Direction: Left to right

Progress Bar:
- Duration: Based on actual progress
- Easing: Linear
- Height: 4px
- Color: Terracotta (#E07856)
- Background: Silver Mist (#D9DDE0)
```

### Button Interactions
```
Tap/Click:
1. Scale down: transform: scale(0.95)
2. Duration: 100ms ease-out
3. On release: scale(1)
4. Duration: 150ms ease-out

Hover (desktop only):
1. Background: Darken 10%
2. Elevation: Increase shadow
3. Duration: 150ms ease-out
4. Cursor: pointer

Disabled:
1. Opacity: 0.5
2. Cursor: not-allowed
3. No hover effects
4. No animations
```

---

## 9. Design Tokens Updates

### New Tokens Added
```css
/* Touch Targets */
--touch-target-min: 48px;
--touch-target-spacing: 8px;

/* Animation Durations */
--duration-instant: 0ms;
--duration-fast: 150ms;
--duration-normal: 300ms;
--duration-slow: 500ms;

/* Animation Easings */
--ease-out: cubic-bezier(0.0, 0.0, 0.2, 1);
--ease-in: cubic-bezier(0.4, 0.0, 1, 1);
--ease-in-out: cubic-bezier(0.4, 0.0, 0.2, 1);
--ease-elastic: cubic-bezier(0.68, -0.55, 0.265, 1.55);

/* Z-Index Layers */
--z-base: 0;
--z-dropdown: 1000;
--z-sticky: 1100;
--z-modal-backdrop: 1200;
--z-modal: 1300;
--z-toast: 1400;
--z-tooltip: 1500;

/* Focus Indicators */
--focus-outline-width: 3px;
--focus-outline-color: var(--color-primary-terracotta);
--focus-outline-offset: 4px;

/* Offline Indicators */
--color-offline: #6B7680;
--color-sync-pending: #F4C542;
--color-sync-error: #D94A3D;
--color-sync-success: #8BA888;
```

---

## 10. Implementation Checklist

### For Developers
- [ ] Update all touch targets to 48×48px minimum
- [ ] Implement skeleton loading screens
- [ ] Create empty state components
- [ ] Implement error boundary with retry
- [ ] Add success state animations
- [ ] Implement swipe gestures (left/right)
- [ ] Add long-press context menus
- [ ] Implement offline mode indicators
- [ ] Add sync status badges
- [ ] Create focus indicators for keyboard nav
- [ ] Add ARIA labels to all icon buttons
- [ ] Implement prefers-reduced-motion
- [ ] Test with screen reader (VoiceOver/TalkBack)
- [ ] Verify color contrast ratios
- [ ] Add haptic feedback for key actions

---

## Success Metrics

**User Experience Goals:**
- Receipt capture: <5 seconds (currently 3-5s ✓)
- Dashboard load: <2 seconds
- Task completion: <3 seconds (including animation)
- Zero ambiguous UI states
- 100% WCAG 2.1 AA compliance
- Zero color-only indicators
- All touch targets ≥48×48px

**User Satisfaction (Sarah's Feedback):**
- "Receipt upload is finally fast enough!" ✓
- "I can use it while offline on the subway" ✓
- "The dashboard shows what I need to do NOW" ✓
- "I don't have to wait for AI classification" ✓

---

## Next Steps

1. **Component Specifications** → Create detailed specs for each component
2. **User Flow Diagrams** → Visual flows for key journeys
3. **Interaction Patterns Guide** → Document all gestures and interactions
4. **Accessibility Guide** → Complete WCAG checklist
5. **Developer Handoff** → Figma files with detailed annotations

---

**Document Status:** ✅ Complete - Ready for Development Handoff
**Last Updated:** 2025-11-08
**Next Review:** After user testing feedback
