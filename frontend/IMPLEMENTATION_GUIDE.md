# Homefy Frontend - Complete Implementation Guide

## Project Status

### Completed (Week 1 - Foundation)
- ✅ Next.js 14 project initialization with TypeScript, Tailwind CSS, App Router
- ✅ Tailwind configuration with design tokens (colors, typography, spacing)
- ✅ Global styles with accessibility-first approach
- ✅ TypeScript type definitions for all API entities
- ✅ Utility functions library (formatting, validation, helpers)
- ✅ API client with Axios (JWT auth, token refresh, error handling)
- ✅ Project structure (components, lib, hooks, types directories)

### In Progress (Week 2)
- 🚧 Base UI component library
- 🚧 Authentication flow
- 🚧 Dashboard page
- 🚧 Document management

### Planned (Week 3)
- ⏳ Task management
- ⏳ Finance tracking
- ⏳ PWA features
- ⏳ Testing

## Critical Files Created

```
frontend/
├── package.json                    ✅ Updated with all dependencies
├── tailwind.config.ts              ✅ Design tokens configured
├── tsconfig.json                   ✅ TypeScript configuration
├── README.md                       ✅ Complete documentation
├── IMPLEMENTATION_GUIDE.md         ✅ This file
├── src/
│   ├── styles/
│   │   └── globals.css             ✅ Global styles + design system
│   ├── types/
│   │   └── index.ts                ✅ All TypeScript interfaces
│   ├── lib/
│   │   ├── utils.ts                ✅ Utility functions
│   │   └── api/
│   │       └── client.ts           ✅ API client with auth
│   ├── components/                 🚧 To be implemented
│   ├── hooks/                      🚧 To be implemented
│   └── app/                        🚧 To be implemented
```

## Next Steps - Implementing Remaining Features

### 1. Base UI Component Library

Create `/src/components/ui/` with these files:

#### Button.tsx
```typescript
import { ButtonHTMLAttributes, forwardRef } from 'react';
import { cn } from '@/lib/utils';

interface ButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: 'primary' | 'secondary' | 'tertiary' | 'ghost';
  size?: 'sm' | 'md' | 'lg';
  isLoading?: boolean;
}

export const Button = forwardRef<HTMLButtonElement, ButtonProps>(
  ({ className, variant = 'primary', size = 'md', isLoading, children, disabled, ...props }, ref) => {
    const variants = {
      primary: 'bg-primary text-white hover:bg-primary-dark',
      secondary: 'bg-secondary text-white hover:bg-secondary-dark',
      tertiary: 'border-2 border-primary text-primary hover:bg-primary hover:text-white',
      ghost: 'text-text-secondary hover:bg-neutral-pale-gray'
    };

    const sizes = {
      sm: 'h-9 px-3 text-sm',
      md: 'h-11 px-4',
      lg: 'h-13 px-6 text-lg'
    };

    return (
      <button
        ref={ref}
        className={cn(
          'btn inline-flex items-center justify-center rounded-md font-medium transition-colors',
          'focus-visible:ring-2 focus-visible:ring-border-focus disabled:opacity-50',
          variants[variant],
          sizes[size],
          className
        )}
        disabled={disabled || isLoading}
        {...props}
      >
        {isLoading ? 'Loading...' : children}
      </button>
    );
  }
);

Button.displayName = 'Button';
```

#### Input.tsx
```typescript
import { InputHTMLAttributes, forwardRef } from 'react';
import { cn } from '@/lib/utils';

interface InputProps extends InputHTMLAttributes<HTMLInputElement> {
  label?: string;
  error?: string;
  helperText?: string;
}

export const Input = forwardRef<HTMLInputElement, InputProps>(
  ({ className, label, error, helperText, id, ...props }, ref) => {
    const inputId = id || label?.toLowerCase().replace(/\s+/g, '-');

    return (
      <div className="w-full">
        {label && (
          <label htmlFor={inputId} className="block text-sm font-medium text-text-primary mb-1">
            {label}
          </label>
        )}
        <input
          ref={ref}
          id={inputId}
          className={cn(
            'input w-full rounded-md border border-border bg-background-surface px-3 py-2',
            'focus:ring-2 focus:ring-border-focus focus:border-border-focus',
            error && 'border-border-error',
            className
          )}
          {...props}
        />
        {error && <p className="mt-1 text-sm text-semantic-error">{error}</p>}
        {helperText && !error && <p className="mt-1 text-sm text-text-tertiary">{helperText}</p>}
      </div>
    );
  }
);

Input.displayName = 'Input';
```

#### Card.tsx
```typescript
import { HTMLAttributes, forwardRef } from 'react';
import { cn } from '@/lib/utils';

interface CardProps extends HTMLAttributes<HTMLDivElement> {
  elevated?: boolean;
}

export const Card = forwardRef<HTMLDivElement, CardProps>(
  ({ className, elevated, ...props }, ref) => {
    return (
      <div
        ref={ref}
        className={cn(
          'rounded-md bg-background-surface p-4',
          elevated ? 'shadow-medium' : 'border border-border',
          className
        )}
        {...props}
      />
    );
  }
);

Card.displayName = 'Card';
```

