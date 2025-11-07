# Homefy - Calendar View Specification

## Overview
The Calendar screen provides temporal context for household life—where events, tasks with due dates, and family schedules converge into a unified timeline.

### Design Goals:
1. **Unified timeline**: Events + tasks in one view
2. **Multiple perspectives**: Month, week, day views
3. **Family coordination**: See who's doing what, when
4. **Quick scheduling**: Add events with minimal taps
5. **Visual clarity**: Dense information without overwhelm

---

## Layout Structure (Mobile - Month View)

```
┌─────────────────────────────────────┐
│  [←] March 2025      [Today] [+]    │ ← Header
├─────────────────────────────────────┤
│                                     │
│  [Month] [Week] [Day]               │ ← View Switcher
│                                     │
│  ┌─────────────────────────────────┤
│  │ S  M  T  W  T  F  S            │ ← Day Headers
│  ├─────────────────────────────────┤
│  │ 25 26 27 28 29 30  1           │ ← Week 1
│  │                    ●            │
│  ├─────────────────────────────────┤
│  │  2  3  4  5  6  7  8           │ ← Week 2
│  │ ●●     ●  ●                     │
│  ├─────────────────────────────────┤
│  │  9 10 11 12 13 14 15           │ ← Week 3 (current)
│  │        [12]●                    │   (Today highlighted)
│  ├─────────────────────────────────┤
│  │ 16 17 18 19 20 21 22           │
│  │     ●      ●                    │
│  ├─────────────────────────────────┤
│  │ 23 24 25 26 27 28 29           │
│  │                 ●               │
│  ├─────────────────────────────────┤
│  │ 30 31  1  2  3  4  5           │
│  │                                 │
│  └─────────────────────────────────┘
│                                     │
│  TODAY'S SCHEDULE                   │ ← Selected Day Detail
│  ┌───────────────────────────────┐ │
│  │ 9:00 AM                        │ │
│  │ Team standup                   │ │ ← Event Card
│  │ Work • Remote                  │ │
│  └───────────────────────────────┘ │
│  ┌───────────────────────────────┐ │
│  │ 2:00 PM                        │ │
│  │ Emma's doctor appointment      │ │
│  │ Health • Dr. Smith's office   │ │
│  └───────────────────────────────┘ │
│  ┌───────────────────────────────┐ │
│  │ Due today                      │ │
│  │ ● Complete budget review       │ │ ← Task (no time)
│  │ Finance                        │ │
│  └───────────────────────────────┘ │
│                                     │
└─────────────────────────────────────┘
│ [Home] [Tasks] [Calendar] [More]  │ ← Bottom Nav
└─────────────────────────────────────┘
```

---

## Component Specifications

### Header
```
Height: 56px (+ safe area)
Background: #FFFFFF
Border-bottom: 1px solid #E8E8E8
Padding: 0 16px

Left:
  [Back/Menu]
  Size: 24×24px
  Color: #787878

Center:
  Current Month/Week Display
  Format: "March 2025"
  Font: Inter Semi-Bold, 18px
  Color: #2C2C2C

  Tap: Opens month picker modal

Right:
  [Today Button]
  Text: "Today"
  Font: Inter Medium, 14px
  Color: #5A7C67
  Padding: 6px 12px
  Border-radius: 6px
  Background (tap): #F7F7F5
  Tap: Jumps to current date

  [Add Button (+)]
  Size: 24×24px
  Color: #7B9E89
  Margin-left: 12px
  Tap: Quick add event/task
```

### View Switcher (Segmented Control)
```
Padding: 16px 16px 12px
Display: Flex
Gap: 0
Border-radius: 8px
Background: #F7F7F5
Width: Fit-content
Margin: 0 auto (centered)

Segment Style:
  Width: 80px each
  Height: 36px
  Font: Inter Medium, 14px
  Border-radius: 6px

  Inactive:
    Background: transparent
    Color: #787878

  Active:
    Background: #FFFFFF
    Color: #2C2C2C
    Shadow: 0 1px 2px rgba(44, 44, 44, 0.08)

  Transition: all 0.2s ease

Segments: [Month] [Week] [Day]
```

---

## Month View

