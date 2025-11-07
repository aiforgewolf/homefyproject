# Homefy - Additional Screens Overview

This document outlines the design direction for additional key screens in the Homefy ecosystem.

---

## 1. Onboarding Flow

### Purpose
First-time user experience that establishes household structure and sets expectations.

### Screens (5 screens total)

**Screen 1: Welcome**
```
Full-screen illustration:
  - Minimalist home icon (line art style)
  - Primary Sage gradient background

Heading: "Welcome to Homefy"
Subheading: "Your home life, beautifully organized"

CTA: "Get Started" (Primary button)
Skip: "Sign In" (Ghost button)
```

**Screen 2: Household Setup**
```
Illustration: People icons connecting

Heading: "Who's in your household?"
Subheading: "Add family members or housemates"

Input list:
  [+ Add person]
  - Name
  - Relationship (dropdown)
  - Avatar selection

Examples shown:
  - Sarah (You)
  - Tom (Partner)
  - Emma (Child)

CTA: "Continue"
```

**Screen 3: Value Proposition - Tasks**
```
Illustration: Checklist with completed items

Heading: "Never forget the important stuff"
Body: "Create tasks, set reminders, and coordinate with your household"

Visual: Animated checkmarks completing

CTA: "Next"
Progress: 1 of 3 dots
```

**Screen 4: Value Proposition - Calendar**
```
Illustration: Calendar with family avatars

Heading: "See everyone's schedule in one place"
Body: "Coordinate events, appointments, and activities together"

Visual: Events appearing on calendar

CTA: "Next"
Progress: 2 of 3 dots
```

**Screen 5: Permissions & Setup**
```
Heading: "Just a few things to set up"

Permissions list:
  ☐ Notifications (recommended)
    "Get reminders for tasks and events"

  ☐ Calendar access (optional)
    "Sync with your existing calendars"

CTA: "Finish Setup"
Skip: "Skip for now"
```

### Design Notes
- Use Lottie animations for delight (optional)
- Progress dots show position in flow
- All text left-aligned for readability
- Skip option on every screen
- Warm, welcoming tone

---

## 2. Budget / Finance Tracker

### Purpose
Simple expense tracking and budget management for household finances.

### Main Screen Layout
```
┌─────────────────────────────────────┐
│  [←] Budget             [⋮] [+]     │
├─────────────────────────────────────┤
│                                     │
│  March 2025                         │ ← Month selector
│                                     │
│  ┌───────────────────────────────┐ │
│  │ MONTHLY SUMMARY              │ │
│  │                               │ │
│  │ Budget: $3,000                │ │
│  │ Spent:  $2,450                │ │
│  │ Left:   $550                  │ │
│  │                               │ │
│  │ [Progress bar: 82%]           │ │ ← Visual progress
│  │                               │ │
│  └───────────────────────────────┘ │
│                                     │
│  SPENDING BY CATEGORY               │
│  ┌───────────────────────────────┐ │
│  │ 🏠 Household   $850           │ │
│  │ [Progress: 85% of $1000]      │ │
│  └───────────────────────────────┘ │
│  ┌───────────────────────────────┐ │
│  │ 🍕 Food        $680           │ │
│  │ [Progress: 68% of $1000]      │ │
│  └───────────────────────────────┘ │
│  ┌───────────────────────────────┐ │
│  │ 🚗 Transport   $320           │ │
│  │ [Progress: 64% of $500]       │ │
│  └───────────────────────────────┘ │
│                                     │
│  RECENT TRANSACTIONS                │
│  ┌───────────────────────────────┐ │
│  │ 🏪 Grocery Store              │ │
│  │ Mar 11 • Tom • Food           │ │
│  │                        -$85.50│ │
│  └───────────────────────────────┘ │
│  ┌───────────────────────────────┐ │
│  │ ⚡ Electric Company           │ │
│  │ Mar 10 • Auto-pay • Bills     │ │
│  │                       -$120.00│ │
│  └───────────────────────────────┘ │
│                                     │
└─────────────────────────────────────┘
```

### Category Card Specifications
```
Background: #FFFFFF
Border: 1px solid #E8E8E8
Border-left: 4px solid [category-color]
Border-radius: 12px
Padding: 16px

Layout:
  Icon + Category Name
  Font: Inter Semi-Bold, 16px

  Amount Spent / Budget
  Font: Inter Bold, 20px / Regular 16px
  Color: #2C2C2C / #787878

  Progress Bar:
    Height: 6px
    Background: #E8E8E8
    Fill: Category color
    Border-radius: 3px

    Warning (>80%): Fill color → #E8B563
    Over budget (>100%): Fill color → #D47B6A
```

### Quick Add Expense Modal
```
Simplified form:
  Amount: Large input, currency symbol
  Category: Chips (horizontal scroll)
  Paid by: Dropdown (household members)
  Date: Default today
  Notes: Optional

Smart features:
  - Recent categories suggested
  - Recurring expenses detected
  - Split expense option
```

### Design Philosophy
- Informative without shame (no red for overspending—use amber)
- Progress bars show context, not judgment
- Celebrate wins: "Under budget!" messaging
- Privacy: Option to blur amounts