### 2. Authentication Implementation

#### src/lib/api/endpoints/auth.ts
```typescript
import { apiClient } from '../client';
import { AuthResponse, LoginCredentials, RegisterData, User, ApiResponse } from '@/types';

export const authApi = {
  login: async (credentials: LoginCredentials): Promise<AuthResponse> => {
    const response = await apiClient.post<ApiResponse<AuthResponse>>('/auth/login', credentials);
    const { access_token, refresh_token, user } = response.data;
    apiClient.setAccessToken(access_token);
    apiClient.setRefreshToken(refresh_token);
    return response.data;
  },

  register: async (data: RegisterData): Promise<AuthResponse> => {
    const response = await apiClient.post<ApiResponse<AuthResponse>>('/auth/register', data);
    const { access_token, refresh_token, user } = response.data;
    apiClient.setAccessToken(access_token);
    apiClient.setRefreshToken(refresh_token);
    return response.data;
  },

  logout: async (): Promise<void> => {
    await apiClient.post('/auth/logout');
    apiClient.clearTokens();
  },

  getCurrentUser: async (): Promise<User> => {
    const response = await apiClient.get<ApiResponse<User>>('/users/me');
    return response.data;
  }
};
```

#### src/hooks/useAuth.ts
```typescript
'use client';

import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { useRouter } from 'next/navigation';
import { authApi } from '@/lib/api/endpoints/auth';
import { LoginCredentials, RegisterData } from '@/types';

export function useAuth() {
  const queryClient = useQueryClient();
  const router = useRouter();

  const { data: user, isLoading } = useQuery({
    queryKey: ['user'],
    queryFn: authApi.getCurrentUser,
    retry: false,
    staleTime: 5 * 60 * 1000, // 5 minutes
  });

  const loginMutation = useMutation({
    mutationFn: authApi.login,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['user'] });
      router.push('/');
    },
  });

  const registerMutation = useMutation({
    mutationFn: authApi.register,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['user'] });
      router.push('/');
    },
  });

  const logoutMutation = useMutation({
    mutationFn: authApi.logout,
    onSuccess: () => {
      queryClient.clear();
      router.push('/login');
    },
  });

  return {
    user,
    isLoading,
    isAuthenticated: !!user,
    login: loginMutation.mutateAsync,
    register: registerMutation.mutateAsync,
    logout: logoutMutation.mutateAsync,
    isLoginLoading: loginMutation.isPending,
    isRegisterLoading: registerMutation.isPending,
  };
}
```

#### src/app/login/page.tsx
```typescript
'use client';

import { useState } from 'react';
import { useAuth } from '@/hooks/useAuth';
import { Button } from '@/components/ui/Button';
import { Input } from '@/components/ui/Input';
import { Card } from '@/components/ui/Card';
import Link from 'next/link';

export default function LoginPage() {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const { login, isLoginLoading } = useAuth();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    try {
      await login({ email, password });
    } catch (err) {
      setError('Invalid email or password');
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-background-app px-4">
      <Card className="w-full max-w-md p-8">
        <h1 className="text-h1-mobile font-bold text-center mb-6">Welcome to Homefy</h1>
        <form onSubmit={handleSubmit} className="space-y-4">
          <Input
            type="email"
            label="Email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
          />
          <Input
            type="password"
            label="Password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
          />
          {error && <p className="text-semantic-error text-sm">{error}</p>}
          <Button type="submit" className="w-full" isLoading={isLoginLoading}>
            Log In
          </Button>
        </form>
        <p className="mt-4 text-center text-sm text-text-secondary">
          Don't have an account?{' '}
          <Link href="/register" className="text-primary hover:underline">
            Sign up
          </Link>
        </p>
      </Card>
    </div>
  );
}
```

### 3. Dashboard Implementation

