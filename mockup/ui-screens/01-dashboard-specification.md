# Homefy - Dashboard Screen Design

## Overview
The Dashboard is the home screen—the command center where users get a holistic view of their day and prioritize what needs attention.

### Design Goals:
1. **At-a-glance clarity**: Users should understand their day in 3 seconds
2. **Prioritization**: Surface what's urgent without creating anxiety
3. **Quick actions**: Common tasks accessible in 1-2 taps
4. **Personalization**: Adapt to household composition and priorities

---

## Layout Structure (Mobile - 375px width)

```
┌─────────────────────────────────────┐
│  [≡] Homefy      [🔔] [👤]           │ ← Header
├─────────────────────────────────────┤
│                                     │
│  Good morning, Sarah                │ ← Greeting (H1)
│  Here's your day at a glance        │ ← Subheading
│                                     │
│  ┌───────────────────────────────┐ │
│  │ TODAY'S SUMMARY              │ │ ← Summary Card
│  │                               │ │
│  │  5 Tasks    2 Events          │ │
│  │  $120 Due   1 Message         │ │
│  └───────────────────────────────┘ │
│                                     │
│  PRIORITY TASKS                     │ ← Section Label
│  ┌───────────────────────────────┐ │
│  │ ● Complete budget review      │ │
│  │   Due in 2 hours • Finance    │ │ ← Task Card
│  └───────────────────────────────┘ │
│  ┌───────────────────────────────┐ │
│  │ ● Pick up groceries           │ │
│  │   Due today • Household       │ │
│  └───────────────────────────────┘ │
│  + Add task                         │
│                                     │
│  UPCOMING EVENTS                    │
│  ┌───────────────────────────────┐ │
│  │ 2:00 PM                        │ │
│  │ Doctor appointment             │ │ ← Event Card
│  │ Emma's checkup • Health       │ │
│  └───────────────────────────────┘ │
│                                     │
│  FAMILY UPDATES                     │
│  ┌───────────────────────────────┐ │
│  │ Tom completed "Mow lawn"       │ │ ← Activity Feed
│  │ 30 minutes ago                 │ │
│  └───────────────────────────────┘ │
│                                     │
│  QUICK ACTIONS                      │
│  [New Task] [Add Event] [Log $]    │ ← Button Row
│                                     │
└─────────────────────────────────────┘
│ [Home] [Tasks] [Calendar] [More]  │ ← Bottom Nav
└─────────────────────────────────────┘
```

---

## Component Specifications

### Header
```
Height: 56px (+ safe area top)
Background: #FFFFFF
Border-bottom: 1px solid #E8E8E8
Padding: 0 16px

Left:
  [Menu Icon]
  - Size: 24×24px
  - Color: #787878
  - Touch target: 44×44px

Center:
  "Homefy" Wordmark
  - Font: Inter Bold, 18px
  - Color: #2C2C2C
  - Tracking: -0.01em

Right:
  [Notification Bell]
  - Size: 24×24px
  - Color: #787878
  - Badge (if unread): 8px red dot at top-right
  - Spacing: 12px

  [Profile Avatar]
  - Size: 32×32px
  - Border-radius: 50%
  - Border: 2px solid #E8E8E8
```

### Greeting Section
```
Padding: 24px 16px 16px

Greeting Text:
  "Good [morning/afternoon/evening], [First Name]"
  Font: H1 (28px, Bold)
  Color: #2C2C2C
  Margin-bottom: 4px

Subheading:
  "Here's your day at a glance"
  Font: Body Regular (16px)
  Color: #787878
```

### Today's Summary Card
```
Background: Linear gradient #7B9E89 → #9CB5A6 (15° angle)
Border-radius: 12px
Padding: 20px
Margin: 0 16px 24px
Shadow: 0 1px 3px rgba(44, 44, 44, 0.08)

Grid Layout (2×2):
┌─────────────┬─────────────┐
│  5 Tasks    │  2 Events   │
│  [icon]     │  [icon]     │
├─────────────┼─────────────┤
│  $120 Due   │  1 Message  │
│  [icon]     │  [icon]     │
└─────────────┴─────────────┘

Each Cell:
  Number/Count:
    Font: Inter Bold, 24px
    Color: #FFFFFF
    Line-height: 1.2

  Label:
    Font: Inter Medium, 14px
    Color: rgba(255,255,255, 0.9)
    Margin-top: 4px

  Icon:
    Size: 20px
    Color: rgba(255,255,255, 0.7)
    Position: Top-right of cell

Cell Spacing: 16px gap
Tap behavior: Navigate to respective section
```

