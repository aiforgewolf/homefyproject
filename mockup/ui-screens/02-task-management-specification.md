# Homefy - Task Management Screen Design

## Overview
The Task Management screen is where household to-dos live, get organized, and get done. It balances flexibility (users manage tasks differently) with structure (some organization prevents chaos).

### Design Goals:
1. **Multiple views**: List, by category, by person, by priority
2. **Quick capture**: Add tasks with minimal friction
3. **Smart prioritization**: Surface what matters without manual sorting
4. **Delegation**: Assign tasks to household members
5. **Satisfaction**: Completing tasks should feel rewarding

---

## Layout Structure (Mobile - 375px width)

```
┌─────────────────────────────────────┐
│  [←] Tasks             [⋮] [+]      │ ← Header
├─────────────────────────────────────┤
│                                     │
│  [All] [Today] [This Week] [Mine]  │ ← Filter Chips
│                                     │
│  ┌─────────────────────────────────┤
│  │ 🔍 Search tasks...              │ ← Search Bar
│  └─────────────────────────────────┤
│                                     │
│  OVERDUE (2)                        │ ← Section
│  ┌───────────────────────────────┐ │
│  │ ● Pay electricity bill        │ │
│  │   2 days ago • Tom • Finance  │ │
│  └───────────────────────────────┘ │
│  ┌───────────────────────────────┐ │
│  │ ● Schedule car maintenance    │ │
│  │   Yesterday • Unassigned      │ │
│  └───────────────────────────────┘ │
│                                     │
│  TODAY (3)                          │
│  ┌───────────────────────────────┐ │
│  │ ● Grocery shopping            │ │
│  │   4:00 PM • Sarah • Household │ │
│  │   🛒 Milk, bread, eggs...     │ │ ← Subtasks preview
│  └───────────────────────────────┘ │
│  ┌───────────────────────────────┐ │
│  │ ● Call plumber                │ │
│  │   Due today • Sarah           │ │
│  │   💬 2                         │ │ ← Comment count
│  └───────────────────────────────┘ │
│                                     │
│  UPCOMING (5)                       │
│  ┌───────────────────────────────┐ │
│  │ ● Clean garage                │ │
│  │   Mar 12 • Tom                │ │
│  └───────────────────────────────┘ │
│  [Show 4 more]                      │
│                                     │
│  COMPLETED TODAY (1)                │
│  ┌───────────────────────────────┐ │
│  │ ✓ Mow lawn                    │ │
│  │   Tom • 2 hours ago           │ │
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
  [Back Arrow]
  - Size: 24×24px
  - Color: #787878
  - Tap: Navigate back

Center:
  "Tasks" Title
  - Font: Inter Semi-Bold, 18px
  - Color: #2C2C2C

Right:
  [More Menu (⋮)]
  - Opens: View options, sort, filters
  - Size: 24×24px
  - Spacing: 12px

  [Add Button (+)]
  - Primary action
  - Size: 24×24px
  - Color: #7B9E89
  - Tap: Quick add task modal
```

### Filter Chips (Horizontal Scroll)
```
Padding: 16px 12px 12px
Horizontal scroll (no scrollbar visible)
Gap: 8px

Chip Design:
  Inactive:
    Background: #F7F7F5
    Border: 1px solid #E8E8E8
    Text: #787878
    Font: Inter Medium, 14px
    Padding: 8px 16px
    Border-radius: 20px (pill)

  Active:
    Background: #7B9E89
    Border: none
    Text: #FFFFFF
    Font: Inter Semi-Bold, 14px
    Padding: 8px 16px

  Hover/Press:
    Scale: 0.96
    Transition: 0.1s

Filters:
  - All (default)
  - Today
  - This Week
  - Mine (user's tasks only)
  - [Category icons as additional chips]
```

### Search Bar
```
Background: #F7F7F5
Border: 1px solid #E8E8E8
Border-radius: 12px
Padding: 12px 16px
Margin: 0 16px 16px
Height: 44px

Icon:
  Search magnifying glass
  Size: 20px
  Color: #C4C4C4
  Left: 16px

Input:
  Font: Inter Regular, 16px
  Color: #2C2C2C
  Placeholder: "Search tasks..."
  Placeholder color: #C4C4C4
  Padding-left: 40px (after icon)

Focus state:
  Border: 2px solid #7B9E89
  Box-shadow: 0 0 0 3px rgba(123, 158, 137, 0.10)

Clear button (X):
  Appears when typing
  Size: 20px
  Color: #787878
  Right: 16px
```

