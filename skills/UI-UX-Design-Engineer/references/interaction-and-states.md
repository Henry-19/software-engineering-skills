# Interaction Mechanics & The 5 Core Screen States

## 1. Deep Dive: The 5 Essential Screen States

A production UI is defined by how it handles edge cases and transitions, not just its perfect populated state.

```
       ┌──────────────┐
       │   INITIAL    │
       └──────┬───────┘
              │ fetch()
              ▼
       ┌──────────────┐
       │   LOADING    │  ───► Skeleton screens matching layout geometry
       └──────┬───────┘
              │
       ┌──────┴──────────────────────────┐
       │                                 │
[Data > 0]                        [Error Encountered]
       ▼                                 ▼
┌──────────────┐                  ┌──────────────┐
│  IDEAL STATE │                  │  ERROR STATE │
└──────┬───────┘                  └──────┬───────┘
       │                                 │ Retry
[Data = 0]                               ▼
       ▼                          ┌──────────────┐
┌──────────────┐                  │   RECOVERY   │
│ EMPTY STATE  │                  └──────────────┘
└──────────────┘
```

### 1.1 Ideal State
- **Real-world edge cases:** Always test names with 30+ characters, non-ASCII characters, and variable badge counts.
- **Data formatting:** Use localized numbers (`Intl.NumberFormat`), relative time with full date tooltips, and clear unit suffixes.
- **Actionability:** Hover/focus states reveal secondary actions (copy ID, pin, delete) without cluttering the resting state.

### 1.2 Loading State (Skeleton Screens)
- **Geometry Match:** Skeletons must mirror the exact dimensions (height, width, border-radius) of the rendered content.
- **Pulse Animation:** Subtle opacity pulse (`0.6` to `1.0`) over `1.5s ease-in-out`. Avoid harsh white shimmering sweeps on dark backgrounds.
- **Progressive Hydration:** Render navigation and page headers immediately while async tables or feeds hydrate.

### 1.3 Empty State
- **Three Core Elements:**
  1. Contextual illustration or high-clarity icon (not an arbitrary doodle).
  2. Clear, empathetic heading ("No items created yet").
  3. Actionable next step with an immediate CTA ("Create your first item").
- **Educational Value:** Mention what benefits occur once the user completes the action.

### 1.4 Error State
- **User-Centric Messaging:** Never dump raw SQL, stack traces, or `500 Internal Server Error` to the user.
- **Clear Explanation:** Say what went wrong in plain human language ("Unable to load data due to network connection loss").
- **Recovery Pathway:** Always provide an immediate recovery mechanism:
  - Primary button: "Try again" (triggers re-fetch).
  - Secondary link: "Check system status" or "Contact support".
  - Collapsible accordion for technical details (error code, trace ID for support tickets).

### 1.5 Degraded / Partial State
- If secondary widgets (e.g. analytics chart) fail while primary widgets (e.g. active student list) succeed, display an inline alert card inside the failed widget instead of crashing or blocking the entire screen.

---

## 2. Micro-Interactions & Spring Physics

### 2.1 CSS Transition Curves
Avoid linear transitions for UI elements. Use deceleration curves for entering elements and acceleration curves for exiting elements:

```css
:root {
  /* Natural Spring Bezier */
  --ease-spring: cubic-bezier(0.16, 1, 0.3, 1);
  --ease-out-quad: cubic-bezier(0.25, 0.46, 0.45, 0.94);
  --ease-in-out-cubic: cubic-bezier(0.65, 0, 0.35, 1);
}

/* Button Micro-Feedback */
.btn-interactive {
  transition: transform 120ms var(--ease-spring),
              background-color 150ms ease-out,
              box-shadow 150ms ease-out;
}

.btn-interactive:hover {
  transform: translateY(-1px);
}

.btn-interactive:active {
  transform: translateY(1px) scale(0.98);
}
```

### 2.2 Accessible Focus Rings
Never hide focus outlines for keyboard users. Use a distinct, offset focus ring:
```css
*:focus-visible {
  outline: 2px solid var(--border-focus);
  outline-offset: 2px;
}
```

### 2.3 Reduced-Motion Compliance
Always include media queries to respect user OS accessibility preferences:
```css
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

---

## 3. Choreographed Motion, Scroll-Reveal & Media UX Patterns

### 3.1 Staggered Entrance & Idempotent Scroll-Reveal
Use `IntersectionObserver` to reveal newly loaded cards only once when they enter the viewport, skipping immediately if `prefers-reduced-motion: reduce` is active:
```typescript
export function useScrollReveal(selector: string, dependencyKey: string) {
  useEffect(() => {
    if (
      typeof IntersectionObserver === 'undefined' ||
      window.matchMedia('(prefers-reduced-motion: reduce)').matches
    ) {
      return;
    }

    const items = document.querySelectorAll<HTMLElement>(`${selector}:not([data-motion-seen])`);
    if (!items.length) return;

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          const el = entry.target as HTMLElement;
          el.classList.remove('motion-pending');
          el.dataset.motionSeen = 'true';
          observer.unobserve(el);
        });
      },
      { threshold: 0.1, rootMargin: '0px 0px 45px 0px' }
    );

    items.forEach((el) => {
      el.classList.add('motion-pending');
      observer.observe(el);
    });

    return () => {
      observer.disconnect();
      items.forEach((el) => el.classList.remove('motion-pending'));
    };
  }, [selector, dependencyKey]);
}
```

### 3.2 Editorial Split Hero & GPU-Composited Ambient Motion
- **Fluid Display Typography:** Use `clamp(2.25rem, 3.5vw, 3.5rem)` with tight negative tracking (`letter-spacing: -0.04em`) and `line-height: 1.13` for hero headlines.
- **Living Media Depth:** Combine subtle Ken Burns drift (`scale(1.05)` to `scale(1.15)` over `10s`) with a low-opacity diagonal light sweep (`pointer-events: none`) and a floating glassmorphic caption pill (`backdrop-filter: blur(...)`) anchored inside the media frame.

### 3.3 Media Upload & Dark Mode Control Parity
- **Dual-Source Media Playback:** Always support both direct uploaded media (`<video controls>` for `.mp4`/`.webm`) and external embeds (`<iframe>`), never assuming all video URLs are third-party embeds.
- **Metadata Auto-Fill:** When a user selects a local video file, read `HTMLVideoElement.onloadedmetadata` to auto-populate duration fields instead of forcing manual entry.
- **Dark Mode Form Parity:** Audit every `<input>`, `<select>`, and `<textarea>` in admin/editor views for explicit dark-mode surface and text contrast (e.g., `dark:bg-slate-950 dark:text-white dark:border-slate-700`).