---

## 3. Family / Household Members Screen

### Purpose
Manage household members, roles, permissions, and activity.

### Layout
```
┌─────────────────────────────────────┐
│  [←] Family             [⋮] [+]     │
├─────────────────────────────────────┤
│                                     │
│  THE SMITHS                         │ ← Household name
│  4 members                          │
│                                     │
│  MEMBERS                            │
│  ┌───────────────────────────────┐ │
│  │ [Avatar] Sarah                │ │
│  │          Admin • You          │ │
│  │          15 tasks this week   │ │
│  └───────────────────────────────┘ │
│  ┌───────────────────────────────┐ │
│  │ [Avatar] Tom                  │ │
│  │          Member               │ │
│  │          12 tasks this week   │ │
│  └───────────────────────────────┘ │
│  ┌───────────────────────────────┐ │
│  │ [Avatar] Emma                 │ │
│  │          Child (age 8)        │ │
│  │          5 tasks this week    │ │
│  └───────────────────────────────┘ │
│  ┌───────────────────────────────┐ │
│  │ [Avatar] Max                  │ │
│  │          Child (age 5)        │ │
│  │          2 tasks this week    │ │
│  └───────────────────────────────┘ │
│                                     │
│  + Invite Family Member             │
│                                     │
│  RECENT ACTIVITY                    │
│  Tom completed "Mow lawn"           │
│  2 hours ago                        │
│                                     │
│  Sarah added "Family dinner"        │
│  4 hours ago                        │
│                                     │
└─────────────────────────────────────┘
```

### Member Card Tap → Detail View
```
Profile screen:
  - Avatar (editable)
  - Name, role, birthday
  - Contact info (optional)
  - Task completion stats
  - Recent activity
  - Assigned tasks
  - Upcoming events

Settings:
  - Notification preferences
  - Permissions (view/edit/admin)
  - Color theme (personal)
  - Remove from household
```

---

## 4. Settings Screen

### Layout (Grouped List Style)
```
┌─────────────────────────────────────┐
│  [←] Settings                       │
├─────────────────────────────────────┤
│                                     │
│  ACCOUNT                            │
│  ┌───────────────────────────────┐ │
│  │ Profile                   [>] │ │
│  │ Notifications             [>] │ │
│  │ Privacy                   [>] │ │
│  └───────────────────────────────┘ │
│                                     │
│  HOUSEHOLD                          │
│  ┌───────────────────────────────┐ │
│  │ Family Members            [>] │ │
│  │ Calendars                 [>] │ │
│  │ Categories                [>] │ │
│  └───────────────────────────────┘ │
│                                     │
│  PREFERENCES                        │
│  ┌───────────────────────────────┐ │
│  │ Theme                     [>] │ │
│  │ Language                  [>] │ │
│  │ Date & Time Format        [>] │ │
│  │ Start Week On             [>] │ │
│  └───────────────────────────────┘ │
│                                     │
│  DATA                               │
│  ┌───────────────────────────────┐ │
│  │ Export Data               [>] │ │
│  │ Import Data               [>] │ │
│  │ Backup & Sync             [>] │ │
│  └───────────────────────────────┘ │
│                                     │
│  ABOUT                              │
│  ┌───────────────────────────────┐ │
│  │ Help & Support            [>] │ │
│  │ Privacy Policy            [>] │ │
│  │ Terms of Service          [>] │ │
│  │ Version 1.0.0                 │ │
│  └───────────────────────────────┘ │
│                                     │
│  [Sign Out]                         │ ← Tertiary button
│                                     │
└─────────────────────────────────────┘
```

### Design Notes
- Standard grouped list pattern (iOS style)
- Clear section headers (Overline style)
- Chevron (>) indicates navigation
- Toggles inline for on/off settings
- Sign Out is clearly visible but not destructive styling

---

## 5. Notifications Screen

### Layout
```
┌─────────────────────────────────────┐
│  [←] Notifications          [...]   │
├─────────────────────────────────────┤
│                                     │
│  TODAY                              │
│  ┌───────────────────────────────┐ │
│  │ ● Task due in 1 hour          │ │ ← Unread (dot)
│  │   Complete budget review      │ │
│  │   30 minutes ago              │ │
│  └───────────────────────────────┘ │
│  ┌───────────────────────────────┐ │
│  │   Tom completed task          │ │ ← Read (no dot)
│  │   "Mow lawn"                  │ │
│  │   2 hours ago                 │ │
│  └───────────────────────────────┘ │
│                                     │
│  YESTERDAY                          │
│  ┌───────────────────────────────┐ │
│  │   New event added             │ │
│  │   "Family dinner" - Friday    │ │
│  │   Yesterday at 4:30 PM        │ │
│  └───────────────────────────────┘ │
│                                     │
│  THIS WEEK                          │
│  [Show 5 more]                      │
│                                     │
└─────────────────────────────────────┘
```