### Section Header
```
Padding: 8px 16px
Background: transparent
Sticky: Top of list (after header)
Background when stuck: #FFFFFF with shadow

Text:
  Format: "OVERDUE (2)"
  Font: Overline (12px, Semi-Bold, uppercase)
  Color:
    - Overdue: #D47B6A (Error Coral)
    - Today: #E8B563 (Amber)
    - Upcoming: #787878
    - Completed: #6B9E7D (Success Green)
  Letter-spacing: 0.08em

Count in parentheses:
  Same styling as section label
```

### Task Card (Standard)
```
Background: #FFFFFF
Border: 1px solid #E8E8E8
Border-radius: 12px
Padding: 16px
Margin: 0 16px 12px

Layout:
┌─────────────────────────────────────┐
│ [●] Grocery shopping           [⋮]  │ ← Row 1: Checkbox + Title + Menu
│     4:00 PM • Sarah • Household     │ ← Row 2: Meta info
│     🛒 Milk, bread, eggs...         │ ← Row 3: Subtasks preview
└─────────────────────────────────────┘

Row 1:
  Checkbox:
    Size: 20×20px
    Border: 2px solid #C4C4C4
    Border-radius: 4px
    Margin-right: 12px
    Flex-shrink: 0

    Checked:
      Background: #7B9E89
      Border: #7B9E89
      Checkmark: White
      Haptic: Light impact

  Task Title:
    Font: Inter Medium, 16px
    Color: #2C2C2C
    Line-height: 1.4
    Flex: 1
    Word-wrap: break-word

  More Menu (⋮):
    Size: 24×24px (touch target: 44×44px)
    Color: #C4C4C4
    Margin-left: 8px
    Opens: Edit, Delete, Duplicate, Move

Row 2 (Meta Info):
  Font: Body Small (14px)
  Color: #787878
  Margin-top: 6px
  Padding-left: 32px (align with title after checkbox)

  Due Time:
    Color: #E8B563 if today
    Color: #D47B6A if overdue
    Color: #787878 if future

  Separator: " • " between items

  Assignee:
    Name or avatar (16px, circular)

  Category:
    With colored dot (6px) before label
    Category color matches dot

Row 3 (Optional - Subtasks/Notes/Comments):
  Margin-top: 8px
  Padding-left: 32px
  Font: Body Small (14px)
  Color: #787878
  Truncate: After 1 line with "..."

  Subtask preview:
    Icon: Checkbox emoji or icon
    Text: First 3 subtasks, comma-separated

  Comment indicator:
    Icon: Comment bubble (16px)
    Count: Number next to icon
    Color: #7A9BAE

Priority Indicator (Optional):
  Left border: 4px solid color
  High priority: #D47B6A
  Medium: #E8B563
  Low: Default (no border)
```

### Swipe Actions
```
Swipe threshold: 60px

Left Swipe (reveal right side):
  ┌───────┬──────────┐
  │ Task  │ Complete │ → Full swipe: Mark complete
  │ Card  │  [✓]     │   Background: #6B9E7D
  └───────┴──────────┘

Right Swipe (reveal left side):
  ┌──────────┬───────┐
  │  Delete  │ Task  │ → Full swipe: Delete (with confirmation)
  │   [🗑]   │ Card  │   Background: #D47B6A
  └──────────┴───────┘

Partial swipe (30-60px):
  Shows icon only
  Snap back on release

Full swipe (>60px):
  Action icon slides with card
  Release triggers action
  Haptic feedback: Medium impact
  Animation: Card fades out (0.3s) if completing/deleting
```

### Task Card (Completed State)
```
Opacity: 0.6
Border: 1px dashed #C4C4C4

Checkbox:
  Background: #6B9E7D
  Checkmark: White

Task Title:
  Text-decoration: line-through
  Color: #787878

Meta Info:
  Replaces due date with completion time
  Format: "Tom • 2 hours ago"

Tap to undo:
  Long-press or tap: Undo completion
  Toast notification: "Task marked incomplete"
```

### "Show More" Button
```
Type: Ghost button
Text: "Show 4 more"
Font: Inter Medium, 15px
Color: #5A7C67
Padding: 12px 16px
Margin: 0 16px 12px
Border-radius: 8px
Background (hover): #F7F7F5

Tap: Expands section to show all tasks
After expanding: Button disappears
```

