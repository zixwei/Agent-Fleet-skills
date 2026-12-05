# Motion

## Specify the interaction

- Name what the movement communicates and what triggers it. Define the starting state, end state, interruption behavior, and reduced-motion behavior. Keep action feedback immediate and keep the next action available while cosmetic motion settles.
- Use the project’s duration and easing tokens. For a new system, tune quick control feedback and longer panel transitions to perceived latency and travel distance. Keep related transitions consistent. Prefer easing that settles promptly when entering and starts promptly when leaving.
- Start with CSS transitions for simple changes. Use the existing animation or gesture system for interruptible sequences, shared layouts, springs, or drag when it clearly reduces complexity. Coordinate focus, route changes, and assistive-technology announcements with the logical state rather than animation completion.

For a new system, start around 120–180 ms for control feedback and 180–280 ms for a compact panel transition. Treat these as starting points and tune by distance, interaction frequency, and observed latency. A save button, for example, can show its pending state immediately while the icon color transitions. A mobile drawer can use a short translation and a separate backdrop fade while the dialog primitive handles its focus lifecycle.

## Preserve interaction and render performance

- Prefer targeted `transform` and `opacity` transitions when equivalent. Check paint-heavy filters, growing layers, and layout-affecting animations in a trace when they affect responsiveness. Keep layout reads and writes ordered in custom frame loops and release any temporary compositor hints.
- Handle reversals and rapid input. A rapidly toggled drawer should move toward the latest state. A cancelled gesture should settle to a valid position. Ensure unmount, interrupted transitions, and listeners all clean up. Keep hidden or exiting interactive content out of the focus order once it stops being operable.
- Implement `prefers-reduced-motion` in CSS and respect it in JavaScript-driven motion. Preserve state, focus, and feedback. Use an immediate update or restrained fade when movement conveys no essential information. Provide accessible alternatives for gesture-only or motion-triggered actions.
- Choose the transition origin from the interaction: a popover tracks its trigger, while a view transition preserves the recognizable region that stays in context. Let repeated actions interrupt or retarget movement from its current position. Avoid a sequence of ornamental transitions delaying a repeated task.

## Check behavior at actual speed

Operate the interaction slowly, rapidly, and while reversing direction. Test focus after transitions, reduced motion, runtime cleanup, narrow touch input, and any expected slow-device conditions. Verify the final state even when the animation is skipped or interrupted.
