---
name: sonner
description: "Sonner is an opinionated toast component for React. Use when the user needs toast notifications in a React app — render a <Toaster /> once, then call toast() from anywhere."
license: MIT
metadata:
  repository: "https://github.com/emilkowalski/sonner"
  wrapper: true
  note: "Wrapper skill: the upstream repo has no SKILL.md. Written from the upstream README (fetched 2026-12-03). License per GitHub repo metadata (not stated in the README)."
---

# Sonner

Sonner is an opinionated toast component for React. Background and rationale: https://emilkowal.ski/ui/building-a-toast-component.

## What problem it solves

- Toast notifications without designing the toast system: stacking, dismissal, positioning, and animation are handled by the component.
- One-line API: once mounted, any part of the app can fire a toast.

## How the agent uses it

```bash
npm install sonner
```

Add `<Toaster />` to the app — it is the place where all toasts render. Then use `toast()` from anywhere:

```jsx
import { Toaster, toast } from 'sonner';

function App() {
  return (
    <div>
      <Toaster />
      <button onClick={() => toast('My first toast')}>Give me a toast</button>
    </div>
  );
}
```

Full API reference: https://sonner.emilkowal.ski/getting-started.

## Key facts

- React only.
- The README also points to an `/ask-sonner` agent skill (`npx skills add https://github.com/emilkowalski/skills --skill ask-sonner`) for Sonner-specific help — a separate repo, not part of this wrapper.

## Source

- Upstream: https://github.com/emilkowalski/sonner
- Docs: https://sonner.emilkowal.ski/
- License: MIT (per GitHub repo metadata; not stated in the README)