### Floating Action Button (FAB) - Alternative to Header +
```
Position: Fixed, bottom-right
Bottom: 72px (above bottom nav + 16px)
Right: 16px
Size: 56×56px
Background: #7B9E89
Border-radius: 50%
Shadow: 0 4px 12px rgba(123, 158, 137, 0.30)

Icon:
  Plus (+)
  Size: 24px
  Color: #FFFFFF

Hover/Press:
  Scale: 0.94
  Shadow: 0 6px 16px rgba(123, 158, 137, 0.40)

Tap: Opens quick-add modal
```

---

## Quick Add Task Modal

```
Position: Slide up from bottom
Height: Auto (min 50% viewport)
Background: #FFFFFF
Border-radius: 16px 16px 0 0
Shadow: 0 -4px 24px rgba(44, 44, 44, 0.15)

Drag Handle:
  Width: 36px
  Height: 4px
  Background: #C4C4C4
  Border-radius: 2px
  Centered, 12px from top

Content (Padding: 24px 16px):
┌─────────────────────────────────────┐
│        [drag handle]                │
│                                     │
│  Add Task                           │ ← H2
│                                     │
│  ┌─────────────────────────────┐   │
│  │ Task name                   │   │ ← Input
│  └─────────────────────────────┘   │
│                                     │
│  ┌─────────────────────────────┐   │
│  │ Notes (optional)            │   │ ← Textarea
│  │                             │   │
│  └─────────────────────────────┘   │
│                                     │
│  Due Date                           │ ← Section
│  [Today ▾] [4:00 PM ▾]             │ ← Dropdowns
│                                     │
│  Assign To                          │
│  [Sarah ▾]                          │
│                                     │
│  Category                           │
│  [○ Household] [○ Finance] [○...]  │ ← Radio chips
│                                     │
│  Priority                           │
│  [○ Low] [○ Medium] [● High]       │
│                                     │
│  [Cancel]          [Create Task]   │ ← Actions
└─────────────────────────────────────┘

Close behaviors:
  - Tap outside → Dismiss
  - Drag down → Dismiss
  - Cancel button → Dismiss
  - Create Task → Add + Dismiss with success toast
```

---

## Task Detail View (Tap on Task)

Slides in from right (full screen):

```
┌─────────────────────────────────────┐
│  [←] [●]                [⋮] [✓]     │ ← Header
├─────────────────────────────────────┤
│                                     │
│  Grocery shopping                   │ ← Task Title (H2)
│                                     │
│  DUE DATE                           │
│  Today at 4:00 PM                   │
│  [Change]                           │
│                                     │
│  ASSIGNED TO                        │
│  [Sarah Avatar] Sarah               │
│  [Reassign]                         │
│                                     │
│  CATEGORY                           │
│  ● Household                        │
│  [Change]                           │
│                                     │
│  NOTES                              │
│  Pick up items for dinner party    │
│  Friday.                            │
│  [Edit]                             │
│                                     │
│  SUBTASKS (3)                       │
│  ☐ Milk                             │
│  ☐ Bread                            │
│  ☑ Eggs                             │
│  + Add subtask                      │
│                                     │
│  COMMENTS (2)                       │
│  [Tom avatar] Tom                   │
│  "Should we get almond milk?"       │
│  3 hours ago                        │
│                                     │
│  [Sarah avatar] Sarah               │
│  "Yes, good idea"                   │
│  2 hours ago                        │
│                                     │
│  [Add comment input...]             │
│                                     │
│  ACTIVITY                           │
│  Sarah created this task            │
│  Yesterday at 9:30 AM               │
│                                     │
│  [Delete Task]                      │ ← Destructive action
│                                     │
└─────────────────────────────────────┘

Header:
  Left: Back arrow
  Checkbox: Same as list view (mark complete)
  Right: More menu (⋮), Quick complete (✓)

All sections collapsible/expandable
Edit in-place or open edit modal
```

---

## View Options Menu (⋮ in header)

```
Modal/Dropdown from header:

┌─────────────────────────────┐
│ View Options                │
│                             │
│ Sort By                     │
│ ○ Due Date                  │ ← Radio group
│ ● Priority                  │
│ ○ Category                  │
│ ○ Assignee                  │
│ ○ Date Created              │
│                             │
│ Group By                    │
│ ☑ Status (Overdue/Today...) │ ← Checkbox
│ ☐ Category                  │
│ ☐ Assignee                  │
│                             │
│ Show Completed              │
│ [Toggle switch: ON]         │
│                             │
│ [Reset to Default] [Apply]  │
└─────────────────────────────┘
```

