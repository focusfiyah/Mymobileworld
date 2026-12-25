---
name: gsap
description: Official GreenSock GSAP reference for writing web animation code: tweens and easing, timelines, ScrollTrigger (scroll, pin, scrub), plugins (Flip, SplitText, Draggable), gsap.utils, React (useGSAP) and Vue/Svelte cleanup, and performance. Use when Ralph or a job needs a GSAP animation, a scroll effect on a landing page, a HyperFrames or web-design-stack motion, or says GSAP, ScrollTrigger, timeline, stagger, easing.
---

# GSAP

The official GreenSock agent skills (MIT), merged into one skill so the library holds one entry instead of eight.
Read only the reference the task needs.

| Task | Read |
| --- | --- |
| tweens, easing, duration, stagger, matchMedia / reduced motion | `references/gsap-core.md` |
| sequencing, position parameter, nesting, playback | `references/gsap-timeline.md` |
| scroll-linked, pinning, scrub, parallax | `references/gsap-scrolltrigger.md` |
| Flip, SplitText, Draggable, ScrollSmoother, CustomEase, SVG/physics plugins | `references/gsap-plugins.md` |
| clamp, mapRange, snap, random, wrap, pipe | `references/gsap-utils.md` |
| React / Next.js (`useGSAP`, cleanup) | `references/gsap-react.md` |
| Vue, Svelte, other frameworks | `references/gsap-frameworks.md` |
| jank, will-change, batching | `references/gsap-performance.md` |

## Context

Used with `web-design-stack` (one scroll moment per page) and the `hyperframes*` skills (HyperFrames timelines are
GSAP, paused and seek-safe: follow `hyperframes-animation`, which wins where the two differ). Source and install
date: `SOURCE.md`.
