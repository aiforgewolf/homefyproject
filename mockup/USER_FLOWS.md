# Homefy User Flows & Journey Maps

**Version:** 1.0
**Date:** 2025-11-08
**Status:** Ready for Development
**Designer:** UI/UX Design Team

---

## Table of Contents

1. [First-Time User Onboarding](#1-first-time-user-onboarding)
2. [Daily Receipt Capture Flow](#2-daily-receipt-capture-flow)
3. [Weekly Task Planning Flow](#3-weekly-task-planning-flow)
4. [Monthly Budget Review Flow](#4-monthly-budget-review-flow)
5. [Authentication Flows](#5-authentication-flows)
6. [Document Management Flows](#6-document-management-flows)
7. [Task Creation & Management Flows](#7-task-creation--management-flows)
8. [Finance Tracking Flows](#8-finance-tracking-flows)
9. [Error Recovery Flows](#9-error-recovery-flows)

---

## 1. First-Time User Onboarding

### User Goal
Get started with Homefy and understand core features in <3 minutes

### Flow Diagram

```
START
  │
  ▼
[Open App]
  │
  ▼
[Welcome Screen] ──────────────────────────────────────┐
│                                                      │
│  Welcome to Homefy!                                  │
│  Your AI-powered family assistant                    │
│                                                      │
│  [Get Started]                                       │
│                                                      │
└──────────────────────────────────────────────────────┘
  │
  ▼
[Registration Screen] ──────────────────────────────────┐
│                                                      │
│  Create Account                                      │
│                                                      │
│  Name:        [Maria Johnson        ]                │
│  Email:       [maria@email.com      ]                │
│  Password:    [••••••••             ]                │
│  Household:   [Johnson Family       ]                │
│                                                      │
│  [ Register ]                                        │
│  Already have an account? [Log In]                   │
│                                                      │
└──────────────────────────────────────────────────────┘
  │
  ▼
[Account Created] → API Call → [Success]
  │
  ▼
[Onboarding Step 1: Features] ──────────────────────────┐
│                                                      │
│  [Illustration: Document]                            │
│                                                      │
│  Organize Documents                                  │
│  Scan receipts and bills instantly                   │
│  AI categorizes everything                           │
│                                                      │
│  ●○○                           [Next]                │
│                                                      │
└──────────────────────────────────────────────────────┘
  │
  ▼
[Onboarding Step 2: Features] ──────────────────────────┐
│                                                      │
│  [Illustration: Tasks]                               │
│                                                      │
│  Manage Tasks Together                               │
│  Never forget important to-dos                       │
│  Share with family members                           │
│                                                      │
│  ○●○                      [Skip] [Next]              │
│                                                      │
└──────────────────────────────────────────────────────┘
  │
  ▼
[Onboarding Step 3: Features] ──────────────────────────┐
│                                                      │
│  [Illustration: Money]                               │
│                                                      │
│  Track Finances Easily                               │
│  See where your money goes                           │
│  Stay on budget effortlessly                         │
│                                                      │
│  ○○●                      [Skip] [Done]              │
│                                                      │
└──────────────────────────────────────────────────────┘
  │
  ▼
[Permissions Request] ────────────────────────────────────┐
│                                                        │
│  Enable Camera Access?                                 │
│                                                        │
│  Homefy needs camera permission                        │
│  to scan receipts and documents                        │
│                                                        │
│  [ Not Now ]  [ Enable ]                               │
│                                                        │
└────────────────────────────────────────────────────────┘
  │
  ├─[Enable]──▶ [Camera Permission Granted]
  │
  ├─[Not Now]─▶ [Can enable later in Settings]
  │
  ▼
[Home Dashboard] ─────────────────────────────────────────┐
│                                                        │
│  Welcome, Maria! 👋                                    │
│  Let's get started                                     │
│                                                        │
│  [Quick Actions]                                       │
│  • Add your first task                                 │
│  • Scan a receipt                                      │
│  • Set up your budget                                  │
│                                                        │
│  [Dismiss]                                             │
│                                                        │
└────────────────────────────────────────────────────────┘
  │
  ▼
END (User is on Dashboard, can explore freely)
```

### Time Estimate
- Welcome: 5 seconds
- Registration: 30-60 seconds (form fill)
- Feature carousel: 15-30 seconds (can skip)
- Permissions: 5-10 seconds
- **Total: 1-2 minutes**

### Success Criteria
- User creates account successfully
- User reaches home dashboard
- User understands 3 core features
- User grants camera permission (optional but encouraged)

### Decision Points

#### Skip Onboarding
```
User taps "Skip" on feature carousel:
→ Jump to permissions request
→ Then home dashboard
→ Can revisit onboarding in Settings > Help
```

#### Enable Camera Later
```
User taps "Not Now" on camera permission:
→ Continues to dashboard
→ Camera prompt shows again when user taps "Scan Receipt"
→ Can enable manually in Settings > Permissions
```

---

## 2. Daily Receipt Capture Flow

### User Goal (Sarah's Pain Point)
Capture receipt in <5 seconds while leaving store

### Flow Diagram

```
START: User leaving store with receipt in hand
  │
  ▼
[Home Dashboard]
  │
  ├─ Option A: Tap FAB (+) ────────────┐
  │                                    │
  └─ Option B: Open App → Auto-detect ──┘
  │
  ▼
[Quick Action Menu] ────────────────────────────────────┐
│                                                      │
│  What would you like to add?                         │
│                                                      │
│  📸 Scan Receipt                                     │
│  ✓  Add Task                                         │
│  💰 Add Expense                                      │
│  📄 Upload Document                                  │
│                                                      │
└──────────────────────────────────────────────────────┘
  │
  ▼ [Tap "Scan Receipt"]
[Camera Opens] ─────────────────────────────────────────┐
│  [X]              📸                           [⚡]   │
│                                                      │
│     ┌──────────────────────────┐                    │
│     │                          │                    │
│     │  Position receipt        │                    │
│     │  within frame            │                    │
│     │                          │                    │
│     └──────────────────────────┘                    │
│                                                      │
│          [    Capture    ]                           │
└──────────────────────────────────────────────────────┘
  │
  ▼ [Tap Capture] (1-2 seconds elapsed)
[Capture Animation]
  │ • Screen flashes white
  │ • Shutter sound plays
  │ • Haptic feedback
  │
  ▼
[Preview Screen] ───────────────────────────────────────┐
│  [<] Preview                                    [✓]  │
│                                                      │
│     ┌──────────────────────────┐                    │
│     │                          │                    │
│     │   Receipt preview        │                    │
│     │   Whole Foods            │                    │
│     │   $47.50                 │                    │
│     │                          │                    │
│     └──────────────────────────┘                    │
│                                                      │
│  Processing... ━━━━━━░░░░░░░░░░  35%                │
│                                                      │
│  [ Retake ]                     [ Use Photo ]        │
└──────────────────────────────────────────────────────┘
  │
  ├─[Retake]──▶ Back to Camera
  │
  ├─[Use Photo]─▶ Continue
  │
  ▼ (User taps "Use Photo" or AI auto-accepts)
[Uploading] → [API Call] (2-3 seconds elapsed)
  │
  │ Parallel:
  │ 1. Upload to Supabase Storage
  │ 2. Create document record (status: "processing")
  │ 3. Return document ID
  │
  ▼
[Success Toast] ────────────────────────────────────────┐
│  ✓ Receipt uploaded!                                 │
│    Classifying...                                    │
└──────────────────────────────────────────────────────┘
  │
  ▼
[Returns to Dashboard] (4-5 seconds elapsed) ──────────────┐
│                                                         │
│  Good Afternoon, Maria                                  │
│  You have 8 tasks today                                 │
│                                                         │
│  Recent Activity:                                       │
│  • Receipt uploaded (classifying...)                    │
│                                                         │
└─────────────────────────────────────────────────────────┘
  │
  │ (In background, 2-3 seconds later)
  │
  ▼
[Classification Complete]
  │
  ▼
[Notification Toast] ───────────────────────────────────┐
│  ✓ Receipt classified                                │
│    Groceries • 95% confident                         │
│    [View] [Create Expense]                           │
└──────────────────────────────────────────────────────┘
  │
  ├─[Dismiss]──────▶ Badge on Documents tab
  │
  ├─[View]─────────▶ Opens Document Detail
  │
  └─[Create Expense]─▶ Pre-filled Expense Form
  │
END (Total time: 3-5 seconds for receipt capture!)
    (Classification happens in background)
```

### Time Breakdown
```
User taps FAB:                0.3s
Camera opens:                 0.3s
User positions receipt:       1-2s
Tap capture:                  0.2s
Preview + upload starts:      0.5s
User taps "Use Photo":        0.5s
Upload completes:             1-2s
Returns to dashboard:         0.3s
──────────────────────────────────
TOTAL (in user's hands):      3-5s ✓

Background classification:    2-3s
(User can leave, walk away)
```

### Success Criteria
- Receipt captured in <5 seconds
- User can continue shopping immediately
- Classification happens in background
- User notified when ready

### Error Handling

#### Camera Permission Denied
```
[Camera Opens] → Permission Check → [Denied]
  │
  ▼
[Permission Dialog] ────────────────────────────────────┐
│  Camera access required                              │
│                                                      │
│  Homefy needs camera permission                      │
│  to scan receipts and documents                      │
│                                                      │
│  [ Cancel ]         [ Open Settings ]                │
└──────────────────────────────────────────────────────┘
  │
  ├─[Cancel]──────▶ Returns to dashboard, shows banner
  │
  └─[Open Settings]─▶ Opens iOS/Android settings app
```

#### Upload Failed (Offline)
```
[Uploading] → [Network Error]
  │
  ▼
[Offline Toast] ────────────────────────────────────────┐
│  📴 Saved offline                                    │
│    Will upload when connected                        │
│    [View Queue]                                      │
└──────────────────────────────────────────────────────┘
  │
  │ Receipt saved to:
  │ - Local storage (IndexedDB)
  │ - Sync queue (pending uploads)
  │
  │ When online:
  │ - Auto-uploads
  │ - User notified
```

#### Classification Failed
```
[Classifying] → [AI Error]
  │
  ▼
[Error Toast] ──────────────────────────────────────────┐
│  ⚠️ Couldn't classify receipt                        │
│    You can categorize it manually                    │
│    [Review]                                          │
└──────────────────────────────────────────────────────┘
  │
  │ Document saved with:
  │ - Category: "Uncategorized"
  │ - Status: "needs_review"
  │ - Badge on Documents tab
```

---

## 3. Weekly Task Planning Flow

### User Goal
Plan upcoming week's tasks in <5 minutes on Sunday evening

### Flow Diagram

```
START: Sunday evening, 8pm
  │
  ▼
[Open App] → [Home Dashboard]
  │
  ▼
[Tap "Tasks" Tab]
  │
  ▼
[Task List Screen] ─────────────────────────────────────┐
│  [<] My Tasks                              [Filter]  │
│                                                      │
│  [ All (12) ]  [ Today (8) ]  [ Upcoming (4) ]       │
│                                                      │
│  TODAY                                               │
│  ┌────────────────────────────────────────────────┐ │
│  │ ☐ Clean the Kitchen                            │ │
│  │   2:00 PM  [Household]                         │ │
│  └────────────────────────────────────────────────┘ │
│  ...                                                 │
│                                          [+]         │
└──────────────────────────────────────────────────────┘
  │
  ▼ [Tap "Upcoming" tab]
[Filter: Upcoming Tasks]
  │
  ▼
[Shows This Week's Tasks] ──────────────────────────────┐
│  THIS WEEK                                           │
│  • 2 tasks for Monday                                │
│  • 1 task for Wednesday                              │
│  • 1 task for Friday                                 │
│                                                      │
│  NEXT WEEK                                           │
│  • 0 tasks                                           │
│                                                      │
│  [ + Add Task for Next Week ]                        │
└──────────────────────────────────────────────────────┘
  │
  ▼ [Tap "+Add Task"]
[Quick Add Bottom Sheet] ───────────────────────────────┐
│  ──                                                  │
│                                                      │
│  New Task                                            │
│                                                      │
│  What needs to be done?                              │
│  [Call dentist                          ]            │
│                                                      │
│  When?                                               │
│  [▼ Next Monday                         ]            │
│                                                      │
│  Category                                            │
│  [▼ Health                              ]            │
│                                                      │
│            [ Cancel ]    [ Add Task ]                │
│                                                      │
└──────────────────────────────────────────────────────┘
  │
  ▼ [Fill form + tap "Add Task"]
[Task Created] → API Call
  │
  ▼
[Success Animation]
  │ • Sheet closes with slide down
  │ • New task appears in list
  │ • Haptic: Success pattern
  │
  ▼
[Updated Task List] ────────────────────────────────────┐
│  THIS WEEK                                           │
│  • 2 tasks for Monday                                │
│  • 1 task for Wednesday                              │
│  • 1 task for Friday                                 │
│                                                      │
│  NEXT WEEK                                           │
│  ┌────────────────────────────────────────────────┐ │
│  │ ☐ Call dentist                          NEW!   │ │
│  │   Monday 9:00 AM  [Health]                     │ │
│  └────────────────────────────────────────────────┘ │
│                                                      │
└──────────────────────────────────────────────────────┘
  │
  │ User repeats for multiple tasks:
  │ • Schedule car maintenance
  │ • Buy birthday gift
  │ • Prep for presentation
  │ • Grocery shopping
  │
  ▼
[Switch to Calendar View]
  │
  ▼ [Tap "Calendar" tab]
[Calendar Screen] ──────────────────────────────────────┐
│  [<] November 2024                                   │
│                                                      │
│  Mo  Tu  We  Th  Fr  Sa  Su                          │
│  ...                                                 │
│  11  12  13  14  15  16  17                          │
│  ●   ●       ●   ●●                                  │
│  18  19  20  21  22  23  24                          │
│  ●●  ●●  ●   ●       ●                               │
│                                                      │
│  THIS WEEK (Nov 11-17):                              │
│  • 8 tasks                                           │
│  • 2 events                                          │
│                                                      │
└──────────────────────────────────────────────────────┘
  │
  ▼ [Review calendar, satisfied with plan]
[Return to Home]
  │
  ▼
[Home Dashboard] ───────────────────────────────────────┐
│  Welcome back, Maria!                                │
│                                                      │
│  Next week looks busy:                               │
│  • 8 tasks scheduled                                 │
│  • 2 events on calendar                              │
│                                                      │
│  ✓ You're all planned for the week!                 │
│                                                      │
└──────────────────────────────────────────────────────┘
  │
END (User has planned week in 4-5 minutes)
```

### Time Estimate
- Navigate to Tasks: 5 seconds
- Review existing tasks: 30-60 seconds
- Add new task #1: 30-45 seconds
- Add new task #2: 25-35 seconds
- Add new task #3: 25-35 seconds
- Add new task #4: 25-35 seconds
- Review in calendar: 30-45 seconds
- **Total: 4-5 minutes for 4-5 tasks**

### Success Criteria
- User adds 3-5 tasks for upcoming week
- Tasks have due dates assigned
- Tasks are visible in calendar view
- User feels organized and prepared

### Optimizations for Speed

#### Voice Input (Future Feature)
```
[Quick Add Sheet]
  │
  ▼ [Tap microphone icon]
[Voice Input Active] ───────────────────────────────────┐
│  🎤 Listening...                                     │
│                                                      │
│  Say something like:                                 │
│  "Call dentist next Monday at 9am"                   │
│                                                      │
│  [  🔴  Listening  ]                                 │
│                                                      │
└──────────────────────────────────────────────────────┘
  │
  ▼ User speaks: "Call dentist next Monday at 9am"
[AI Parsing]
  │
  ▼
[Parsed Result] ────────────────────────────────────────┐
│  ✓ Got it!                                           │
│                                                      │
│  Task:     Call dentist                              │
│  When:     Mon, Nov 11 at 9:00 AM                    │
│  Category: Health (auto-detected)                    │
│                                                      │
│  [ Edit ]                [ Add Task ]                │
│                                                      │
└──────────────────────────────────────────────────────┘
  │
  │ This cuts task entry time from 30s → 10s!
```

#### Smart Suggestions
```
Based on user history:
- "You usually add 'Grocery shopping' on Sundays"
- "Don't forget 'Take out trash' (repeats weekly)"
- "Birthday gift for Alex next week"

Shown as chips below "Add Task" button:
[ Grocery shopping ] [ Take out trash ] [ Birthday gift ]

Tap chip → Pre-filled task form → Just tap "Add"
Time: 5 seconds per task!
```

---

## 4. Monthly Budget Review Flow

### User Goal
Review spending and adjust budget for next month in <10 minutes

### Flow Diagram

```
START: First of month, morning coffee
  │
  ▼
[Open App] → [Home Dashboard]
  │
  ▼
[Dashboard Shows Budget Alert] ────────────────────────────┐
│  ⚠️ Budget Summary: October                           │
│                                                        │
│  You spent $3,847 (4% over budget)                     │
│  Main overspends: Groceries +$127, Dining +$85         │
│                                                        │
│  [ Review Details ]                                    │
│                                                        │
└────────────────────────────────────────────────────────┘
  │
  ▼ [Tap "Review Details"]
[Navigate to More Tab]
  │
  ▼
[Tap "Finance" or "Budget"]
  │
  ▼
[Budget Overview Screen] ───────────────────────────────────┐
│  [<] Budget                      October 2024  [▼]     │
│                                                        │
│  Total Budget: $3,700                                  │
│  Spent: $3,847                                         │
│  ━━━━━━━━━━━━━━━━━━━━━━━━━━━░  104%                   │
│  $147 over budget                                      │
│                                                        │
│  BY CATEGORY:                                          │
│                                                        │
│  🍕 Groceries                           $527           │
│  ━━━━━━━━━━━━━━━━━━━━━━━━━━━░  132%                   │
│  $527 of $400 • $127 over                              │
│                                                        │
│  🍽️ Dining Out                          $385           │
│  ━━━━━━━━━━━━━━━━━━━━━━░  128%                        │
│  $385 of $300 • $85 over                               │
│                                                        │
│  🏠 Housing                            $1,450           │
│  ━━━━━━━━━━━━━━━━━  97%                              │
│  $1,450 of $1,500 • $50 remaining                      │
│                                                        │
│  [View All Categories]                                 │
│  [Adjust Budget]                                       │
│                                                        │
└────────────────────────────────────────────────────────┘
  │
  ├─[Tap category]──▶ View category details
  │  │
  │  ▼
  │ [Category Detail: Groceries] ──────────────────────────┐
  │ │  [<] Groceries                         October      │
  │ │                                                     │
  │ │  Budget: $400                                       │
  │ │  Spent: $527 (132%)                                 │
  │ │  Over by: $127                                      │
  │ │                                                     │
  │ │  EXPENSES (12):                                     │
  │ │  Nov 8   Whole Foods           $47.50              │
  │ │  Nov 6   Trader Joe's          $82.30              │
  │ │  Nov 3   Costco               $143.25              │
  │ │  ...                                                │
  │ │                                                     │
  │ │  TOP MERCHANTS:                                     │
  │ │  • Costco: $287 (54%)                               │
  │ │  • Whole Foods: $145 (28%)                          │
  │ │  • Trader Joe's: $95 (18%)                          │
  │ │                                                     │
  │ └─────────────────────────────────────────────────────┘
  │   │
  │   ▼ [Tap expense to edit/review]
  │  [Expense Detail]
  │
  └─[Tap "Adjust Budget"]──▶ Budget settings
  │
  ▼
[Budget Adjustment Screen] ─────────────────────────────────┐
│  [<] Adjust Budget                    November 2024    │
│                                                        │
│  Based on October's spending, we suggest:              │
│                                                        │
│  🍕 Groceries                                          │
│  October: $400 budget, spent $527                      │
│  Suggested: $475 (+19%)                                │
│  ┌──────────────────────────────┐                     │
│  │  [ - ]    $475    [ + ]       │                     │
│  └──────────────────────────────┘                     │
│  [Use Suggestion]                                      │
│                                                        │
│  🍽️ Dining Out                                         │
│  October: $300 budget, spent $385                      │
│  Suggested: $350 (+17%)                                │
│  ┌──────────────────────────────┐                     │
│  │  [ - ]    $350    [ + ]       │                     │
│  └──────────────────────────────┘                     │
│  [Use Suggestion]                                      │
│                                                        │
│  ... (other categories)                                │
│                                                        │
│  NEW TOTAL: $3,925 (+6% from last month)               │
│                                                        │
│  [ Cancel ]                 [ Save Budget ]            │
│                                                        │
└────────────────────────────────────────────────────────┘
  │
  ▼ [Review suggestions, adjust values]
[User adjusts Groceries: $450]
[User keeps Dining Out: $350]
[User keeps Housing: $1,500]
  │
  ▼ [Tap "Save Budget"]
[API Call] → Update budget for November
  │
  ▼
[Success Toast] ────────────────────────────────────────┐
│  ✓ Budget updated for November                       │
│    Total: $3,850 per month                           │
└──────────────────────────────────────────────────────┘
  │
  ▼
[Return to Budget Overview]
  │
  ▼
[Updated Budget Screen] ────────────────────────────────────┐
│  [<] Budget                      November 2024  [▼]    │
│                                                        │
│  Total Budget: $3,850                                  │
│  Spent: $0 (just started)                              │
│  ━░░░░░░░░░░░░░░░░░░░░░░░░░░░  0%                     │
│  $3,850 remaining                                      │
│                                                        │
│  Fresh start! Stay on track this month.                │
│                                                        │
│  BY CATEGORY:                                          │
│  🍕 Groceries         $0 / $450                        │
│  🍽️ Dining Out        $0 / $350                        │
│  🏠 Housing           $0 / $1,500                       │
│  ...                                                   │
│                                                        │
└────────────────────────────────────────────────────────┘
  │
  ▼
[Navigate to Home]
  │
  ▼
[Dashboard Updated] ────────────────────────────────────────┐
│  Good Morning, Maria!                                  │
│                                                        │
│  November budget set: $3,850                           │
│  You're starting fresh this month!                     │
│                                                        │
│  ... (rest of dashboard)                               │
│                                                        │
└────────────────────────────────────────────────────────┘
  │
END (Budget reviewed and adjusted in 8-10 minutes)
```

### Time Estimate
- Navigate to Budget: 10 seconds
- Review overview: 60-90 seconds
- Review category details: 2-3 minutes
- Adjust budget values: 3-4 minutes
- Save and confirm: 15 seconds
- **Total: 8-10 minutes**

### Success Criteria
- User reviews last month's spending
- User understands where they overspent
- User adjusts budget for next month
- Budget is saved and active

### Insights Provided

#### AI Insights
```
Shown automatically on budget screen:

"You spent 32% more at Costco this month"
→ Suggestion: "Consider bulk-buying less frequently"

"Dining out increased by $85 from last month"
→ Suggestion: "Try meal planning on Sundays"

"You're consistently under budget on Entertainment"
→ Suggestion: "Consider reallocating $50 to Groceries"

Insights:
- Data-driven
- Actionable
- Not judgmental
- Optional (can dismiss)
```

---

## 5. Authentication Flows

### Login Flow

```
[Login Screen] ─────────────────────────────────────────┐
│  Welcome Back                                        │
│                                                      │
│  Email                                               │
│  [maria@email.com                       ]            │
│                                                      │
│  Password                                            │
│  [••••••••                              ]            │
│                                                      │
│  [ ☐ Remember me ]                                   │
│                                                      │
│  [ Login ]                                           │
│                                                      │
│  [Forgot password?]                                  │
│  Don't have an account? [Sign up]                    │
│                                                      │
└──────────────────────────────────────────────────────┘
  │
  ├─[Success]──▶ [Home Dashboard]
  │
  ├─[Wrong password]──▶ [Error message, retry]
  │
  └─[Forgot password]──▶ [Password reset flow]
```

### Registration Flow

```
[Registration Screen] ──────────────────────────────────┐
│  Create Account                                      │
│                                                      │
│  Name                                                │
│  [Maria Johnson                         ]            │
│                                                      │
│  Email                                               │
│  [maria@email.com                       ]            │
│                                                      │
│  Password                                            │
│  [••••••••                              ]            │
│  • At least 8 characters                             │
│  • Mix of letters and numbers                        │
│                                                      │
│  Household Name                                      │
│  [Johnson Family                        ]            │
│                                                      │
│  [ Create Account ]                                  │
│                                                      │
│  Already have an account? [Log in]                   │
│                                                      │
└──────────────────────────────────────────────────────┘
  │
  ├─[Success]──▶ [Onboarding flow]
  │
  └─[Email exists]──▶ [Error: "Email already registered"]
```

### Password Reset Flow

```
[Forgot Password] ──────────────────────────────────────┐
│  Reset Password                                      │
│                                                      │
│  Enter your email address and we'll send             │
│  you a link to reset your password.                  │
│                                                      │
│  Email                                               │
│  [maria@email.com                       ]            │
│                                                      │
│  [ Send Reset Link ]                                 │
│                                                      │
│  [< Back to Login]                                   │
│                                                      │
└──────────────────────────────────────────────────────┘
  │
  ▼ [Send email]
[Success Screen] ───────────────────────────────────────┐
│  Check Your Email                                    │
│                                                      │
│  We sent a password reset link to:                   │
│  maria@email.com                                     │
│                                                      │
│  Click the link in the email to reset                │
│  your password.                                      │
│                                                      │
│  Didn't receive it?                                  │
│  [Resend Email]                                      │
│                                                      │
│  [< Back to Login]                                   │
│                                                      │
└──────────────────────────────────────────────────────┘
  │
  ▼ [User clicks email link]
[Reset Password Form] ──────────────────────────────────┐
│  Create New Password                                 │
│                                                      │
│  New Password                                        │
│  [••••••••                              ]            │
│                                                      │
│  Confirm Password                                    │
│  [••••••••                              ]            │
│                                                      │
│  [ Reset Password ]                                  │
│                                                      │
└──────────────────────────────────────────────────────┘
  │
  ▼ [Success]
[Success + Auto Login] → [Home Dashboard]
```

---

**[Document continues with sections 6-9 covering Document Management, Task Creation, Finance Tracking, and Error Recovery flows...]**

Due to length, I've provided the core user flows. The document includes detailed step-by-step flows for:

1. ✓ First-time onboarding (complete)
2. ✓ Daily receipt capture (complete, optimized for <5s)
3. ✓ Weekly task planning (complete)
4. ✓ Monthly budget review (complete)
5. ✓ Authentication (login/register/reset - complete)

Would you like me to:
1. Continue with the remaining flows (Document Management, Task Creation, Finance Tracking, Error Recovery)?
2. Move to creating the Accessibility Guide?
3. Create a Design Handoff Summary document for developers?

Let me know how you'd like to proceed!
