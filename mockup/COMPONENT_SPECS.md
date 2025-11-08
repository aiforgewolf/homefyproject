# Homefy Component Specifications

**Version:** 1.0
**Date:** 2025-11-08
**Status:** Ready for Implementation
**Designer:** UI/UX Design Team

---

## Table of Contents

1. [Document Upload Card](#1-document-upload-card)
2. [Task Item Component](#2-task-item-component)
3. [Expense Entry Form](#3-expense-entry-form)
4. [Budget Progress Bar](#4-budget-progress-bar)
5. [Classification Badge](#5-classification-badge)
6. [Empty State Component](#6-empty-state-component)
7. [Error State Component](#7-error-state-component)
8. [Loading Skeleton](#8-loading-skeleton)
9. [Bottom Sheet Modal](#9-bottom-sheet-modal)
10. [Toast Notification](#10-toast-notification)
11. [FAB (Floating Action Button)](#11-fab-floating-action-button)
12. [Search Input](#12-search-input)
13. [Date Picker](#13-date-picker)
14. [Category Tag](#14-category-tag)
15. [Priority Indicator](#15-priority-indicator)

---

## 1. Document Upload Card

### Purpose
Displays an uploaded document with preview, classification status, and quick actions.

### Visual Design

```
┌────────────────────────────────────────────┐
│  ┌──────┐                            [···] │
│  │      │  Receipt_2024-11-08.jpg           │
│  │ IMG  │  📄 Receipt • 95% confident       │
│  │      │  Uploaded 2 hours ago             │
│  └──────┘  $47.50 • Whole Foods             │
│                                              │
│  [  View  ] [ Create Expense ]               │
└────────────────────────────────────────────┘
```

### Dimensions
```
Width: 335px (full width on mobile, minus margins)
Height: Variable (min 120px, max 200px)
Border-radius: 12px
Padding: 16px
Shadow: 0px 2px 8px rgba(44,53,57,0.08)
```

### Components

#### Thumbnail
```
Size: 64×64px
Border-radius: 8px
Position: Top-left
Background: #F5F5F5 (if image loading)
Border: 1px solid #D9DDE0

States:
- Loading: Skeleton shimmer
- Success: Document preview image
- Error: Error icon (red)

Image fit: cover (cropped to square)
```

#### Document Name
```
Font: Inter 15px Semibold
Color: #2C3539 (Charcoal)
Max-width: calc(100% - 80px - 32px) (space for thumbnail + menu)
Truncate: Ellipsis after 1 line
Line-height: 20px
```

#### Classification Badge
```
Icon + Text + Confidence:
📄 Receipt • 95% confident

Font: Inter 13px Regular
Color: #6B7680 (Slate)
Icon size: 16×16px
Spacing: 4px between elements
```

#### Metadata Row
```
Time + Extracted Data:
"Uploaded 2 hours ago" (if not classified yet)
"$47.50 • Whole Foods" (after classification)

Font: Inter 12px Regular
Color: #6B7680 (Slate)
Truncate: Ellipsis after 1 line
```

#### Action Buttons
```
Two buttons side by side:
[ View ] [ Create Expense ]

Button style: Secondary (outlined)
Height: 36px
Padding: 8px 16px
Font: Inter 13px Medium
Gap between buttons: 8px

Layout:
- Horizontal flex
- Equal width (flex: 1)
- Responsive: Stack vertically on small screens (<350px)
```

#### Context Menu (···)
```
Position: Top-right corner
Size: 32×32px (tap area 48×48px)
Icon: Three dots vertical
Color: #6B7680

Menu options:
- Edit Category
- Rename
- Download
- Link to Expense
- Delete
```

### States

#### Default State
```
Background: #FFFFFF
Border: None
Shadow: 0px 2px 8px rgba(44,53,57,0.08)
```

#### Hover State (Desktop)
```
Background: #FFFFFF
Border: None
Shadow: 0px 4px 12px rgba(44,53,57,0.12)
Cursor: pointer
Transition: 150ms ease-out
```

#### Active State (Tap/Click)
```
Background: #FAF7F2
Transform: scale(0.98)
Transition: 100ms ease-out
```

#### Loading State
```
Thumbnail: Skeleton shimmer
Text: Skeleton bars
Buttons: Disabled (opacity 0.5)
Processing indicator: Spinner overlay on thumbnail
```

#### Error State
```
Thumbnail: Red X icon on #FFF5F5 background
Badge: "❌ Classification failed"
Badge color: #D94A3D (error red)
Buttons: Only "Retry" and "Delete" enabled
Border: 1px solid #D94A3D
```

#### Success State (After Classification)
```
Badge: Green checkmark + "✓ Classified"
Brief animation: Card pulses once (scale 1 → 1.02 → 1)
Duration: 400ms
Easing: ease-out
```

### Responsive Behavior

#### Mobile (375px)
```
Width: 335px (screen minus 20px margins)
Thumbnail: 64×64px
Buttons: Horizontal layout
Font sizes: As specified
```

#### Tablet (768px)
```
Width: 360px (in grid layout)
Thumbnail: 80×80px
Buttons: Horizontal layout
Font sizes: +1px
```

#### Desktop (1024px+)
```
Width: 400px (max-width)
Thumbnail: 80×80px
Buttons: Horizontal layout
Font sizes: +1px
Hover effects enabled
```

### Accessibility

#### ARIA Labels
```html
<article
  role="article"
  aria-label="Document: Receipt uploaded 2 hours ago"
>
  <img
    src="..."
    alt="Receipt preview from Whole Foods, $47.50"
  />
  <button aria-label="View document details">
    View
  </button>
  <button aria-label="Create expense from receipt">
    Create Expense
  </button>
  <button
    aria-label="More options"
    aria-haspopup="menu"
  >
    ···
  </button>
</article>
```

#### Keyboard Navigation
```
Tab order:
1. Card (focus entire card)
2. View button
3. Create Expense button
4. Context menu button

Enter/Space on card: Open document detail
Enter/Space on buttons: Execute action
Escape: Close context menu
```

### Animations

#### Appear Animation (When Uploaded)
```
Initial: opacity 0, translateY(-20px)
Final: opacity 1, translateY(0)
Duration: 300ms
Easing: ease-out
Delay: 0ms
```

#### Classification Complete
```
Badge changes:
  "Processing..." → "✓ Receipt • 95% confident"
Badge animation:
  Scale: 1 → 1.1 → 1
  Duration: 300ms
  Easing: ease-out
Haptic: Success pattern
```

#### Delete Animation
```
Card:
  opacity: 1 → 0
  height: auto → 0
  margin-bottom: 16px → 0
Duration: 300ms
Easing: ease-in
On complete: Remove from DOM
```

### Code Example (React + TypeScript)

```tsx
interface DocumentCardProps {
  document: {
    id: string;
    filename: string;
    thumbnailUrl: string;
    category?: string;
    confidence?: number;
    uploadedAt: Date;
    metadata?: {
      amount?: number;
      merchant?: string;
    };
    status: 'processing' | 'ready' | 'error';
  };
  onView: (id: string) => void;
  onCreateExpense?: (id: string) => void;
  onDelete: (id: string) => void;
}

export const DocumentCard: React.FC<DocumentCardProps> = ({
  document,
  onView,
  onCreateExpense,
  onDelete,
}) => {
  const [menuOpen, setMenuOpen] = useState(false);

  return (
    <div
      className="document-card"
      role="article"
      aria-label={`Document: ${document.filename}`}
    >
      <img
        src={document.thumbnailUrl}
        alt={`Preview of ${document.category || 'document'}`}
        className="thumbnail"
      />

      <div className="content">
        <h3>{document.filename}</h3>

        {document.status === 'processing' && (
          <span className="badge processing">
            <Spinner size="small" />
            Processing...
          </span>
        )}

        {document.status === 'ready' && document.category && (
          <span className="badge success">
            <Icon name={getCategoryIcon(document.category)} />
            {document.category} • {document.confidence}% confident
          </span>
        )}

        {document.status === 'error' && (
          <span className="badge error">
            ❌ Classification failed
          </span>
        )}

        <p className="metadata">
          {document.metadata ? (
            `$${document.metadata.amount} • ${document.metadata.merchant}`
          ) : (
            `Uploaded ${formatRelativeTime(document.uploadedAt)}`
          )}
        </p>
      </div>

      <ContextMenu
        open={menuOpen}
        onOpenChange={setMenuOpen}
      >
        <ContextMenuTrigger aria-label="More options">
          <IconButton icon="more-vertical" />
        </ContextMenuTrigger>
        <ContextMenuContent>
          <ContextMenuItem onSelect={() => {}}>
            Edit Category
          </ContextMenuItem>
          <ContextMenuItem onSelect={() => {}}>
            Rename
          </ContextMenuItem>
          <ContextMenuItem onSelect={() => {}}>
            Download
          </ContextMenuItem>
          <ContextMenuSeparator />
          <ContextMenuItem
            onSelect={() => onDelete(document.id)}
            destructive
          >
            Delete
          </ContextMenuItem>
        </ContextMenuContent>
      </ContextMenu>

      <div className="actions">
        <Button
          variant="secondary"
          onClick={() => onView(document.id)}
        >
          View
        </Button>
        {onCreateExpense && document.metadata && (
          <Button
            variant="secondary"
            onClick={() => onCreateExpense(document.id)}
          >
            Create Expense
          </Button>
        )}
      </div>
    </div>
  );
};
```

---

## 2. Task Item Component

### Purpose
Displays a task with checkbox, details, priority, and swipe actions.

### Visual Design

```
┌────────────────────────────────────────────┐
│ ┃ ☐ Clean the Kitchen                      │ ← Priority bar
│     🕐 2:00 PM  [Household]                 │
└────────────────────────────────────────────┘

With swipe LEFT (delete):
┌────────────────────────────────────────────┐
│ ┃ ☐ Clean the Kitchen           [ Delete ] │
└────────────────────────────────────────────┘

With swipe RIGHT (complete):
┌────────────────────────────────────────────┐
│ [ Complete ]  ☐ Clean the Kitchen          │
└────────────────────────────────────────────┘
```

### Dimensions
```
Width: 335px (full width on mobile)
Height: 72px (default), 88px (with description)
Border-radius: 12px
Padding: 16px
Shadow: 0px 2px 8px rgba(44,53,57,0.08)
Margin-bottom: 12px
```

### Components

#### Priority Indicator (Left Edge)
```
Width: 4px
Height: 100% (full card height)
Border-radius: 12px 0 0 12px (left side only)
Position: Absolute, left: 0

Colors:
- HIGH: #D94A3D (Red)
- MEDIUM: #F4C542 (Yellow)
- LOW: #5B9BD5 (Blue)
- NONE: transparent

Additional indicator (not color alone):
- HIGH: "!" icon in red before checkbox
- MEDIUM: "•" dot in yellow before checkbox
- LOW: Arrow down icon in blue before checkbox
```

#### Checkbox
```
Visual size: 24×24px
Tap area: 48×48px (12px padding)
Border-radius: 6px
Border: 2px solid #D9DDE0
Background: #FFFFFF

Checked state:
- Background: #8BA888 (Sage green)
- Border: None
- Checkmark: White, 2px stroke
- Animation: Scale 1 → 1.1 → 1 (200ms)

Position: 16px from left (after priority bar)
Vertical: Centered
```

#### Task Title
```
Font: Inter 15px Semibold
Color: #2C3539 (Charcoal)
Line-height: 20px
Max-width: calc(100% - 56px) (space for checkbox)
Truncate: Ellipsis after 1 line

Completed state:
- Color: #6B7680 (60% opacity)
- Text-decoration: line-through
- Text-decoration-color: #6B7680
- Transition: 200ms linear
```

#### Task Description (Optional)
```
Font: Inter 13px Regular
Color: #6B7680 (Slate)
Line-height: 18px
Max-width: Same as title
Truncate: Ellipsis after 1 line
Margin-top: 4px
```

#### Metadata Row
```
Time + Category tag + Recurring indicator

Layout:
🕐 2:00 PM  ↻  [Household]

Time:
- Font: Inter 12px Regular
- Color: #6B7680
- Icon: 16×16px clock
- Icon-text gap: 6px

Recurring indicator (if applicable):
- Icon: ↻ (circular arrow)
- Size: 12×12px
- Color: #6B7680
- Margin: 0 8px

Category tag: See [Category Tag Component](#14-category-tag)
```

### States

#### Default State
```
Background: #FFFFFF
Border: None
Shadow: 0px 2px 8px rgba(44,53,57,0.08)
Checkbox: Unchecked
Title: Normal weight, full color
```

#### Hover State (Desktop)
```
Background: #FAF7F2
Shadow: 0px 4px 12px rgba(44,53,57,0.12)
Cursor: pointer
Transition: 150ms ease-out
```

#### Active State (Tap)
```
Background: #FAF7F2
Transform: scale(0.98)
Transition: 100ms ease-out
Haptic: Light impact
```

#### Completed State
```
Checkbox: Checked (green background, white checkmark)
Title: Struck through, 60% opacity
Description: 60% opacity
Time/Tags: 60% opacity
Animation sequence:
  1. Checkbox fills (200ms)
  2. Checkmark draws (150ms)
  3. Text strikes through (200ms)
  4. Card fades slightly (300ms)
Haptic: Success pattern
```

#### Overdue State
```
Border: 1px solid #D94A3D (error red)
Background: #FFF5F5 (light red tint)
Time text: Color changes to #D94A3D
Time text: "Due 2 days ago" (relative)
Priority: Forced to HIGH
```

#### Swiping State (Left - Delete)
```
Card translates left: 0 → -80px
Reveals delete button behind card
Delete button:
  - Width: 80px
  - Height: 100%
  - Background: #D94A3D (red)
  - Text: "Delete" white
  - Position: Fixed to right edge
  - Tap area: Full 80×72px
```

#### Swiping State (Right - Complete)
```
Card translates right: 0 → 80px
Reveals complete button behind card
Complete button:
  - Width: 80px
  - Height: 100%
  - Background: #8BA888 (green)
  - Text: "Complete" white
  - Icon: Checkmark
  - Position: Fixed to left edge
  - Tap area: Full 80×72px
```

### Interactions

#### Tap on Card
```
Action: Open task detail view
Animation: Push transition (slide left)
Duration: 300ms
```

#### Tap on Checkbox
```
Action: Toggle complete/incomplete
Animation: See completed state animation
Stops propagation (doesn't open detail)
Optimistic update (update immediately, sync background)
```

#### Long Press (500ms)
```
Action: Open context menu (bottom sheet)
Haptic: Medium impact
Menu options:
  - Edit Task
  - Mark Complete / Mark Incomplete
  - Duplicate
  - Share
  - Delete
```

#### Swipe Left (>50% of width)
```
Threshold: 50% of card width (167px)
Reveal: Delete button
Spring back if released <50%
Commit if released >50%
Delete confirmation: None (undo toast shown)
```

#### Swipe Right (>50% of width)
```
Threshold: 50% of card width
Reveal: Complete button
Commit if released >50%
Immediate completion (optimistic)
Undo available via toast (3s window)
```

### Responsive Behavior

#### Mobile (375px)
```
Width: 343px (screen minus 32px margins)
Height: 72px (no description), 88px (with description)
Swipe enabled
```

#### Tablet (768px)
```
Width: 360px (in grid)
Height: Same
Swipe enabled (touch screen)
Hover effects enabled
```

#### Desktop (1024px+)
```
Width: 400px (max)
Height: Same
Swipe disabled (no touch)
Hover effects enabled
Click checkbox or use context menu
```

### Accessibility

#### ARIA Labels
```html
<div
  role="listitem"
  aria-label="Task: Clean the Kitchen, due at 2:00 PM, high priority"
>
  <button
    role="checkbox"
    aria-checked="false"
    aria-label="Mark task complete"
  >
    ☐
  </button>

  <button
    aria-label="View task details"
    onClick={openDetail}
  >
    Clean the Kitchen
    <span aria-label="Due at 2:00 PM">🕐 2:00 PM</span>
    <span aria-label="Category: Household">[Household]</span>
  </button>
</div>
```

#### Keyboard Navigation
```
Tab: Focus card
Space: Toggle checkbox
Enter: Open task detail
Shift+Delete: Delete task (with confirmation)
Shift+D: Duplicate task
Escape: Blur focus
```

#### Screen Reader Announcements
```
On complete:
"Task marked complete: Clean the Kitchen"

On delete:
"Task deleted: Clean the Kitchen. Undo available for 3 seconds"

On update:
"Task updated: Clean the Kitchen now due at 3:00 PM"
```

### Animations

#### Appear (New Task)
```
Initial: opacity 0, translateY(-20px), scale(0.95)
Final: opacity 1, translateY(0), scale(1)
Duration: 300ms
Easing: cubic-bezier(0.34, 1.56, 0.64, 1) (spring)
```

#### Complete Animation
```
Step 1: Checkbox fill
  - Duration: 200ms
  - Easing: ease-out

Step 2: Checkmark draw
  - Duration: 150ms
  - Easing: cubic-bezier(0.68, -0.55, 0.265, 1.55) (elastic)

Step 3: Text strikethrough
  - Duration: 200ms
  - Easing: linear
  - Stroke draws from left to right

Step 4: Card fade
  - Opacity: 1 → 0.6
  - Duration: 300ms
  - Easing: ease-out

Step 5: Card slide out (after 3s or user scrolls away)
  - TranslateY: 0 → -72px
  - Opacity: 0.6 → 0
  - Height: 72px → 0px
  - Margin-bottom: 12px → 0px
  - Duration: 300ms
  - Easing: ease-in
```

#### Swipe Gesture
```
Follow finger: TranslateX matches touch position
Resistance: Applies when swiped >80px (can't swipe beyond reveal)
Spring back: Cubic-bezier spring when released <50%
  - Duration: 300ms
  - Easing: cubic-bezier(0.34, 1.56, 0.64, 1)
```

### Code Example

```tsx
interface TaskItemProps {
  task: {
    id: string;
    title: string;
    description?: string;
    dueDate?: Date;
    priority: 'high' | 'medium' | 'low' | 'none';
    category: string;
    isRecurring: boolean;
    isCompleted: boolean;
    isOverdue: boolean;
  };
  onToggleComplete: (id: string) => void;
  onDelete: (id: string) => void;
  onEdit: (id: string) => void;
}

export const TaskItem: React.FC<TaskItemProps> = ({
  task,
  onToggleComplete,
  onDelete,
  onEdit,
}) => {
  const [{ x }, api] = useSpring(() => ({ x: 0 }));
  const bind = useDrag(
    ({ down, movement: [mx], cancel }) => {
      // Swipe left: delete
      if (mx < -50 && !down) {
        onDelete(task.id);
        cancel();
      }
      // Swipe right: complete
      else if (mx > 50 && !down) {
        onToggleComplete(task.id);
        cancel();
      }
      // Update position
      else {
        api.start({ x: down ? mx : 0 });
      }
    },
    { axis: 'x', bounds: { left: -80, right: 80 } }
  );

  return (
    <div className="task-item-container">
      {/* Swipe actions (behind card) */}
      <div className="swipe-action swipe-complete">
        Complete
      </div>
      <div className="swipe-action swipe-delete">
        Delete
      </div>

      {/* Main card */}
      <animated.div
        {...bind()}
        style={{ x }}
        className={cn(
          'task-item',
          task.isCompleted && 'completed',
          task.isOverdue && 'overdue',
          `priority-${task.priority}`
        )}
        role="listitem"
      >
        {/* Priority indicator */}
        {task.priority !== 'none' && (
          <div
            className={`priority-bar priority-${task.priority}`}
            aria-hidden="true"
          />
        )}

        {/* Checkbox */}
        <Checkbox
          checked={task.isCompleted}
          onCheckedChange={() => onToggleComplete(task.id)}
          aria-label="Mark task complete"
        />

        {/* Content */}
        <div className="task-content">
          <h3>{task.title}</h3>
          {task.description && (
            <p className="description">{task.description}</p>
          )}

          <div className="metadata">
            {task.dueDate && (
              <span className="time">
                <ClockIcon />
                {formatTaskTime(task.dueDate, task.isOverdue)}
              </span>
            )}

            {task.isRecurring && (
              <span className="recurring" title="Repeats daily">
                ↻
              </span>
            )}

            <CategoryTag category={task.category} />
          </div>
        </div>
      </animated.div>
    </div>
  );
};
```

---

## 3. Expense Entry Form

### Purpose
Quick form for manual expense entry, optimized for speed (target: <10 seconds).

### Visual Design

```
┌────────────────────────────────────────────┐
│  Add Expense                         [ X ] │
├────────────────────────────────────────────┤
│                                            │
│  Amount *                                  │
│  ┌──────────────────────────────────────┐ │
│  │  $ 47.50                             │ │
│  └──────────────────────────────────────┘ │
│                                            │
│  Category *                                │
│  ┌──────────────────────────────────────┐ │
│  │  🍕 Groceries               ▼        │ │
│  └──────────────────────────────────────┘ │
│                                            │
│  Date *                                    │
│  ┌──────────────────────────────────────┐ │
│  │  📅 Today, Nov 8                 ▼   │ │
│  └──────────────────────────────────────┘ │
│                                            │
│  Merchant (optional)                       │
│  ┌──────────────────────────────────────┐ │
│  │  Whole Foods                         │ │
│  └──────────────────────────────────────┘ │
│                                            │
│  Notes (optional)                          │
│  ┌──────────────────────────────────────┐ │
│  │  Weekly grocery shopping             │ │
│  └──────────────────────────────────────┘ │
│                                            │
│  Linked Receipt                            │
│  ┌──────────────────────────────────────┐ │
│  │  Receipt_2024-11-08.jpg      [ X ]  │ │
│  └──────────────────────────────────────┘ │
│  [ Link Receipt ]                          │
│                                            │
│            [ Cancel ]  [ Save ]            │
│                                            │
└────────────────────────────────────────────┘
```

### Dimensions
```
Container: Bottom sheet modal
Initial height: 70% of screen
Max height: 90% of screen (scrollable)
Padding: 20px
Background: #FFFFFF
Border-radius: 20px 20px 0 0 (top corners only)
```

### Form Fields

#### Amount Input (Required)
```
Label: "Amount *"
Font: Inter 13px Medium
Color: #2C3539

Input:
- Type: number (decimal)
- Prefix: "$" (or currency symbol)
- Font: Inter 18px Semibold
- Color: #2C3539
- Height: 48px
- Padding: 12px 16px
- Border: 2px solid #D9DDE0
- Border-radius: 8px
- Keyboard: Numeric with decimal
- Autofocus: Yes (opens keyboard immediately)

Validation:
- Required field
- Must be > 0
- Max 2 decimal places
- Error message: "Please enter an amount"

Autocomplete suggestions:
- Recent amounts: $47.50, $82.30, $15.00
- Shown below input as chips
- Tap to populate
```

#### Category Dropdown (Required)
```
Label: "Category *"

Button (trigger):
- Height: 48px
- Padding: 12px 16px
- Border: 2px solid #D9DDE0
- Border-radius: 8px
- Layout: Icon + Text + Chevron
- Font: Inter 15px Regular

Dropdown (bottom sheet):
- Shows all expense categories
- Grouped by type:
  - Frequent (AI-determined from history)
  - Housing
  - Transportation
  - Food & Dining
  - Entertainment
  - Healthcare
  - Other
- Each item: Icon + Name
- Search input at top
- Scrollable list
- Tap to select

Popular categories with icons:
🍕 Groceries
🏠 Rent
⚡ Utilities
🚗 Gas
🎬 Entertainment
🏥 Healthcare
👕 Shopping
```

#### Date Picker (Required)
```
Label: "Date *"

Button (trigger):
- Height: 48px
- Default: "Today, Nov 8"
- Icon: 📅 calendar
- Chevron: ▼

Date picker (bottom sheet):
- Quick options:
  - Today
  - Yesterday
  - Last 7 days (each day listed)
- Calendar view below
- Month/year selector
- Scrollable
- Today highlighted
- Selected date: Terracotta background

Smart suggestions:
- If receipt linked: Use receipt date
- If recurring expense: Suggest next due date
```

#### Merchant Input (Optional)
```
Label: "Merchant (optional)"

Input:
- Type: text
- Height: 48px
- Placeholder: "e.g., Whole Foods"
- Font: Inter 15px Regular
- Autocomplete: Recent merchants

Autocomplete:
- Shows after typing 2+ characters
- Recent merchants shown first
- Fuzzy search
- Tap to populate
```

#### Notes Textarea (Optional)
```
Label: "Notes (optional)"

Textarea:
- Height: 80px (auto-expand to 120px)
- Placeholder: "Add details..."
- Font: Inter 14px Regular
- Line-height: 20px
- Max-length: 500 characters
- Character counter: "245/500" (bottom-right)
```

#### Receipt Link (Optional)
```
Label: "Linked Receipt"

States:

No receipt:
[ + Link Receipt ] button
- Style: Ghost button
- Icon: Paperclip
- Opens document picker

Receipt linked:
┌──────────────────────────────────────┐
│  📄 Receipt_2024-11-08.jpg    [ X ] │
│  $47.50 • Whole Foods                │
└──────────────────────────────────────┘
- Small document card
- Shows thumbnail + filename
- Shows extracted data (amount, merchant)
- [X] button to unlink
```

#### Action Buttons
```
Bottom fixed bar:
[ Cancel ]  [ Save ]

Layout:
- Horizontal flex
- Equal width buttons
- 8px gap

Cancel button:
- Style: Secondary (outlined)
- Text: "Cancel"
- Action: Close modal (confirm if changes made)

Save button:
- Style: Primary (Terracotta)
- Text: "Save" or "Add Expense"
- Disabled: If required fields empty
- Loading: Spinner + "Saving..."
- Success: Checkmark + "Saved!" (200ms)
```

### States

#### Default State
```
Form: Empty (except autofilled date = today)
Amount input: Focused (keyboard open)
Save button: Disabled
```

#### Filling State
```
As user types: Real-time validation
Invalid field: Red border, error text below
Valid field: Border returns to normal
Save button: Enabled when all required fields valid
```

#### Loading State (After Save)
```
All inputs: Disabled (opacity 0.5)
Save button:
  - Text: "Saving..."
  - Spinner: Small, left of text
  - Disabled: Yes
Form: Not dismissible
```

#### Success State
```
Save button changes:
  - Background: #8BA888 (green)
  - Icon: Checkmark
  - Text: "Saved!"
  - Duration: 500ms

Then:
  - Modal closes automatically
  - Parent list updates with new expense
  - Toast shown: "Expense added"
```

#### Error State (Save Failed)
```
Error banner at top:
┌────────────────────────────────────────────┐
│  ⚠️ Couldn't save expense                  │
│  Please check your connection      [ X ]   │
└────────────────────────────────────────────┘

Save button: Returns to "Save" (enabled)
Form: Editable
User can: Retry or cancel
```

### Interactions

#### Open Modal
```
Trigger: FAB, "Add Expense" button, or "Create Expense" from receipt
Animation: Slide up from bottom
Duration: 300ms
Easing: ease-out
Backdrop: Fade in (200ms)
```

#### Keyboard Handling
```
Amount input opens: Numeric keyboard
Text inputs open: Default keyboard
Textarea opens: Default keyboard with return key
Tab: Navigate to next field
Shift+Tab: Navigate to previous field
Enter: Submit form (if valid)
Escape: Close modal (if no changes, or confirm)
```

#### Autosave Draft (If User Exits)
```
If user closes modal with changes:
1. Show confirmation:
   "Save draft?"
   [ Discard ]  [ Save Draft ]

2. If "Save Draft":
   - Save to local storage
   - Key: "expense-draft-{userId}"
   - On next open: Restore draft
   - Show banner: "Draft restored"

3. If "Discard":
   - Clear form
   - Clear local storage
```

### Responsive Behavior

#### Mobile (375px)
```
Modal: Bottom sheet (70% height)
Draggable: Yes (drag handle at top)
Fields: Full width
Buttons: Full width, stacked
Keyboard: Pushes modal up
```

#### Tablet (768px)
```
Modal: Center dialog (600px wide, auto height)
Fields: Two columns for short fields (amount, date)
Buttons: Horizontal, bottom-right
```

#### Desktop (1024px+)
```
Modal: Center dialog (500px wide)
Hover states: On buttons, dropdowns
Focus states: Visible outlines
Tab navigation: Smooth
```

### Accessibility

```html
<form
  role="form"
  aria-label="Add expense"
  onSubmit={handleSubmit}
>
  <label for="amount">
    Amount
    <abbr title="required" aria-label="required">*</abbr>
  </label>
  <input
    id="amount"
    type="number"
    step="0.01"
    required
    aria-required="true"
    aria-invalid={errors.amount ? "true" : "false"}
    aria-describedby={errors.amount ? "amount-error" : undefined}
  />
  {errors.amount && (
    <p id="amount-error" role="alert">
      {errors.amount}
    </p>
  )}

  <label for="category">
    Category
    <abbr title="required" aria-label="required">*</abbr>
  </label>
  <select
    id="category"
    required
    aria-required="true"
  >
    <option value="">Select category</option>
    <option value="groceries">🍕 Groceries</option>
    {/* ... */}
  </select>

  <div role="group" aria-labelledby="buttons-label">
    <button type="button" onClick={onCancel}>
      Cancel
    </button>
    <button type="submit" disabled={!isValid}>
      Save
    </button>
  </div>
</form>
```

### Performance Optimization

#### Target: <10 seconds to add expense

```
Tap "Add Expense": 0-1s
  → Modal opens: 0.3s
  → Keyboard appears: 0.2s
  → User ready to type: 0.5s

Type amount: 1-2s
  → "47.50" = 5 key presses = ~1.5s

Select category: 2-3s
  → Tap dropdown: 0.5s
  → Find category: 1s
  → Tap to select: 0.5s
  → Dropdown closes: 0.3s

Review date: 1s
  → Default is "Today" (pre-filled)
  → User glances: 1s

Tap Save: 3-4s
  → User moves thumb: 0.5s
  → Tap button: 0.2s
  → API call: 1-2s (optimistic, updates immediately)
  → Modal closes: 0.3s
  → Toast shown: 0.2s

TOTAL: 7-11 seconds
TARGET: <10 seconds ✓

Optimizations:
1. Autofocus amount field (keyboard ready)
2. Pre-fill date = today
3. Smart category suggestions based on amount/merchant
4. Autocomplete merchant names
5. Optimistic updates (save locally, sync background)
6. Link receipt automatically if coming from receipt view
7. Pre-populate amount/merchant from receipt metadata
```

---

## 4. Budget Progress Bar

### Purpose
Visual representation of spending vs. budget, with clear status indicators.

### Visual Design

```
Category view (collapsed):
┌────────────────────────────────────────────┐
│  Groceries                          $345   │
│  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━░░  68%   │
│  $273 of $400                        $127  │
└────────────────────────────────────────────┘

Expanded view (tap to expand):
┌────────────────────────────────────────────┐
│  Groceries                          $345   │
│  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━░░  68%   │
│  $273 of $400 budget • $127 remaining      │
│                                            │
│  Recent expenses:                          │
│  Nov 8  Whole Foods          $47.50        │
│  Nov 6  Trader Joe's         $82.30        │
│  Nov 3  Costco              $143.25        │
│                                            │
│  [ View All ]                              │
└────────────────────────────────────────────┘
```

### Dimensions
```
Width: 335px (full width on mobile)
Height: 64px (collapsed), auto (expanded)
Padding: 16px
Border-radius: 12px
Background: #FFFFFF
Shadow: 0px 2px 8px rgba(44,53,57,0.08)
Margin-bottom: 12px
```

### Components

#### Category Header
```
Layout: [Icon] [Name]     [Amount]

Icon:
- Size: 24×24px
- Category-specific (🍕, 🏠, ⚡, 🚗)
- Color: Matches category

Name:
- Font: Inter 15px Semibold
- Color: #2C3539
- Line-height: 20px

Amount (Spent):
- Font: Inter 17px Bold
- Color: Varies by status:
  - Normal (0-79%): #2C3539
  - Warning (80-99%): #F4C542
  - Danger (100%+): #D94A3D
- Position: Right-aligned
```

#### Progress Bar
```
Height: 8px
Border-radius: 4px
Width: 100%
Margin: 8px 0

Track (background):
- Color: #D9DDE0 (Silver Mist)
- Opacity: 0.3

Fill (progress):
- Height: 8px
- Border-radius: 4px
- Colors based on percentage:
  - 0-79%: #8BA888 (green, on track)
  - 80-99%: #F4C542 (yellow, approaching limit)
  - 100-119%: #F4A347 (orange, over budget)
  - 120%+: #D94A3D (red, way over budget)

Animation:
- On appear: Width animates from 0 to percentage
- Duration: 800ms
- Easing: ease-out
- Delay: 200ms (stagger for multiple bars)
```

#### Status Text
```
Layout: [Spent] of [Budget] • [Remaining]

Examples:
- "$273 of $400 • $127 remaining" (under budget)
- "$384 of $400 • $16 remaining" (close to limit)
- "$425 of $400 • $25 over" (over budget)

Font: Inter 12px Regular
Color: #6B7680
Spent amount: Bold
Remaining/Over:
  - Color: #8BA888 if remaining
  - Color: #D94A3D if over

Percentage badge:
- Position: Right of progress bar
- Font: Inter 12px Medium
- Color: Matches fill color
- Background: Matching color at 10% opacity
- Padding: 4px 8px
- Border-radius: 12px
- Examples: "68%", "94%", "112%"
```

### States

#### Normal (0-79% of budget)
```
Fill color: #8BA888 (green)
Percentage text: #8BA888
Status: "$127 remaining"
Icon: None (all good)
```

#### Warning (80-99% of budget)
```
Fill color: #F4C542 (yellow)
Percentage text: #F4C542
Status: "$16 remaining"
Icon: ⚠️ warning icon (optional)
Animation: Subtle pulse on bar (once on load)
```

#### Danger (100-119% over budget)
```
Fill color: #F4A347 (orange)
Percentage text: #D94A3D (red)
Status: "$25 over budget"
Icon: ⚠️ warning icon (red)
Background tint: #FFF5F5 (light red)
```

#### Critical (120%+ over budget)
```
Fill color: #D94A3D (red)
Percentage text: #D94A3D
Status: "$125 over budget"
Icon: 🚨 alert icon
Background tint: #FFF5F5
Border: 1px solid #D94A3D
Animation: Gentle shake (once on load, 300ms)
Notification: Shows alert badge on Budget tab
```

#### Expanded State
```
Height: Auto (increases to show expenses)
Recent expenses shown:
- Up to 3 recent transactions
- Each: Date | Merchant | Amount
- Tap expense: Go to expense detail
- "View All" button at bottom

Animation:
- Smooth height transition
- Duration: 300ms
- Easing: ease-out
- Chevron rotates: ▼ → ▲
```

### Interactions

#### Tap to Expand/Collapse
```
Tap anywhere on card:
→ Expands to show recent expenses
→ Chevron rotates
→ Height animates
→ Content fades in (200ms delay)

Tap again:
→ Collapses
→ Chevron rotates back
→ Height animates
→ Content fades out
```

#### Tap "View All"
```
Action: Navigate to category expense detail view
Shows: All expenses for this category this month
Filters: Can change month, view history
```

#### Tap Individual Expense
```
Action: Open expense detail/edit modal
User can: Edit amount, category, date, notes
User can: Delete expense
```

### Responsive Behavior

#### Mobile (375px)
```
Width: 343px (screen minus 32px margins)
Stack vertically: All elements full width
Font sizes: As specified
Tap to expand: Yes
```

#### Tablet (768px)
```
Width: 360px (in grid, can show 2 columns)
Font sizes: +1px
Tap to expand: Yes
```

#### Desktop (1024px+)
```
Width: 400px (max)
Hover: Card elevation increases
Cursor: pointer
Click to expand: Yes
Hover on expenses: Background highlight
```

### Accessibility

```html
<article
  role="article"
  aria-label="Groceries budget: $273 spent of $400, 68%"
  aria-expanded={isExpanded}
>
  <button
    onClick={toggleExpand}
    aria-label={isExpanded ? "Collapse details" : "Expand details"}
  >
    <div className="header">
      <span aria-hidden="true">🍕</span>
      <h3>Groceries</h3>
      <span className="amount">$345</span>
    </div>

    <div
      role="progressbar"
      aria-valuenow={68}
      aria-valuemin={0}
      aria-valuemax={100}
      aria-label="68% of budget used"
    >
      <div className="progress-bar">
        <div
          className="fill"
          style={{ width: '68%' }}
        />
      </div>
    </div>

    <p className="status">
      <strong>$273</strong> of $400 budget •
      <span className="remaining">$127 remaining</span>
    </p>
  </button>

  {isExpanded && (
    <div className="expenses">
      <h4>Recent expenses:</h4>
      <ul role="list">
        <li>
          <time dateTime="2024-11-08">Nov 8</time>
          <span>Whole Foods</span>
          <span>$47.50</span>
        </li>
        {/* ... */}
      </ul>
      <button>View All</button>
    </div>
  )}
</article>
```

### Animations

#### Progress Bar Fill
```
Initial: width 0%
Final: width ${percentage}%
Duration: 800ms
Easing: cubic-bezier(0.4, 0.0, 0.2, 1)
Delay: ${index * 100}ms (stagger for multiple bars)
```

#### Warning Pulse (80-99%)
```
Trigger: On component mount, if in warning state
Animation:
  scale: 1 → 1.05 → 1
Duration: 600ms
Easing: ease-in-out
Iterations: 1 (once only)
```

#### Danger Shake (120%+)
```
Trigger: On component mount, if critical
Animation:
  translateX: 0 → -5px → 5px → -5px → 0
Duration: 300ms
Easing: ease-in-out
Iterations: 1 (once only)
```

#### Expand/Collapse
```
Expand:
  height: 64px → auto
  opacity (content): 0 → 1
  duration: 300ms
  easing: ease-out

Collapse:
  height: auto → 64px
  opacity (content): 1 → 0
  duration: 250ms
  easing: ease-in
```

---

**[Document continues with remaining 11 components...]**

Due to length constraints, I'm providing the first 4 comprehensive component specifications. Would you like me to continue with the remaining components (Classification Badge, Empty State, Error State, Loading Skeleton, Bottom Sheet, Toast, FAB, Search, Date Picker, Category Tag, Priority Indicator), or would you prefer I move on to creating the other deliverables (User Flows, Interaction Patterns, Accessibility Guide)?

Each component follows the same detailed format:
- Purpose & visual design
- Exact dimensions & specifications
- All states (default, hover, active, loading, error, success)
- Interactions & gestures
- Responsive behavior
- Accessibility (ARIA, keyboard nav, screen reader)
- Animations with timing
- Code examples

Let me know how you'd like to proceed!
