# Homefy Mobile Interaction Patterns

**Version:** 1.0
**Date:** 2025-11-08
**Status:** Ready for Implementation
**Designer:** UI/UX Design Team

---

## Table of Contents

1. [Touch Gestures](#touch-gestures)
2. [Navigation Patterns](#navigation-patterns)
3. [Form Interactions](#form-interactions)
4. [Camera & Photo Capture](#camera--photo-capture)
5. [Offline Interactions](#offline-interactions)
6. [Haptic Feedback](#haptic-feedback)
7. [Pull-to-Refresh](#pull-to-refresh)
8. [Swipe Gestures](#swipe-gestures)
9. [Long Press Actions](#long-press-actions)
10. [Loading & Progress Indicators](#loading--progress-indicators)

---

## 1. Touch Gestures

### Tap (Single Touch)
```
Duration: <300ms
Behavior: Primary action
Target size: 48×48px minimum
Feedback:
  - Visual: Scale down (0.95) during press
  - Haptic: Light impact (iOS), short vibrate (Android)
  - Timing: Immediate on touch down

Examples:
- Buttons: Execute action
- Cards: Open detail view
- Checkboxes: Toggle state
- Links: Navigate
```

### Double Tap
```
Duration: Two taps within 300ms
Behavior: Quick action (context-specific)
Not used in Homefy POC (avoid accidental triggers)
Reserved for future: Quick complete, quick favorite
```

### Long Press
```
Duration: Hold for 500ms
Behavior: Opens context menu
Target size: No minimum (entire card tappable)
Feedback:
  - Visual: Card scales up slightly (1.02)
  - Haptic: Medium impact at 500ms mark
  - Visual: Context menu appears (bottom sheet)

Examples:
- Task card: Edit, Complete, Duplicate, Delete
- Document card: Edit Category, Rename, Download, Delete
- Expense item: Edit, Duplicate, Delete

Cancel: Move finger >20px before release
```

### Swipe
```
Types: Left, Right, Up, Down
Threshold: 50% of element width or 100px (whichever is smaller)
Velocity: Minimum 0.3px/ms
Feedback:
  - Visual: Element follows finger
  - Resistance: After threshold, hard to swipe further
  - Haptic: Light impact when threshold reached

See [Swipe Gestures](#8-swipe-gestures) for detailed specs
```

### Pinch
```
Not used in Homefy POC
Reserved for future:
- Image zoom in document viewer
- Calendar time scale adjustment
```

### Drag & Drop
```
Used for: Document upload (drag from files app)
Trigger: Long press (500ms) + move
Feedback:
  - Visual: Element lifts (shadow increases, z-index up)
  - Visual: Drop zones highlight when dragging over
  - Haptic: Light impact on lift, medium on drop

Drop zones:
- Document upload area: Entire screen when dragging image
- Calendar: Date cells when dragging task
```

---

## 2. Navigation Patterns

### Bottom Tab Navigation
```
Usage: Primary navigation between 5 main sections
Tabs: Home, Tasks, Calendar, Shopping, More

Interaction:
- Tap: Navigate to section
- Feedback:
  - Visual: Icon color changes to Terracotta
  - Visual: Text weight increases (500 → 600)
  - Visual: Small scale animation (1 → 1.05 → 1, 200ms)
  - Haptic: Selection change (iOS), light vibrate (Android)
  - No page transition if already on tab

Behavior:
- Always visible (fixed bottom)
- Scroll position maintained per tab
- Active tab highlighted
- Badge notifications (number overlay)

Accessibility:
- Role: tablist
- Each tab: role="tab", aria-selected
- Tab panels: role="tabpanel"
- Keyboard: Arrow keys to navigate tabs
```

### Page Transitions
```
Forward navigation (push):
- Animation: Slide from right
- Duration: 300ms
- Easing: ease-out
- Previous page: Slides left (scale 0.95, opacity 0.8)

Back navigation (pop):
- Animation: Slide from left
- Duration: 300ms
- Easing: ease-out
- Current page: Slides right

Modal presentation:
- Animation: Slide up from bottom
- Duration: 300ms
- Easing: ease-out
- Backdrop: Fade in (200ms)

Modal dismissal:
- Animation: Slide down to bottom
- Duration: 250ms
- Easing: ease-in
- Backdrop: Fade out (200ms)
```

### Back Button
```
Position: Top-left corner
Size: 48×48px tap area
Icon: Left-pointing arrow (<)
Color: #2C3539 (Charcoal)

Interaction:
- Tap: Go back to previous screen
- Feedback:
  - Visual: Slight opacity change (1 → 0.7)
  - Haptic: Light impact
- Animation: Page transition (pop)

Behavior:
- Shown on detail/secondary screens
- Hidden on primary tab screens
- Hardware back button (Android): Same behavior
- Swipe from left edge: Same behavior (iOS gesture)
```

### Swipe Back (iOS Edge Gesture)
```
Trigger: Swipe from left edge of screen
Threshold: 50% of screen width
Behavior: Go back to previous screen
Feedback:
  - Visual: Current page follows finger
  - Visual: Previous page slides in from left
  - Resistance: Applies at 80% swipe
  - Haptic: Light impact at completion

Cancel: Release before threshold
Commit: Release after threshold or fast velocity
```

---

## 3. Form Interactions

### Text Input
```
Focus behavior:
- Tap: Focus input, show keyboard
- Visual: Border changes from #D9DDE0 to #E07856 (2px)
- Visual: Cursor appears, blinking
- Timing: Keyboard appears within 200ms

Keyboard types:
- Default: email, text, search
- Numeric: amount, phone
- Decimal: currency, measurements
- URL: web addresses
- Date: date picker (not keyboard)

Auto-capitalize:
- None: email, username
- Words: name, merchant
- Sentences: notes, description

Autocomplete:
- Email: Suggests previous emails
- Merchant: Suggests recent merchants
- Category: Suggests based on amount/context
- Display: Below input as chips
- Select: Tap chip to populate

Clear button:
- Position: Right side of input
- Icon: × (X)
- Shown: When input has text and is focused
- Action: Clear all text
- Size: 32×32px tap area
```

### Select Dropdown
```
Mobile behavior: Bottom sheet picker
Desktop behavior: Dropdown menu

Mobile:
- Tap: Open bottom sheet
- Sheet height: 50-70% of screen
- Content: Scrollable list
- Search: Input at top (for long lists)
- Select: Tap item
- Feedback: Item background flashes, sheet closes
- Duration: 200ms

Categories grouping:
- Popular (based on usage)
- All categories (alphabetical or by type)
- Recently used

Visual:
- Selected item: Checkmark icon (right side)
- Item height: 48px
- Item font: Inter 15px Regular
- Spacing: 2px between items
```

### Checkbox
```
Visual: 24×24px square, 6px border-radius
Tap area: 48×48px (12px padding)
Border: 2px solid #D9DDE0

Interaction:
- Tap: Toggle checked/unchecked
- Feedback:
  - Visual: Border flashes
  - Visual: Fill animates (scale 1 → 1.1 → 1)
  - Haptic: Light impact
  - Duration: 200ms

Checked state:
- Background: #8BA888 (green) or #E07856 (terracotta)
- Border: None
- Checkmark: White, 2px stroke, animated draw
- Animation: Path draws from bottom-left to top-right
- Duration: 150ms, ease-out

Indeterminate state:
- Background: #6B7680 (gray)
- Icon: Dash (—) instead of checkmark
- Used for: Partial selection (e.g., subtasks)
```

### Toggle Switch
```
Size: 44×24px track, 20×20px thumb
Tap area: 52×32px (4px padding)

Off state:
- Track: #D9DDE0 (gray)
- Thumb: #FFFFFF (white)
- Thumb position: Left

On state:
- Track: #E07856 (terracotta)
- Thumb: #FFFFFF (white)
- Thumb position: Right

Interaction:
- Tap anywhere: Toggle on/off
- Drag thumb: Follow finger, snap at 50%
- Feedback:
  - Visual: Thumb slides to position
  - Visual: Track color transitions
  - Haptic: Light impact on toggle
  - Duration: 200ms, ease-out

Disabled state:
- Opacity: 0.5
- Cursor: not-allowed
- No interaction
```

### Date Picker
```
Trigger: Tap date input field
Opens: Bottom sheet (mobile), popover (desktop)

Quick selections:
- Today
- Tomorrow
- Next Monday
- Pick a date (opens calendar)

Calendar view:
- Month/year header with navigation
- Grid of date cells (44×44px each)
- Today highlighted (border)
- Selected date: Terracotta background
- Swipe: Change month (horizontal swipe)
- Tap date: Select and close picker

Relative dates:
- Display: "Today", "Yesterday", "Last Monday"
- Not: "Nov 8, 2024" (use relative when <7 days)

Time picker (if needed):
- Separate section below date
- Wheel picker (iOS style) or dropdown (Android)
- Hours: 12-hour format with AM/PM
- Minutes: 5-minute increments
```

---

## 4. Camera & Photo Capture

### Opening Camera
```
Trigger: FAB, "Upload Document" button, camera icon
Transition: Full-screen takeover
Animation: Expand from trigger button
Duration: 300ms
Easing: ease-out

Permissions:
- First time: Request camera permission
- Dialog: "Homefy needs camera access to scan receipts"
- Denied: Show settings link
```

### Camera View (Full Screen)
```
Layout:
┌────────────────────────────────────┐
│  [X]            📸          [⚡]   │ ← Top controls
│                                    │
│                                    │
│    ┌────────────────────────┐     │
│    │                        │     │ ← Guide frame
│    │  Position document     │     │
│    │  within frame          │     │
│    │                        │     │
│    └────────────────────────┘     │
│                                    │
│                                    │
│          [  Capture  ]             │ ← Shutter button
│                                    │
└────────────────────────────────────┘

Controls:
- [X] Close: Exit camera, return to previous screen
- [📸] Flip: Switch front/back camera (if available)
- [⚡] Flash: Toggle auto/on/off (cycles through)
- [Capture]: Large button, 80×80px circle

Guide frame:
- Dashed border: 2px, white, 50% opacity
- Corner indicators: L-shaped brackets
- Size: 300×400px (portrait receipt size)
- Purpose: Help user align document
```

### Capture Interaction
```
Trigger: Tap capture button
Feedback:
- Visual: Screen flashes white (100ms)
- Visual: Shutter animation (closes/opens, 200ms)
- Audio: Shutter sound (if not muted)
- Haptic: Medium impact
- Visual: Capture button disabled during processing

Processing:
1. Freeze camera feed (show captured frame)
2. Show loading spinner overlay (on captured image)
3. Auto-detect document edges (AI)
4. Crop to detected area (or full if not detected)
5. Enhance contrast/brightness
6. Show preview screen

Duration: 1-2 seconds total
```

### Preview Screen
```
Layout:
┌────────────────────────────────────┐
│  [<] Preview                  [✓]  │ ← Header
│                                    │
│                                    │
│    ┌────────────────────────┐     │
│    │                        │     │ ← Preview image
│    │   Captured document    │     │   (pinch to zoom)
│    │                        │     │
│    └────────────────────────┘     │
│                                    │
│  Processing...                     │ ← Status
│  ━━━━━━━━━━━━━━━━░░░░░░░░░  65%   │ ← Progress bar
│                                    │
│  [ Retake ]            [ Use ]     │ ← Actions
└────────────────────────────────────┘

Interactions:
- [<] Back: Return to camera (discard capture)
- [✓] Use: Accept and upload
- [Retake]: Return to camera, discard current
- Pinch/zoom: Inspect image quality
- Drag: Pan zoomed image

Processing states:
1. "Processing..." (0-30%): Enhancing image
2. "Uploading..." (30-70%): Sending to server
3. "Classifying..." (70-100%): AI analysis

Auto-use (optional, user preference):
- If confidence detection is good (AI says "yes")
- Skip preview, go straight to classification
- Saves 2-3 seconds per capture
```

### Flash Control
```
States: Auto, On, Off (cycles through)
Icon:
- Auto: ⚡ with "A"
- On: ⚡ solid
- Off: ⚡ with slash

Behavior:
- Tap: Cycle to next state
- Feedback: Icon changes, toast shows state
- Toast: "Flash Auto", "Flash On", "Flash Off"
- Duration: 1 second, fades out

Default: Auto (detects low light conditions)
```

### Multi-Capture Mode
```
Trigger: Long press capture button
Behavior: Captures multiple in sequence
Use case: Batch receipt scanning

Visual:
- Capture counter: "1/10" (top center)
- Thumbnail strip: Bottom of screen
- Each capture: Small thumbnail added to strip
- Tap thumbnail: Review/delete specific image

Exit: Tap done button or [X] close
Upload: All images upload in batch
```

---

## 5. Offline Interactions

### Offline Indicator
```
Visual: Banner at top of screen
Background: #F4F4F4 (light gray)
Text: "📴 You're offline. Changes will sync when connected."
Dismissible: Yes ([X] button right side)
Persistent: Returns if navigating between screens

State:
- Online → Offline: Banner slides down (300ms)
- Offline → Online: Banner slides up, "Syncing..." appears briefly
- After sync: "All changes synced ✓" toast (2s duration)
```

### Offline-Available Actions
```
Allowed:
✓ View all cached data (documents, tasks, expenses)
✓ Create new tasks (saved locally, queued for sync)
✓ Mark tasks complete (optimistic update)
✓ Add expenses (manual entry, queued)
✓ Capture photos (stored locally)
✓ Edit document categories (queued)

Not allowed:
✗ AI classification (requires network)
✗ Real-time sync with family members
✗ Download documents (if not cached)
✗ Search (requires server)

User feedback:
- Grayed out buttons for unavailable actions
- Tooltip: "Available when online"
- Tap: Toast explains why unavailable
```

### Sync Queue Indicator
```
Location: Settings screen or profile menu
Visual:
┌────────────────────────────────────┐
│  ↻ Sync Queue                      │
│                                    │
│  2 documents waiting to upload     │
│  1 task waiting to sync            │
│  1 expense waiting to sync         │
│                                    │
│  [ Sync Now ]                      │
└────────────────────────────────────┘

Badge: Number indicator on More/Profile tab

Behavior:
- "Sync Now": Attempts sync immediately
- Auto-sync: When connection restored
- Conflicts: User notified, chooses version
```

### Conflict Resolution
```
Scenario: User edits task offline, someone else edits online

Dialog:
┌────────────────────────────────────┐
│  Sync Conflict                     │
│                                    │
│  "Clean Kitchen" was changed by    │
│  both you and Maria.               │
│                                    │
│  Your version:                     │
│  Due: Tomorrow 3:00 PM             │
│                                    │
│  Maria's version:                  │
│  Due: Today 5:00 PM                │
│                                    │
│  [ Keep Mine ] [ Use Maria's ]     │
│  [ View Details ]                  │
└────────────────────────────────────┘

Default: Last write wins (timestamp)
User override: Can choose specific version
Notification: Shows on sync completion
```

---

## 6. Haptic Feedback

### iOS Implementation (UIImpactFeedbackGenerator)
```
Light Impact:
- Triggers: Tap button, checkbox toggle, select item
- Weight: Light
- Use: Common, frequent interactions

Medium Impact:
- Triggers: Long press menu, context menu open, significant action
- Weight: Medium
- Use: Important but not critical actions

Heavy Impact:
- Triggers: Destructive actions (delete), major errors
- Weight: Heavy
- Use: Rare, needs user attention

Success Pattern:
- Triggers: Task completed, expense saved, document uploaded
- Pattern: Light → Light with 50ms delay
- Use: Positive confirmation

Error Pattern:
- Triggers: Failed action, validation error
- Pattern: Heavy → Heavy → Heavy (200ms intervals)
- Use: Alert user to problem

Selection Changed:
- Triggers: Tab switch, picker scroll
- Pattern: Light, repetitive
- Use: Continuous feedback during interaction
```

### Android Implementation (Vibrator)
```
Light Vibrate:
- Duration: 10ms
- Use: Same as iOS Light Impact

Medium Vibrate:
- Duration: 20ms
- Use: Same as iOS Medium Impact

Heavy Vibrate:
- Duration: 50ms
- Use: Same as iOS Heavy Impact

Pattern Vibrate:
- Success: [0, 10, 50, 10] (off, on, off, on in ms)
- Error: [0, 50, 100, 50, 100, 50] (three pulses)
- Use: Patterns for feedback
```

### User Preferences
```
Setting: Haptic Feedback toggle (on/off)
Location: Settings > Preferences
Default: On
Respect: System-wide haptic settings (iOS, Android)

If disabled:
- No haptic feedback anywhere
- Visual feedback still works
- Audio feedback still works (if enabled)
```

---

## 7. Pull-to-Refresh

### Implementation
```
Trigger: Pull down from top of scrollable list
Threshold: 80px pull distance
Visual: Spinner appears, rotates as you pull
Behavior: Refreshes content (fetches latest from server)

States:
1. Idle: List at top, no indicator
2. Pulling: User drags down, spinner appears
3. Ready: Passed threshold (80px), "Release to refresh"
4. Refreshing: Spinner animates, fetching data
5. Complete: Data loaded, spinner fades, list updates

Animation:
- Pull: Spinner scales with pull distance (0 → 1)
- Release: Spring animation (elastic)
- Refresh: Spinner rotates (360deg, 1s, infinite)
- Complete: Spinner fades out (200ms)

Haptic:
- Ready state (80px): Light impact
- Complete: Success pattern

Timeout: 10 seconds max, then shows error
```

### Pull Distance Calculation
```
Visual scaling:
- 0-40px: opacity 0 → 0.5, scale 0 → 0.5
- 40-80px: opacity 0.5 → 1, scale 0.5 → 1
- 80px+: Ready state, scale stays at 1

Resistance:
- 0-80px: Follows finger directly
- 80px+: Moves slower (50% velocity)
- Max pull: 120px (can't pull further)
```

### Content Updates
```
After refresh completes:
1. New items: Fade in at top (300ms)
2. Updated items: Flash briefly (yellow highlight, 500ms)
3. Removed items: Fade out (300ms)
4. Scroll position: Maintains if user scrolled during refresh

Announcement (screen reader):
"Refreshed. 3 new items added."
```

---

## 8. Swipe Gestures

### Swipe on Task Card (Left = Delete)
```
Threshold: 50% of card width (167px on 335px card)
Velocity threshold: 0.3px/ms

Behavior:
- Start: User drags card left
- Follow: Card translates left with finger
- Reveal: Red delete button appears behind card (fixed position)
- Threshold: When card passes 50%, deletion commits on release
- Spring back: If released before threshold, card springs back
- Commit: If released after threshold, card continues sliding off screen

Visual:
- Delete button: 80px wide, full card height
- Background: #D94A3D (red)
- Text: "Delete" white, centered
- Icon: Trash can icon above text

Animation:
- Spring back: 300ms, cubic-bezier(0.68, -0.55, 0.265, 1.55)
- Commit: 200ms, ease-out, then remove from DOM
- Haptic: Light impact at 50% threshold, heavy impact on commit
```

### Swipe on Task Card (Right = Complete)
```
Threshold: 50% of card width
Behavior: Same as delete, but completes task

Visual:
- Complete button: 80px wide
- Background: #8BA888 (green)
- Text: "Complete" white
- Icon: Checkmark

Animation:
- Same as delete swipe
- Additional: Task completion animation plays after commit
- Haptic: Success pattern on commit
```

### Swipe Resistance
```
Applies when swiping beyond reveal area (>80px):
- Formula: position = threshold + (distance - threshold) * 0.3
- Effect: Harder to swipe further, prevents overswipe
- Max: 100px total (80px reveal + 20px resistance zone)
```

### Cancel Swipe
```
Methods:
1. Release before threshold: Springs back automatically
2. Swipe back: Drag finger back to center
3. Lift and tap elsewhere: Dismisses swipe state

Animation:
- Spring back: 300ms elastic ease
- Haptic: None (no commitment)
```

### Accessibility Alternative
```
For users who can't perform swipe gestures:
- Long press opens context menu
- Menu shows same actions: Complete, Delete
- Tap action to execute
- Same confirmation flows
```

---

## 9. Long Press Actions

### Task Card Long Press
```
Duration: 500ms hold
Feedback at 500ms:
- Haptic: Medium impact
- Visual: Card scales up slightly (1.02)
- Visual: Context menu appears (bottom sheet)

Context Menu (Bottom Sheet):
┌────────────────────────────────────┐
│  ──                                │ ← Drag handle
│                                    │
│  [ ✓ ] Mark Complete               │
│  [ ✎ ] Edit Task                   │
│  [ 📋 ] Duplicate                  │
│  [ 🔗 ] Share                      │
│  [ 🗑️ ] Delete                     │
│                                    │
│  [ Cancel ]                        │
└────────────────────────────────────┘

Behavior:
- Each item: Full width, 56px height
- Icons: 24×24px, left-aligned
- Text: Inter 16px Regular
- Destructive: Red text for delete
- Tap item: Execute action, close sheet
- Tap backdrop: Dismiss sheet
- Swipe down: Dismiss sheet

Animation:
- Sheet slides up: 300ms ease-out
- Items fade in sequentially: 50ms stagger
- Backdrop fades in: 200ms
```

### Document Card Long Press
```
Same pattern as task card

Context Menu:
- View Details
- Edit Category
- Rename
- Download
- Link to Expense
- Delete
```

### Cancel Long Press
```
Methods:
1. Move finger >20px before 500ms: Cancels
2. Lift finger before 500ms: No menu, tap action executes
3. Swipe away: If menu already open, dismisses

Visual:
- Card scales back to 1.0
- No menu appears
```

---

## 10. Loading & Progress Indicators

### Inline Spinner (Small)
```
Size: 20×20px
Use: Inline with text, button loading
Color: Terracotta (#E07856)
Animation: Rotate 360deg, 1s, infinite, linear

Examples:
- Button: "Saving..." [spinner]
- Text: "Loading tasks..." [spinner]
```

### Large Spinner
```
Size: 40×40px
Use: Full screen loading, modal loading
Color: Terracotta (#E07856)
Animation: Same as small
Position: Centered vertically and horizontally
Backdrop: Optional (white 80% opacity)
```

### Progress Bar (Determinate)
```
Height: 4px
Border-radius: 2px
Background: #D9DDE0 (track)
Fill: #E07856 (progress)
Width: 100% of container

Animation:
- Fill width: Animates from 0% to progress%
- Duration: Matches actual progress (smooth)
- Easing: Linear

Use cases:
- Document upload: Shows percentage
- Multi-step form: Shows step progress
- Budget: Shows spending vs. limit

With percentage text:
┌────────────────────────────────────┐
│  Uploading... 65%                  │
│  ━━━━━━━━━━━━━━━━░░░░░░░░░░        │
└────────────────────────────────────┘
```

### Skeleton Screens
```
Use: Initial page load, content loading
Replaces: Actual content, maintains layout

Skeleton elements:
- Text: Gray bars (different lengths)
- Images: Gray rectangles
- Cards: Outlined shapes with bars inside

Animation:
- Shimmer: Gradient moves left to right
- Gradient: #F0F0F0 → #FFFFFF → #F0F0F0
- Duration: 1.5s per cycle
- Timing: ease-in-out
- Infinite: Until content loads

Example (Task List Skeleton):
┌────────────────────────────────────┐
│ ○ [▮▮▮▮▮▮▮▮▮▮▮▮▮▮▮]              │
│   [▮▮▮▮▮▮]  [▮▮▮]                 │
└────────────────────────────────────┘
┌────────────────────────────────────┐
│ ○ [▮▮▮▮▮▮▮▮▮▮▮▮▮]                 │
│   [▮▮▮▮▮▮]  [▮▮▮]                 │
└────────────────────────────────────┘
```

### Toast Notifications
```
Use: Brief feedback, non-blocking
Position: Bottom of screen, above tab bar
Duration: 2-3 seconds, auto-dismiss
Dismissible: Yes (swipe down or tap X)

Visual:
┌────────────────────────────────────┐
│  ✓ Task completed                  │ ← Success (green)
└────────────────────────────────────┘

┌────────────────────────────────────┐
│  ⚠️ Changes saved offline           │ ← Warning (yellow)
└────────────────────────────────────┘

┌────────────────────────────────────┐
│  ❌ Failed to save. Retry?  [Yes]  │ ← Error (red)
└────────────────────────────────────┘

Specs:
- Width: 343px (mobile), max 400px (desktop)
- Padding: 16px
- Border-radius: 12px
- Shadow: 0px 4px 16px rgba(0,0,0,0.15)
- Font: Inter 14px Medium

Colors:
- Success: Background #E8F5E9, Text #2E7D32, Icon green
- Warning: Background #FFF9E6, Text #F57C00, Icon yellow
- Error: Background #FFEBEE, Text #C62828, Icon red
- Info: Background #E3F2FD, Text #1565C0, Icon blue

Animation:
- Enter: Slide up + fade in (300ms)
- Exit: Fade out (200ms)
- If multiple: Stack vertically, newest on top
```

### Empty States
```
Use: No data available, first-time use
Position: Centered in content area
Dismissible: No (permanent until data added)

Visual:
┌────────────────────────────────────┐
│                                    │
│        [Illustration: 120px]       │
│                                    │
│    No tasks for today              │
│    Enjoy your free time!           │
│                                    │
│    [ + Add Your First Task ]       │
│                                    │
└────────────────────────────────────┘

Components:
- Illustration: 120×120px, single-color line art
- Heading: 18px Archivo Semibold, #2C3539
- Description: 14px Inter Regular, #6B7680
- CTA Button: Primary style
- Spacing: 16px between elements
```

---

## Summary: Key Principles

1. **Touch Targets:** Minimum 48×48px for all interactive elements
2. **Feedback:** Always provide visual, haptic, or audio confirmation
3. **Cancellation:** Users can always cancel gestures before commitment
4. **Consistency:** Same gesture = same action across app
5. **Progressive Disclosure:** Show advanced options via long press
6. **Offline-First:** Core actions work offline, sync when online
7. **Accessibility:** Keyboard navigation and screen reader support
8. **Performance:** Smooth 60fps animations, responsive interactions
9. **Forgiving:** Undo available for destructive actions (3s window)
10. **Delightful:** Micro-animations and haptics create satisfying experience

---

**Document Status:** ✅ Complete
**Last Updated:** 2025-11-08
**Next Steps:** Implement interaction handlers, test with real users
