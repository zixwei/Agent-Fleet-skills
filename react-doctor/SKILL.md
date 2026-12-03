---
name: react-doctor
description: Diagnose and fix React codebase health issues. Use when reviewing React code, fixing performance problems, auditing security, or improving code quality.
version: 1.0.0
---

# React Doctor

Scans your React codebase for security, performance, correctness, and architecture issues. Outputs a 0-100 score with actionable diagnostics.

## Usage

```bash
npx -y react-doctor@latest . --verbose
```

## Workflow

1. Run the command above at the project root
2. Read every diagnostic with file paths and line numbers
3. Fix issues starting with errors (highest severity)
4. Re-run to verify the score improved

## Rules (47+)

- **Security**: hardcoded secrets in client bundle, eval()
- **State & Effects**: derived state in useEffect, missing cleanup, useState from props, cascading setState
- **Architecture**: components inside components, giant components, inline render functions
- **Performance**: layout property animations, transition-all, large blur values
- **Correctness**: array index as key, conditional rendering bugs
- **Next.js**: missing metadata, client-side fetching for server data, async client components
- **Bundle Size**: barrel imports, full lodash, moment.js, missing code splitting
- **Server**: missing auth in server actions, blocking without after()
- **Accessibility**: missing prefers-reduced-motion
- **Dead Code**: unused files, exports, types

## Score

- **75+**: Great
- **50-74**: Needs work
- **0-49**: Critical

## Automated checks

Optional [ratchet](https://github.com/itsthecsguy/ratchet) rules; the skill works the same without them.

### react-no-index-key

Correctness: array index as key.

```rule
when: commit
level: warn
pattern: \bkey=\{\s*(i|idx|index)\s*\}
in: **/*.tsx, **/*.jsx
except: **/*.test.*, **/*.spec.*, **/*.stories.*, **/__tests__/**
say: Array index used as a React key. Use a stable unique id from the data instead.
ok: items.map((item) => <Row key={item.id} />)
bad: items.map((item, i) => <Row key={i} />)
bad: <li key={index}>{name}</li>
```

### react-no-eval

Security: eval().

```rule
when: commit
level: warn
pattern: (^|[^\w.$])eval\s*\(
in: **/*.ts, **/*.tsx, **/*.js, **/*.jsx
except: **/*.test.*, **/*.spec.*, **/*.stories.*, **/__tests__/**, **/*.min.js
say: eval() found. Replace it with JSON.parse, a lookup table or an explicit function.
ok: const score = evaluate(input)
ok: const v = JSON.parse(text)
bad: const result = eval(userInput)
```

### react-no-transition-all

Performance: transition-all.

```rule
when: commit
level: warn
pattern: (\btransition-all\b|transition(-property)?:\s*all\b)
in: **/*.tsx, **/*.jsx, **/*.css, **/*.scss, **/*.html
except: **/*.stories.*, **/*.test.*, **/*.spec.*
say: transition-all animates every property. List only the properties that change (for example transition-colors, transition-opacity or transition-transform).
ok: <div className="transition-colors duration-150" />
ok: transition: opacity 150ms ease-out;
bad: <div className="transition-all duration-200" />
bad: transition: all 0.3s ease;
```

### react-no-moment

Bundle size: moment.js.

```rule
when: commit
level: warn
pattern: (from\s+|require\(\s*)['"]moment(-timezone)?['"]
in: **/*.ts, **/*.tsx, **/*.js, **/*.jsx
except: **/*.test.*, **/*.spec.*, **/*.stories.*
say: moment.js bloats the bundle. Use Intl, date-fns or dayjs instead.
ok: import { format } from 'date-fns'
bad: import moment from 'moment'
bad: const moment = require('moment')
```

### react-no-full-lodash

Bundle size: full lodash.

```rule
when: commit
level: warn
pattern: (import\s+(\*\s+as\s+)?\w+\s+from\s+|require\(\s*)['"]lodash['"]
in: **/*.ts, **/*.tsx, **/*.js, **/*.jsx
except: **/*.test.*, **/*.spec.*, **/*.stories.*
say: Importing all of lodash pulls it into the bundle. Import the single function (lodash/debounce) or use lodash-es named imports.
ok: import debounce from 'lodash/debounce'
ok: import { debounce } from 'lodash-es'
bad: import _ from 'lodash'
bad: const _ = require('lodash')
```