### Section Label (Overline)
```
Font: Overline (12px, Semi-Bold, uppercase)
Color: #787878
Letter-spacing: 0.08em
Margin: 0 16px 12px
```

### Priority Task Card
```
Background: #FFFFFF
Border: 1px solid #E8E8E8
Border-radius: 12px
Padding: 16px
Margin: 0 16px 12px
Tap: Opens task detail

Layout:
┌─────────────────────────────────┐
│ [●] Complete budget review      │ ← Checkbox + Title
│     Due in 2 hours • Finance    │ ← Meta row
└─────────────────────────────────┘

Checkbox:
  Size: 20×20px
  Border: 2px solid #C4C4C4
  Border-radius: 4px
  Margin-right: 12px

  Checked state:
    Background: #7B9E89
    Border: #7B9E89
    Checkmark: White

Task Title:
  Font: Inter Medium, 16px
  Color: #2C2C2C
  Line-height: 1.4
  Strikethrough when completed

Meta Row:
  Font: Body Small (14px)
  Color: #787878
  Margin-top: 6px

  Due time:
    Color: #E8B563 (amber) if urgent (<3 hours)

  Category:
    After " • " separator
    With category color dot (6px) before text

Swipe Actions (reveal on swipe):
  Left swipe → Complete (green)
  Right swipe → Delete (coral)
```

### Add Task Button
```
Type: Ghost/Tertiary button
Text: "+ Add task"
Font: Inter Medium, 15px
Color: #5A7C67
Padding: 12px 16px
Margin: 0 16px 12px
Border-radius: 8px

Tap: Opens quick-add task modal
```

### Event Card
```
Background: #FFFFFF
Border-left: 4px solid [category-color]
Border: 1px solid #E8E8E8 (top, right, bottom)
Border-radius: 12px
Padding: 16px 16px 16px 12px
Margin: 0 16px 12px

Layout:
┌─────────────────────────────────┐
│ 2:00 PM                          │ ← Time
│ Doctor appointment               │ ← Event title
│ Emma's checkup • Health          │ ← Details
└─────────────────────────────────┘

Time:
  Font: Inter Semi-Bold, 14px
  Color: #5A7C67
  Margin-bottom: 6px

Event Title:
  Font: Inter Medium, 16px
  Color: #2C2C2C
  Line-height: 1.4

Details:
  Font: Body Small (14px)
  Color: #787878
  Margin-top: 6px

Category color (border-left):
  Health: #B894A3
  Family: #E8B563
  Personal: #9B8E6F
```

### Family Updates (Activity Feed)
```
Background: #F7F7F5
Border: 1px solid #E8E8E8
Border-radius: 12px
Padding: 16px
Margin: 0 16px 12px

Layout:
┌─────────────────────────────────┐
│ [Avatar] Tom completed          │
│          "Mow lawn"              │
│          30 minutes ago          │
└─────────────────────────────────┘

Avatar:
  Size: 32×32px
  Border-radius: 50%
  Float: left
  Margin-right: 12px

Activity Text:
  Font: Body Regular (16px)
  Color: #4A4A4A
  Line-height: 1.4

  Task name in quotes: Bold

Timestamp:
  Font: Caption (13px)
  Color: #787878
  Margin-top: 4px
```

### Quick Actions Row
```
Display: Flex (horizontal scroll if needed)
Padding: 0 16px 24px
Gap: 12px

Each Button:
  Type: Secondary button
  Background: #FFFFFF
  Border: 2px solid #7B9E89
  Text: #5A7C67
  Padding: 12px 20px
  Border-radius: 8px
  Font: Inter Semi-Bold, 15px

  Icon: 20px, left of text, 8px spacing

  Buttons:
    - [+] New Task
    - [📅] Add Event
    - [$] Log Expense
```