#### src/app/page.tsx
```typescript
'use client';

import { useAuth } from '@/hooks/useAuth';
import { useTasks } from '@/hooks/useTasks';
import { useDocuments } from '@/hooks/useDocuments';
import { Card } from '@/components/ui/Card';
import { Button } from '@/components/ui/Button';
import { Plus } from 'lucide-react';
import Link from 'next/link';

export default function DashboardPage() {
  const { user } = useAuth();
  const { data: tasks } = useTasks({ status: 'pending' });
  const { data: documents } = useDocuments();

  const getGreeting = () => {
    const hour = new Date().getHours();
    if (hour < 12) return 'Good morning';
    if (hour < 18) return 'Good afternoon';
    return 'Good evening';
  };

  return (
    <div className="p-4 md:p-6">
      <div className="mb-6">
        <h1 className="text-h1-mobile md:text-h1-desktop font-bold">
          {getGreeting()}, {user?.name}!
        </h1>
        <p className="text-text-secondary">You have {tasks?.length || 0} tasks today</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
        <Card elevated className="p-6">
          <p className="text-text-tertiary text-sm">Active Tasks</p>
          <p className="text-3xl font-bold mt-2">{tasks?.length || 0}</p>
        </Card>
        <Card elevated className="p-6">
          <p className="text-text-tertiary text-sm">Documents</p>
          <p className="text-3xl font-bold mt-2">{documents?.length || 0}</p>
        </Card>
        <Card elevated className="p-6">
          <p className="text-text-tertiary text-sm">Budget Status</p>
          <p className="text-3xl font-bold mt-2 text-semantic-success">On Track</p>
        </Card>
      </div>

      <div className="mb-6">
        <div className="flex justify-between items-center mb-4">
          <h2 className="text-h2-mobile font-semibold">Today's Tasks</h2>
          <Link href="/tasks">
            <Button variant="ghost" size="sm">View All</Button>
          </Link>
        </div>
        <div className="space-y-2">
          {tasks?.slice(0, 3).map((task) => (
            <Card key={task.id} className="p-4">
              <div className="flex items-start">
                <input type="checkbox" className="mt-1 mr-3" />
                <div className="flex-1">
                  <p className="font-medium">{task.title}</p>
                  <p className="text-sm text-text-tertiary">{task.due_date}</p>
                </div>
              </div>
            </Card>
          ))}
        </div>
      </div>

      <Link href="/tasks/new" className="fixed bottom-6 right-6">
        <Button className="rounded-full h-14 w-14">
          <Plus size={24} />
        </Button>
      </Link>
    </div>
  );
}
```

## Environment Variables

Create `.env.local`:

```bash
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api
NEXT_PUBLIC_SUPABASE_URL=https://your-project.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=your-anon-key
```

## Installation and Setup

```bash
# Install dependencies (Note: npm cache issue needs to be resolved first)
npm install

# Run development server
npm run dev
```

## Testing the Application

1. Start the backend API (port 8000)
2. Start the frontend (port 3000)
3. Navigate to http://localhost:3000
4. Register a new account
5. Test authentication flow
6. Test dashboard features

## Deployment Checklist

- [ ] Environment variables configured
- [ ] Build successful (`npm run build`)
- [ ] All routes accessible
- [ ] Authentication flow working
- [ ] API integration tested
- [ ] Mobile responsive verified
- [ ] Accessibility tested
- [ ] Performance optimized

## Additional Components Needed

1. **Document Management:**
   - DocumentUpload component (drag-drop)
   - DocumentList component (grid/list toggle)
   - DocumentCard component
   - DocumentDetail modal

2. **Task Management:**
   - TaskList component
   - TaskItem component
   - TaskForm modal
   - TaskCalendar component

3. **Finance Tracking:**
   - ExpenseForm component
   - IncomeForm component
   - BudgetChart component
   - TransactionList component
   - MonthlySummary component

4. **Layout Components:**
   - Header/Navbar
   - Sidebar (desktop)
   - BottomNav (mobile)
   - ProtectedRoute wrapper

## Key Features to Implement

### Document Upload
- Drag-and-drop zone using react-dropzone
- File validation (type, size)
- Upload progress indicator
- AI classification polling
- Preview before upload

### Task Management
- CRUD operations
- Filtering (status, priority, assigned)
- Calendar view using react-big-calendar
- Quick complete checkbox
- Due date picker

### Finance Tracking
- Expense/income entry forms
- Link receipts to expenses
- Monthly budget overview
- Spending by category charts
- Budget vs actual comparison

### PWA Features
- manifest.json configuration
- Service worker for offline support
- Install prompt
- Camera access for receipts
- Push notifications (future)

## Performance Optimizations

- Use React.memo for expensive components
- Implement virtualization for long lists
- Lazy load routes with dynamic imports
- Optimize images with next/image
- Enable React Query caching
- Debounce search inputs
- Implement skeleton screens

## Accessibility Checklist

- [ ] All interactive elements have 44x44px touch targets
- [ ] Keyboard navigation works throughout
- [ ] Focus indicators visible
- [ ] ARIA labels on icon buttons
- [ ] Form labels properly associated
- [ ] Color contrast meets WCAG AA
- [ ] Screen reader tested
- [ ] Semantic HTML used

## Next Implementation Priority

1. **Immediate (Week 2):**
   - Complete base UI components
   - Finish authentication flow
   - Document upload feature
   - Task list view

2. **Week 3:**
   - Task management (create, edit, complete)
   - Finance tracking basics
   - Calendar view
   - PWA manifest

3. **Polish:**
   - Loading states
   - Error handling
   - Empty states
   - Animations
   - Testing

## Support

For issues or questions:
1. Check API connection (backend must be running)
2. Verify environment variables
3. Check browser console for errors
4. Review network tab for API calls

This implementation provides a solid foundation for the Homefy frontend. All critical infrastructure is in place, and the remaining work is primarily building UI components and connecting them to the API client that's already configured.
