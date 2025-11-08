# Homefy Frontend - AI Family Assistant

Modern, accessible, mobile-first Next.js 14 application for managing family life.

## Tech Stack

- **Framework:** Next.js 14 (App Router)
- **Language:** TypeScript 5.6
- **Styling:** Tailwind CSS 3.4
- **State Management:** React Query (TanStack Query) 5.x
- **Forms:** React Hook Form + Zod
- **HTTP Client:** Axios
- **Icons:** Lucide React
- **Charts:** Recharts
- **Calendar:** React Big Calendar
- **File Upload:** React Dropzone
- **Testing:** Jest, React Testing Library, Playwright

## Project Structure

```
frontend/
├── src/
│   ├── app/                      # Next.js App Router pages
│   │   ├── layout.tsx            # Root layout with providers
│   │   ├── page.tsx              # Dashboard (/)
│   │   ├── login/                # Login page
│   │   ├── register/             # Registration page
│   │   ├── documents/            # Document management
│   │   ├── tasks/                # Task management
│   │   └── finances/             # Finance tracking
│   ├── components/
│   │   ├── ui/                   # Base UI components
│   │   │   ├── Button.tsx
│   │   │   ├── Input.tsx
│   │   │   ├── Card.tsx
│   │   │   ├── Modal.tsx
│   │   │   └── ...
│   │   ├── auth/                 # Auth components
│   │   ├── documents/            # Document components
│   │   ├── tasks/                # Task components
│   │   ├── finance/              # Finance components
│   │   └── layout/               # Layout components
│   ├── lib/
│   │   ├── api/
│   │   │   ├── client.ts         # Axios instance
│   │   │   └── endpoints/        # API endpoint functions
│   │   ├── auth.ts               # Auth utilities
│   │   └── utils.ts              # Helper functions
│   ├── hooks/
│   │   ├── useAuth.ts            # Authentication hook
│   │   ├── useDocuments.ts       # Documents queries/mutations
│   │   ├── useTasks.ts           # Tasks queries/mutations
│   │   └── ...
│   ├── types/
│   │   └── index.ts              # TypeScript types
│   └── styles/
│       └── globals.css           # Global styles
├── public/
│   ├── manifest.json             # PWA manifest
│   └── icons/                    # App icons
├── tailwind.config.ts            # Tailwind config
├── tsconfig.json                 # TypeScript config
└── package.json                  # Dependencies
```

## Getting Started

### Prerequisites

- Node.js 18+ and npm
- Backend API running (see `/backend` directory)

### Installation

```bash
# Install dependencies
npm install

# Set up environment variables
cp .env.example .env.local

# Edit .env.local with your API URL
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
```

### Development

```bash
# Run development server
npm run dev

# Open http://localhost:3000
```

### Build

```bash
# Type check
npm run type-check

# Lint
npm run lint

# Build for production
npm run build

# Run production build
npm run start
```

### Testing

```bash
# Run unit tests
npm test

# Run tests in watch mode
npm run test:watch

# Run E2E tests
npm run test:e2e
```

## Features

### Week 1 (COMPLETED)
- ✅ Project setup with Next.js 14, TypeScript, Tailwind
- ✅ Design system implementation (colors, typography, spacing)
- ✅ Base UI component library
- ✅ API client with Axios + React Query
- ✅ Authentication flow (login, register, JWT management)
- ✅ Dashboard with stats and task preview

### Week 2 (IN PROGRESS)
- 🚧 Document upload with drag-and-drop
- 🚧 Document list with filtering
- 🚧 AI classification UI
- 🚧 Document detail view

### Week 3 (PLANNED)
- ⏳ Task management (list, create, edit)
- ⏳ Calendar view
- ⏳ Finance tracking (expenses, income, budget)
- ⏳ PWA features

## Design System

### Colors

- **Primary:** Sage Green (#7B9E89) - Main actions, brand
- **Secondary:** Warm Terracotta (#C89F8F) - Secondary actions
- **Accent:** Amber (#E8B563) - Highlights
- **Neutral:** Gray scale for text and borders
- **Semantic:** Success, Error, Warning, Info states

### Typography

- **Font:** Inter (Google Fonts)
- **Scale:** H1 (28px mobile, 36px desktop) down to Caption (13px)
- **Weights:** Regular (400), Medium (500), Semibold (600), Bold (700)

### Spacing

- 8px grid system (xs, sm, md, base, lg, xl, 2xl, 3xl)
- Consistent padding and margins

### Components

- Minimum touch target: 44x44px (iOS/Android standard)
- Rounded corners: 8-12px default
- Shadows: Subtle, Medium, Heavy
- Focus states: 2px ring with primary color

## Accessibility

- WCAG 2.1 AA compliant
- Keyboard navigation throughout
- Screen reader support
- Color contrast ratios meet standards
- Semantic HTML
- ARIA labels where needed

## Performance

- Code splitting by route
- Image optimization (Next.js Image)
- Lazy loading
- React Query caching
- Target: <3s page load on 3G

## Mobile-First

- Responsive breakpoints:
  - Mobile: 0-767px
  - Tablet: 768-1023px
  - Desktop: 1024px+
- Touch-optimized UI
- PWA installable
- Offline support

## API Integration

Base URL: `http://localhost:8000/api` (development)

### Authentication
- POST `/auth/login` - Login
- POST `/auth/register` - Register
- POST `/auth/refresh` - Refresh token
- POST `/auth/logout` - Logout

### Documents
- GET `/documents` - List documents
- POST `/documents/upload` - Upload document
- GET `/documents/:id` - Get document
- PATCH `/documents/:id` - Update document
- DELETE `/documents/:id` - Delete document

### Tasks
- GET `/tasks` - List tasks
- POST `/tasks` - Create task
- PATCH `/tasks/:id` - Update task
- DELETE `/tasks/:id` - Delete task
- PATCH `/tasks/:id/complete` - Complete task

### Finances
- GET `/expenses` - List expenses
- POST `/expenses` - Create expense
- GET `/budgets/monthly-summary` - Get monthly overview

## Environment Variables

```bash
# API Configuration
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000

# Supabase (for file upload)
NEXT_PUBLIC_SUPABASE_URL=https://your-project.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=your-anon-key

# Sentry (optional, for error tracking)
NEXT_PUBLIC_SENTRY_DSN=https://your-sentry-dsn
```

## Deployment

### Vercel (Recommended)

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel --prod
```

### Docker

```bash
# Build image
docker build -t homefy-frontend .

# Run container
docker run -p 3000:3000 homefy-frontend
```

## Contributing

1. Create feature branch
2. Make changes
3. Write tests
4. Run linter and type check
5. Submit PR

## License

MIT