### Calendar Grid
```
Padding: 0 8px
Background: #FFFFFF

Day Headers Row:
  Height: 32px
  Font: Inter Semi-Bold, 12px, uppercase
  Color: #787878
  Text-align: center
  Letter-spacing: 0.05em

Calendar Cell:
  Size: ~51px × 64px (responsive to width)
  Padding: 4px
  Border: 1px solid #E8E8E8
  Background: #FFFFFF

  Date Number:
    Font: Inter Medium, 16px
    Color: #2C2C2C
    Position: Top-center
    Margin-top: 4px

  Other Month (prev/next):
    Color: #C4C4C4

  Today:
    Date number in rounded square:
      Background: #7B9E89
      Color: #FFFFFF
      Size: 28×28px
      Border-radius: 8px
      Font: Inter Semi-Bold

  Selected (not today):
    Border: 2px solid #7B9E89
    Background: rgba(123, 158, 137, 0.05)

  Event Indicators (dots):
    Size: 6px circles
    Position: Bottom of cell
    Max 3 dots visible (if more, show "+N")
    Spacing: 2px between dots
    Colors: Category colors

    Example:
    ┌─────────┐
    │   12    │ ← Date
    │         │
    │  ● ● ●  │ ← Event dots
    └─────────┘

  Has Tasks:
    Small checkbox icon (10px) in corner
    Color: #C4C4C4

Tap Behavior:
  Single tap: Select date (show detail below)
  Long press: Quick add event on that date
```

### Month Navigation
```
Swipe Gestures:
  Swipe left: Next month
  Swipe right: Previous month
  Smooth transition animation (0.3s ease)

Pinch Zoom (optional enhancement):
  Pinch out: Zoom to week view
  Pinch in: From week to month
```

---

## Week View

```
┌─────────────────────────────────────┐
│  [←] Mar 9 - Mar 15    [Today] [+]  │ ← Header
├─────────────────────────────────────┤
│  [Month] [Week] [Day]               │ ← View Switcher
│                                     │
│  ┌─────────────────────────────────┤ ← Week header
│  │    S  M  T  W  T  F  S          │    (smaller dates)
│  │    9 10 11[12]13 14 15          │    [12] = today
│  └─────────────────────────────────┤
│                                     │
│  ┌─────────────────────────────────┐ ← Timeline
│  │ 8 AM ────────────────────────   │
│  │                                 │
│  │ 9 AM ┌─────────────┐            │
│  │      │Team standup │            │ ← Event block
│  │ 10 AM└─────────────┘            │
│  │                                 │
│  │ 11 AM───────────────────────    │
│  │                                 │
│  │ 12 PM───────────────────────    │
│  │                                 │
│  │ 1 PM ───────────────────────    │
│  │                                 │
│  │ 2 PM ┌──────────────────────┐   │
│  │      │Emma's doctor appt    │   │
│  │ 3 PM │                      │   │
│  │      └──────────────────────┘   │
│  │ 4 PM ───────────────────────    │
│  │                                 │
│  │ 5 PM ───────────────────────    │
│  └─────────────────────────────────┘
│                                     │
│  ALL-DAY / TASKS                    │
│  ● Budget review (due today)        │
│  ● Grocery shopping                 │
│                                     │
└─────────────────────────────────────┘

Layout:
- Day columns: 7 equal width columns
- Time axis: Left side, 1-hour increments
- Scroll: Vertical (time), horizontal (days on narrow screens)
- Default scroll: Position 7 AM at top
```

### Week View Components

**Mini Day Headers**
```
Height: 48px
Sticky: Top of scroll

Each Day Column:
  Width: 14.28% (100% / 7)
  Text-align: center

  Day Label:
    Font: Inter Medium, 11px, uppercase
    Color: #787878
    Letter-spacing: 0.05em

  Date Number:
    Font: Inter Semi-Bold, 18px
    Color: #2C2C2C
    Margin-top: 4px

    Today:
      Background: #7B9E89
      Color: #FFFFFF
      Size: 32×32px
      Border-radius: 50%

    Selected:
      Border: 2px solid #7B9E89
```

**Timeline**
```
Time Labels (left):
  Width: 60px
  Font: Inter Regular, 13px
  Color: #787878
  Align: Right
  Padding-right: 8px

Hour Rows:
  Height: 60px (1 hour)
  Border-top: 1px solid #E8E8E8

  Half-hour:
    Dotted line: 1px dashed #F0F0F0

Current Time Indicator:
  Line: 2px solid #E8B563 (Amber)
  Extends: Full width across all days
  Dot: 8px circle at left edge
  Updates: Every minute
```