---

## Empty States

### No Tasks
```
Illustration: Clipboard with checkmark (160px)
Gradient background: Subtle Primary Sage

Heading: "No tasks yet"
Font: H2 (22px, Semi-Bold)
Color: #2C2C2C

Body: "Create your first task to get started"
Font: Body Regular (16px)
Color: #787878

Action: Primary button
Text: "Add Your First Task"
```

### Search No Results
```
Illustration: Magnifying glass with question mark

Heading: "No tasks found"
Body: "Try different keywords or filters"

Action: Ghost button
Text: "Clear Search"
```

### Completed All Tasks
```
Illustration: Trophy or celebration

Heading: "All caught up!"
Body: "You've completed all your tasks. Great work!"

Action: Secondary button
Text: "View Completed Tasks"
```

---

## Responsive Behavior (Tablet/Desktop)

### Tablet (768px+)
```
Two-column layout:
┌──────────────┬──────────────┐
│ Task List    │ Task Detail  │
│ (left)       │ (right)      │
│              │              │
│ Master view  │ Detail view  │
│ with filters │ persistent   │
└──────────────┴──────────────┘

Width: 40% / 60% split
Tap task: Updates right panel (no navigation)
```

### Desktop (1024px+)
```
Three-column:
┌────────┬──────────┬────────┐
│Filters │ Task List│ Detail │
│Sidebar │          │        │
│        │          │        │
│Category│          │        │
│Priority│          │        │
│Assignee│          │        │
└────────┴──────────┴────────┘

Advanced filtering in persistent left sidebar
```

---

## Interaction Behaviors

### Reordering Tasks (Long-press + Drag)
- Long-press: Haptic + card lifts (shadow increase)
- Drag: Card follows finger with reduced opacity
- Drop: Smooth settle animation
- Auto-scroll: List scrolls when near edges

### Bulk Actions (Desktop)
- Checkbox appears left of task checkbox
- Select multiple tasks
- Bulk action bar appears at top:
  [Complete] [Delete] [Change Category] [Reassign]

### Keyboard Shortcuts (Desktop)
- `N`: New task
- `↑/↓`: Navigate tasks
- `Space`: Toggle complete
- `Enter`: Open detail
- `Delete`: Delete task (with confirmation)
- `/`: Focus search

---

## Performance Considerations

### Virtual Scrolling
- Render only visible + buffer tasks
- Important for users with 100+ tasks

### Optimistic Updates
- Checkbox: Update immediately, sync in background
- Revert if sync fails (with toast notification)

### Offline Support
- Cache task list
- Queue actions (complete, create, edit)
- Sync when connection restored
- Indicator: "Syncing..." in header when pending

---

## Accessibility

### Screen Reader
- Task cards: "Incomplete task: Grocery shopping. Due today at 4 PM. Assigned to Sarah. Household category. Has 3 subtasks and 2 comments."
- Sections: "Overdue tasks, 2 items" → list items
- Actions: "Mark complete button", "Delete task button"

### Focus Management
- Opening modal: Focus first input
- Closing modal: Return focus to trigger
- Keyboard navigation: Logical tab order

### Color Independence
- Overdue: Red color + "OVERDUE" label + icon
- Priority: Border color + "High priority" screen reader text

---

## Design Rationale

**Why group by status (Overdue/Today/Upcoming)?**
Temporal organization matches how users think: "What must I do NOW?" Status creates natural urgency hierarchy.

**Why swipe actions?**
Common actions (complete, delete) should be <1 second. Swipe is faster than tap → menu → tap action.

**Why show completed tasks?**
Completion is motivating. Seeing progress encourages continued use. Faded styling ensures they don't dominate.

**Why quick-add modal?**
Full form is intimidating. Modal with smart defaults (due: today, assignee: current user, category: last used) reduces friction.

**Why comments on tasks?**
Households need to coordinate. "Should we get almond milk?" is faster than texting. Context stays with the task.

The task screen balances power-user features (filtering, sorting, bulk actions) with simplicity (quick add, swipe complete). New users see a clean list. Power users discover advanced features organically.
