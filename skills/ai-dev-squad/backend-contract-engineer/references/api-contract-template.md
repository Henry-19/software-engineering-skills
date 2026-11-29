# API Contract & Security Reference

## Standard Response & Error Envelope (TypeScript)
```typescript
export interface ApiError {
  error: {
    code: 'UNAUTHORIZED' | 'FORBIDDEN' | 'VALIDATION_ERROR' | 'NOT_FOUND' | 'RATE_LIMITED' | 'INTERNAL_ERROR';
    message: string;
    details?: Record<string, string[]>;
  };
}

export interface PaginatedResponse<T> {
  data: T[];
  nextCursor: string | null;
  totalCount?: number;
}
```

## Security Checklist per Route
1. Validate body/query with Zod/Pydantic before business logic.
2. Verify resource ownership (`record.ownerId === session.userId`) on `GET/:id`, `PATCH/:id`, `DELETE/:id`.
3. Never return sensitive fields (`passwordHash`, internal tokens) in DTOs.