**Event Blocks**
```
Position: Absolute within day column
Width: Column width - 8px margin
Top: Calculated from start time
Height: Duration-based (1 hour = 60px)
Min-height: 30px (15-minute minimum)

Styling:
  Background: Category color at 20% opacity
  Border-left: 4px solid category color
  Border-radius: 6px
  Padding: 6px 8px
  Shadow: 0 1px 2px rgba(44, 44, 44, 0.08)

  Event Time:
    Font: Inter Semi-Bold, 11px
    Color: Category color (darker variant)

  Event Title:
    Font: Inter Medium, 13px
    Color: #2C2C2C
    Line-height: 1.3
    Truncate: Ellipsis after 2 lines

Overlapping Events:
  Side-by-side: Split column width
  Offset: Slightly stagger if 3+ overlap
  Tap: Expands to full width overlay

Long Events:
  Show time range: "9:00 AM - 11:30 AM"
  Spanning midnight: Shows "continues..." at bottom
```

---

## Day View

```
┌─────────────────────────────────────┐
│  [←] Wednesday, March 12  [Today] [+]│ ← Header
├─────────────────────────────────────┤
│  [Month] [Week] [Day]               │
│                                     │
│  ┌─────────────────────────────────┐
│  │ 8:00 AM                          │
│  │ ─────────────────────────────── │
│  │                                 │
│  │ 9:00 AM                          │
│  │ ┌──────────────────────────────┤
│  │ │ Team standup                 │
│  │ │ Work • Remote                │
│  │ │ 9:00 - 9:30 AM               │
│  │ └──────────────────────────────┤
│  │                                 │
│  │ 10:00 AM                         │
│  │ ─────────────────────────────── │
│  │                                 │
│  │ 11:00 AM                         │
│  │ ─────────────────────────────── │
│  │                                 │
│  │ 12:00 PM                         │
│  │ ─────────────────────────────── │
│  │                                 │
│  │ 1:00 PM                          │
│  │ ─────────────────────────────── │
│  │                                 │
│  │ 2:00 PM                          │
│  │ ┌──────────────────────────────┤
│  │ │ Emma's doctor appointment    │
│  │ │ Health • Dr. Smith's office  │
│  │ │ 2:00 - 3:00 PM               │
│  │ │                              │
│  │ │ 📍 123 Main St               │
│  │ │ 👤 Sarah, Emma               │
│  │ └──────────────────────────────┤
│  │                                 │
│  │ 3:00 PM                          │
│  │ ─────────────────────────────── │
│  │                                 │
│  └─────────────────────────────────┘
│                                     │
│  TASKS DUE TODAY                    │
│  ┌───────────────────────────────┐ │
│  │ ● Complete budget review       │ │
│  │   Finance • Tom                │ │
│  └───────────────────────────────┘ │
│                                     │
└─────────────────────────────────────┘

Similar to week view but single column
More space for event details
Shows location, attendees inline
```

### Day View Event Card (Expanded)
```
Padding: 16px
Border-left: 4px solid category color
Border-radius: 8px

Content:
  Time Range:
    Font: Inter Semi-Bold, 13px
    Color: Category color
    Margin-bottom: 4px

  Title:
    Font: Inter Semi-Bold, 18px
    Color: #2C2C2C
    Line-height: 1.3
    Margin-bottom: 8px

  Category • Location:
    Font: Body Small (14px)
    Color: #787878
    Icon: Location pin (16px)

  Attendees (if multi-person):
    Avatars: 24×24px, overlapping
    Names: Truncated after 2
    "+N more" if >3 attendees

  Notes Preview:
    Font: Body Regular (16px)
    Color: #4A4A4A
    Max 2 lines
    "See more" link

  Quick Actions:
    [Directions] [Call] [Edit]
    Ghost buttons, horizontal row
```

---

## Selected Day Detail (Below Month View)

```
Background: #F7F7F5
Border-top: 1px solid #E8E8E8
Padding: 16px
Max-height: 50vh
Overflow: Scroll

Header:
  Format: "TODAY'S SCHEDULE" or "MARCH 12"
  Font: Overline (12px, Semi-Bold, uppercase)
  Color: #787878
  Margin-bottom: 12px

Empty State:
  "No events or tasks scheduled"
  Font: Body Small (14px)
  Color: #C4C4C4
  Center-aligned

  Action:
    "+ Add Event or Task"
    Ghost button
    Color: #5A7C67
```