### Notification Card
```
Background: #FFFFFF (unread), #F7F7F5 (read)
Border: 1px solid #E8E8E8
Border-radius: 12px
Padding: 16px
Margin: 0 16px 12px

Unread indicator:
  6px dot, Primary Sage color, left edge

Tap: Navigate to related item (task/event)
Swipe: Delete or mark read

Types:
  - Task due reminders (Amber accent)
  - Event reminders (Primary accent)
  - Activity updates (neutral)
  - Mentions/comments (Info blue accent)
```

---

## 6. Empty States Collection

### No Tasks
```
Illustration: Clipboard with checkmark
Size: 160px
Colors: Primary Sage outlines

Heading: "No tasks yet"
Body: "Create your first task to get started"
CTA: "Add Your First Task"
```

### No Events
```
Illustration: Calendar with sunshine
Size: 160px
Colors: Warm Clay + Amber

Heading: "Nothing scheduled"
Body: "Add events to coordinate with your household"
CTA: "Add Event"
```

### No Budget Data
```
Illustration: Piggy bank
Size: 160px
Colors: Warm Clay

Heading: "Track your spending"
Body: "Log expenses to see where your money goes"
CTA: "Add First Expense"
```

### Search No Results
```
Illustration: Magnifying glass with "?"
Size: 120px
Colors: Medium Gray

Heading: "No results found"
Body: "Try different keywords or adjust filters"
CTA: "Clear Search"
```

### All Caught Up
```
Illustration: Trophy or star
Size: 160px
Colors: Success Green + Amber

Heading: "All caught up!"
Body: "You've completed everything. Enjoy your day!"
Optional CTA: "View Completed"
```

---

## 7. Error States

### Connection Error
```
Illustration: Broken wifi symbol
Colors: Medium Gray

Heading: "Connection lost"
Body: "Check your internet connection and try again"
CTA: "Retry"
```

### Sync Error
```
Illustration: Circular arrows with "x"
Colors: Error Coral (subtle)

Heading: "Sync failed"
Body: "Your changes will sync when connection is restored"
Action: Automatic retry (show status)
```

### Generic Error
```
Illustration: Cloud with exclamation
Colors: Error Coral (subtle)

Heading: "Something went wrong"
Body: "We're working to fix this. Please try again"
CTA: "Try Again"
Secondary: "Contact Support"
```

---

## 8. Loading States

### Initial Load (Skeleton Screens)
```
Use skeleton shapes matching content:
  - Header: Gray bar 56px height
  - Cards: Gray rounded rectangles with pulsing animation
  - Text: Gray bars of varying widths
  - Images: Gray circles (avatars) or rectangles

Animation:
  Shimmer effect left-to-right
  Duration: 1.5s loop
  Colors: #E8E8E8 → #F7F7F5 → #E8E8E8
```

### Pull-to-Refresh
```
Indicator: Circular spinner
Color: Primary Sage
Size: 24px
Position: Centered at top

Animation:
  Rotate 360° continuously
  Duration: 0.8s linear
```

### Inline Loading (List Updates)
```
Small spinner (16px) next to updating item
Color: Primary Sage
Opacity: 0.6
```

---

## Design Consistency Checklist

For all new screens, ensure:

✅ **Color Palette**: Use tokens from design system
✅ **Typography**: Follow hierarchy (H1, H2, Body, etc.)
✅ **Spacing**: 8px grid system
✅ **Borders**: Rounded corners (4px-16px)
✅ **Shadows**: 3 levels maximum
✅ **Icons**: 24×24px artboard, 2px stroke, rounded caps
✅ **Buttons**: Primary/Secondary/Tertiary hierarchy
✅ **Forms**: Consistent input styling, clear labels
✅ **Feedback**: Loading states, success/error messages
✅ **Navigation**: Clear back actions, breadcrumbs
✅ **Accessibility**: Focus states, color contrast, touch targets

---

## Illustration Style Guide

### Characteristics
- **Line-based**: 2-3px strokes, rounded caps
- **Minimal**: Simple geometric shapes
- **Color**: 2-3 colors maximum from palette
- **Style**: Friendly but not cartoonish
- **Consistency**: Same stroke weight across all illustrations

### Examples to Create
1. Welcome home (house icon)
2. Task completion (checklist)
3. Calendar coordination (calendar + people)
4. Budget tracking (piggy bank/wallet)
5. Empty state (variations)
6. Error state (variations)
7. Success celebrations (trophy, star, checkmark)

### Tools
- Figma (vector)
- Adobe Illustrator
- Hand-coded SVG
- Lottie (for animations)

Export:
- SVG (optimized)
- PNG @1x, @2x, @3x (fallback)
- Lottie JSON (animated versions)

---

## Animation Principles

### Use Animation For:
- State changes (loading → loaded)
- User feedback (button press, swipe action)
- Transitions (screen navigation)
- Delight moments (task completion)

### Don't Animate:
- Initial page load (too slow)
- Every single interaction (exhausting)
- Critical information (must be immediately visible)

### Performance:
- Use CSS transforms (GPU-accelerated)
- Avoid animating width/height
- Keep duration <400ms for most interactions
- Respect prefers-reduced-motion

---

This overview provides design direction for the remaining screens in the Homefy ecosystem. Each screen follows the established visual system while addressing its unique functional requirements.
