---
description: "Content & UX writing canon for 2026. Covers microcopy, errors, empty states, formatting."
applyTo: "**/*.{tsx,jsx,ts,js,vue,svelte,html,mdx}"
---

# Content & UX Writing Canon — 2026

Most design fails on copy, not visuals. This file is the writing bar. Override clause from `design-quality-2026.instructions.md` applies — deviate when justified, state why.

---

## Voice & tone

- **Clear > clever.** No puns in errors. No emoji-as-meaning.
- **Active voice.** "We saved your changes." not "Your changes have been saved."
- **Second person.** "You" / "your", never "the user".
- **Contractions ok** (you're, can't, we'll) — sounds human.
- **No marketing fluff in product UI.** "Powerful AI-driven dashboard" → just "Dashboard".

## Capitalization

- **Sentence case** for buttons, labels, headings, menu items. NOT Title Case.
  - ✅ "Save changes" / "Account settings" / "New project"
  - ❌ "Save Changes" / "Account Settings" / "New Project"
- **ALL CAPS** only for tags/badges, with `+0.05em` letter-spacing.
- Proper nouns and acronyms keep their casing (GitHub, API, URL).

## Buttons & actions

- **Verb-led, specific.**
  - ✅ "Save changes" · "Delete account" · "Send invite"
  - ❌ "Submit" · "OK" · "Click here" · "Yes"
- **Destructive actions name the thing.** "Delete project" not "Delete".
- **Confirm dialogs**: button matches the action verb. Cancel is "Cancel" (always).
- **Loading states**: present continuous. "Saving…" not "Save".
- **Success toast**: past tense. "Changes saved" not "Save successful".

## Errors (the format that works)

Every error must answer: **what happened + how to fix it**.

- ❌ "An error occurred." / "Something went wrong." / "Error 500"
- ✅ "Couldn't save changes — check your connection and try again."
- ✅ "Email is already in use. Sign in instead?" *(with link)*
- ✅ "File too large. Maximum is 10 MB; this is 12 MB."

Rules:
- No stack traces or codes in user-facing errors (log them; show a friendly message).
- No blame. "You entered invalid email" → "That email format isn't valid".
- Provide a recovery path: link, button, or instruction.
- Inline > toast > modal. Field errors below the input via `aria-describedby`.

## Empty states (the format that works)

Every empty state has 4 parts:

1. **Icon or illustration** (token-driven SVG).
2. **Headline** — what's empty, in 5-8 words. ("No projects yet")
3. **Subtext** — why it matters or what to do. One sentence. ("Create your first project to start tracking work.")
4. **Primary action** — the obvious next step. ("Create project")

Never: just an icon + "Nothing here". Never blame the user for emptiness.

## Loading states

- **< 300ms**: no indicator (would flash).
- **300ms–1s**: subtle spinner / shimmer.
- **1s–10s**: skeleton matching final layout (DEFAULT for content).
- **> 10s**: progress indicator with percentage or step count + cancel option.
- Never block the whole UI for a partial load. Use streaming + Suspense.

## Numbers, dates, currency, plurals

- **Numbers**: `Intl.NumberFormat`. Locale-aware separators. `1,234` (en-US) / `1.234` (de-DE).
- **Compact format** for big numbers: `Intl.NumberFormat(locale, { notation: "compact" })` → `1.2K`, `3.4M`. Use in cards/tickers.
- **Currency**: `Intl.NumberFormat(locale, { style: "currency", currency })`. Never `"$" + value`.
- **Dates**: `Intl.DateTimeFormat` or `date-fns` / `Temporal`.
  - Relative for < 7 days: "2 hours ago", "yesterday".
  - Absolute after: "Mar 14, 2026".
  - Always include year if not current year.
- **Times**: 12h or 24h based on locale. `Intl.DateTimeFormat` decides.
- **Plurals**: ICU MessageFormat, never `count + (count === 1 ? "item" : "items")`. Use `next-intl` / `formatjs`.
- **Zero state**: write it explicitly. "No items" not "0 items".

## Form labels & placeholders

- **Label is mandatory and visible.** Floating labels are fine if they end up visible above the input.
- **Placeholder ≠ label.** Placeholders are example values, not instructions.
- **Helper text** below the field for format hints. ("Use 8+ characters with a number")
- **Required marker**: `*` after the label, with `aria-required="true"`.
- **Optional marker** when most fields are required: "(optional)" in subdued text.
- **Validation timing**: on blur for first error, on change after first error shown.

## Confirmation & destructive actions

- **Two levels of confirmation only for irreversible actions.** Don't confirm "Save".
- **Type to confirm** for catastrophic actions ("Type DELETE to confirm").
- **Show what will happen.** "This will permanently delete 12 files. This cannot be undone."
- **Provide undo** when possible (toast with "Undo" for 5-10 seconds beats a confirm dialog).

## Notifications & toasts

- **Toasts**: 5s for success, 8s for warning, sticky for error (with close button).
- **Stack max 3.** Older ones auto-dismiss.
- **Position**: bottom-right (DEFAULT) or top-center for blocking.
- **Always dismissible** with Esc and a close button.
- **Don't toast obvious things.** Saving a form that shows "Saved" inline doesn't need a toast.

## Inclusive language

- **No gendered defaults.** "they/them" if unknown. Never "guys".
- **No ableist language.** "Hidden" not "blind to". "Disabled" is fine for UI controls.
- **Avoid idioms** in product UI — they don't translate. "Piece of cake" → "Easy".
- **Direction-neutral**: "previous/next" not "left/right" (RTL).
- **Country-neutral examples**: don't assume USD, MM/DD, imperial units.

## Accessibility-aware writing

- **Link text describes destination.** ❌ "Click here" / "Read more". ✅ "Read the API docs".
- **Don't rely on visual context.** A screen reader reading "Click here" out of order has no info.
- **Headings are a skim outline.** Make them informative, not cute.
- **Image `alt`**: describes purpose, not appearance. Decorative = `alt=""`.

## AI / streaming UI copy

- **Be honest about uncertainty.** "I'm not sure, but…" beats fake confidence.
- **Cite sources** inline when generating from data.
- **Streaming labels**: "Thinking…" / "Searching docs…" / "Writing…" — show *what*, not just a spinner.
- **Tool calls collapsed by default** with one-line summary. ("Searched 12 files")
- **Errors in AI flows**: tell the user the model couldn't do it AND offer a retry or alternative.

---

## Hard rules summary

1. Sentence case for UI text.
2. Verb-led specific buttons.
3. Errors = what + how to fix, never bare "Something went wrong".
4. Empty states have icon + headline + subtext + action.
5. `Intl` for all numbers/dates/currency.
6. ICU plurals, never string concat.
7. Labels visible, placeholders are examples not labels.
8. Link text describes destination.
9. Toasts dismissible, max 3 stacked.
10. Inclusive, direction-neutral, locale-neutral by default.