---

## Quick Add Event Modal

```
Slide up from bottom
Height: Auto (grows with content)
Background: #FFFFFF
Border-radius: 16px 16px 0 0

┌─────────────────────────────────────┐
│        [drag handle]                │
│                                     │
│  Add Event                          │
│                                     │
│  ┌─────────────────────────────┐   │
│  │ Event name                  │   │ ← Input
│  └─────────────────────────────┘   │
│                                     │
│  Date                               │
│  [Wed, Mar 12 ▾]                   │ ← Date picker
│                                     │
│  Time                               │
│  [2:00 PM ▾]  to  [3:00 PM ▾]     │ ← Time pickers
│  ☐ All-day event                   │ ← Checkbox
│                                     │
│  Location                           │
│  ┌─────────────────────────────┐   │
│  │ Add location (optional)     │   │
│  └─────────────────────────────┘   │
│                                     │
│  Calendar                           │
│  [Family ▾]                         │ ← Dropdown
│                                     │
│  Attendees                          │
│  [+ Add family members]            │
│                                     │
│  [Cancel]          [Create Event]  │
└─────────────────────────────────────┘

Smart Defaults:
  - Date: Selected date (or today)
  - Time: Next rounded hour
  - Duration: 1 hour
  - Calendar: Last used or "Family"
```

---

## Calendar Picker (Month/Year Selection)

```
Modal overlay
Background: #FFFFFF
Border-radius: 16px
Padding: 24px
Width: 90% (max 400px)

┌─────────────────────────────────────┐
│  Select Month                       │
│                                     │
│  [← 2025 →]                         │ ← Year selector
│                                     │
│  ┌────┬────┬────┬────┐             │
│  │Jan │Feb │Mar │Apr │             │ ← 3×4 grid
│  ├────┼────┼────┼────┤             │
│  │May │Jun │Jul │Aug │             │
│  ├────┼────┼────┼────┤             │
│  │Sep │Oct │Nov │Dec │             │
│  └────┴────┴────┴────┘             │
│                                     │
│  [Cancel]              [Done]      │
└─────────────────────────────────────┘

Month Cells:
  Size: 70px × 48px
  Border-radius: 8px
  Font: Inter Medium, 14px

  Current month:
    Border: 2px solid #7B9E89
    Background: rgba(123, 158, 137, 0.05)

  Selected:
    Background: #7B9E89
    Color: #FFFFFF

  Hover:
    Background: #F7F7F5
```

---

## Event Detail View (Full Screen)

Tap on event opens full detail:

```
┌─────────────────────────────────────┐
│  [←]                        [⋮] [✓] │ ← Header
├─────────────────────────────────────┤
│                                     │
│  Emma's doctor appointment          │ ← Title (H2)
│                                     │
│  📅 Wednesday, March 12, 2025       │
│  🕐 2:00 PM - 3:00 PM               │
│  📍 123 Main St, Suite 201          │
│      [Get Directions]               │
│                                     │
│  ─────────────────────────────────  │
│                                     │
│  ATTENDEES                          │
│  [Sarah avatar] Sarah               │
│  [Emma avatar] Emma                 │
│  + Add attendee                     │
│                                     │
│  CATEGORY                           │
│  ● Health                           │
│  [Change]                           │
│                                     │
│  CALENDAR                           │
│  Family Calendar                    │
│                                     │
│  NOTES                              │
│  Annual checkup. Bring insurance    │
│  card and vaccination records.      │
│  [Edit]                             │
│                                     │
│  REMINDERS                          │
│  1 hour before                      │
│  [Add reminder]                     │
│                                     │
│  ─────────────────────────────────  │
│                                     │
│  [Duplicate Event]                  │
│  [Delete Event]                     │ ← Destructive
│                                     │
└─────────────────────────────────────┘
```

---

## Multiple Calendars Support