### Bottom Navigation
```
Height: 56px (+ safe area bottom)
Background: #FFFFFF
Border-top: 1px solid #E8E8E8
Shadow: 0 -2px 8px rgba(44, 44, 44, 0.06)

Layout: 4 items, equal width
┌────────┬────────┬────────┬────────┐
│  Home  │ Tasks  │Calendar│  More  │
└────────┴────────┴────────┴────────┘

Each Item:
  Icon: 24×24px
  Label: 11px, Inter Medium
  Touch target: Full width × 56px height

  Inactive:
    Icon color: #C4C4C4
    Label color: #787878

  Active:
    Icon color: #7B9E89
    Label color: #5A7C67
    Font weight: Semi-Bold
```

---

## Interaction Behaviors

### Pull-to-Refresh
- Pull down from top
- Show circular progress indicator (Primary Sage)
- Success: Brief checkmark animation
- Refresh: Tasks, events, activity feed

### Card Tap
- Scale: 0.98 (pressed state)
- Duration: 0.1s
- Navigate to detail view with slide-up animation

### Swipe Actions (Task Cards)
- Threshold: 60px drag
- Background color reveals during swipe
- Snap back if <60px
- Execute action if >60px
- Haptic feedback on action

### Loading States
- Initial load: Skeleton screens (gray pulsing shapes matching card layout)
- Refresh: Spinner in header
- Card update: Subtle fade transition

### Empty States
- No tasks: Illustration + "You're all caught up!" + CTA button
- No events: Calendar illustration + "Nothing scheduled today"
- No family updates: "Activity will appear here"

---

## Responsive Considerations (Tablet/Desktop)

### Tablet (768px+)
```
Two-column layout:
┌─────────────────┬─────────────────┐
│ Left Column:    │ Right Column:   │
│ - Greeting      │ - Calendar View │
│ - Summary Card  │ - Upcoming      │
│ - Priority Tasks│   (5 days)      │
│ - Quick Actions │ - Family Feed   │
└─────────────────┴─────────────────┘

Padding: 24px
Gap: 24px
Max-width: 1140px (centered)
```

### Desktop (1024px+)
```
Three-column layout:
┌─────────┬──────────┬─────────┐
│  Sidebar│  Main    │  Sidebar│
│  Left   │  Content │  Right  │
│         │          │         │
│ Nav +   │ Tasks +  │ Calendar│
│ Summary │ Events   │ + Feed  │
└─────────┴──────────┴─────────┘

Max-width: 1320px
```

---

## Accessibility

### Focus Order
1. Menu button
2. Notification bell
3. Profile
4. Summary card (single focus, tap to enter)
5. Each task card (sequential)
6. Add task button
7. Each event card
8. Quick action buttons
9. Bottom nav (left to right)

### Screen Reader Announcements
- "Dashboard, Good morning Sarah"
- Summary card: "Today you have 5 tasks, 2 events, 120 dollars due, and 1 message"
- Task: "Incomplete task: Complete budget review. Due in 2 hours. Finance category."
- Event: "Event at 2 PM: Doctor appointment. Emma's checkup."

### Keyboard Navigation (Desktop)
- Tab: Next focusable element
- Enter/Space: Activate button or checkbox
- Arrow keys: Navigate within card groups

---

## Performance Targets
- Time to Interactive: <2s
- Skeleton to content: <1s
- Animation frame rate: 60fps
- Image optimization: WebP with fallbacks

---

## Design Rationale

**Why this layout?**
The dashboard prioritizes temporal urgency (what's happening TODAY) over categorical organization. Users don't think "I need to check my Finance category"—they think "What do I need to do right now?"

**Why the summary card?**
At-a-glance metrics reduce decision paralysis. Users scan numbers faster than lists. The gradient treatment creates visual hierarchy without shouting.

**Why family updates?**
Shared households need coordination. Seeing what others completed builds trust and reduces duplicate effort ("Did Tom already do that?").

**Why quick actions?**
Most common user flows (add task, add event, log expense) should be <2 taps from any screen. Surfacing them on the dashboard reduces navigation friction.

**Color choices:**
- Primary Sage: Calm, organized, growth
- Warm Clay accents: Domestic, welcoming
- White cards on Off-White background: Subtle depth without harsh shadows
- Amber for urgency: Warm alternative to harsh red—attention without panic

The dashboard should feel like opening a well-organized planner, not logging into corporate productivity software. Every element earns its space by answering: "What does the user need to know or do RIGHT NOW?"