```
Settings or sidebar shows calendars:

┌─────────────────────────────────┐
│ CALENDARS                       │
│                                 │
│ ☑ Family (default)              │ ← Toggles
│   Color: Primary Sage           │
│                                 │
│ ☑ Sarah's Personal              │
│   Color: Warm Clay              │
│                                 │
│ ☑ Tom's Work                    │
│   Color: Info Blue              │
│                                 │
│ ☐ Kids' Activities              │
│   Color: Amber                  │
│                                 │
│ + Add Calendar                  │
└─────────────────────────────────┘

Visible calendars:
  Checkbox: Controls visibility
  Events filtered based on selection

Color coding:
  Each calendar has distinct color
  Events show calendar color as border
```

---

## Responsive Behavior

### Tablet (768px+)
```
Side-by-side layout:
┌──────────────┬──────────────┐
│ Month View   │ Day Detail   │
│ (calendar)   │ (list)       │
│              │              │
│ Larger cells │ Full event   │
│ Show events  │ cards with   │
│ inline       │ more detail  │
└──────────────┴──────────────┘

Select date: Updates right panel
```

### Desktop (1024px+)
```
Full week view default:
┌────────────────────────────────────┐
│ Header with multiple actions       │
├────────┬───────────────────────────┤
│Calendar│ Week timeline             │
│List    │ (7-day view)              │
│        │                           │
│Family  │ Full event details inline │
│Sarah's │                           │
│Tom's   │ Drag-and-drop to          │
│        │ reschedule                │
└────────┴───────────────────────────┘

Enhanced interactions:
  - Drag events to new times/days
  - Double-click to quick-add
  - Hover for event preview
  - Keyboard shortcuts
```

---

## Interactions & Animations

### Event Creation (Drag on Timeline)
- Click + drag on empty space
- Visual: Translucent block forms
- Release: Opens quick-add with time pre-filled
- Cancel: Drag back to start point

### Event Resize (Desktop)
- Hover edges: Cursor changes to resize
- Drag edge: Adjust duration
- Snap: To 15-minute increments
- Live preview: Shows new time

### Event Move (Drag-and-Drop)
- Long-press (mobile) or click-drag (desktop)
- Visual: Lift shadow, reduce opacity
- Drop zones: Highlight valid times/days
- Confirm: Toast "Event moved to..."

### Smooth Transitions
```css
/* View switching */
transition: opacity 0.2s ease, transform 0.3s ease;

/* Date navigation */
transform: translateX(-100%); /* slide out */
opacity: 0 → 1; /* fade in new month */

/* Event expand */
scale: 1 → 1.02;
shadow: subtle → medium;
```

---

## Accessibility

### Screen Reader (Month View)
- Calendar: "March 2025 calendar. Use arrow keys to navigate dates."
- Cell: "March 12, Wednesday. Today. 2 events, 1 task."
- Navigation: "Previous month button", "Next month button"

### Keyboard Navigation
- Arrow keys: Navigate calendar cells
- Enter: Select date / open event
- Tab: Focus next interactive element
- N: New event
- T: Jump to today

### Focus Indicators
- Calendar cells: 2px solid focus ring
- Event blocks: Highlight + border
- Buttons: Standard focus treatment

### Time Display
- Support 12-hour and 24-hour formats
- User preference in settings
- Match system locale by default

---

## Integration Points

### Task Due Dates
- Tasks with due dates appear in calendar
- Visual distinction: Checkbox icon, no time
- Grouped: "Tasks Due Today" section
- Complete: Strikethrough, fade

### Recurring Events
- Icons: Circular arrow (repeat symbol)
- Edit menu: "Edit this event" vs "Edit series"
- Visual: Subtle pattern or icon overlay

### External Calendars (Future)
- Sync: Google, Apple, Outlook
- Read-only vs. editable
- Distinct visual treatment
- Conflict detection

---

## Design Rationale

**Why unified events + tasks?**
Users think temporally: "What's happening Tuesday?" They don't mentally separate events from task deadlines.

**Why multiple views (Month/Week/Day)?**
Different contexts need different granularity. Month: Overview and planning. Week: Execution and coordination. Day: Detailed focus.

**Why dots instead of event names in month view?**
Space constraints. Dots communicate "something is here" without clutter. Tap to see details.

**Why show category colors?**
Visual scanning is faster than reading. Color creates instant recognition: "That's a health appointment."

**Why current time indicator in week/day?**
Temporal context. Users need to know where "now" is relative to upcoming events.

The calendar bridges planning (future-looking) with execution (what's happening now). It's the household's shared timeline—where individual schedules merge into family coordination.
