<a href="https://aiforui.dev/">
<img width="360" height="202" alt="opengraph-image 2" src="https://github.com/user-attachments/assets/84fca9a6-0b2b-4927-8f48-f3ce194a5c47" />
</a>

# Skills For Designers and Engineers

## 中文版安装（oldwinter fork）

这是上游 `emilkowalski/skills` 的中文化 fork。安装后直接读取 `skills/*/SKILL.md`：每个入口先给简体中文执行导读，再保留上游英文执行规范。当前 22 个 skill 都是中文 runtime 入口，包括新增的 `ask-emil`、`fix-layout-shift`、`interrupt-ui` 与 `learn-taste`。

```bash
npx skills add oldwinter/emilkowalski-skills --full-depth
```

Claude Code 插件安装指向同一中文 fork。插件名为 `emil`，调用时使用 `/emil:animate`、`/emil:review-animations` 这类命名空间命令：

```text
/plugin marketplace add oldwinter/emilkowalski-skills
/plugin install emil@emilkowalski
```

[![skills.sh](https://skills.sh/b/emilkowalski/skills)](https://skills.sh/emilkowalski/skills)

For designers and engineers to help them build better user interfaces.

Knowing whether you made a right choice when it comes to animations, or design in general, is hard. These skills aim to help you get to those right decisions faster.

They are based on my years of experience working at companies like Vercel and Linear.

All the skills here are a side-effect of domain-expertise. AI doesn’t replace such expertise, it amplifies what you can get out of it and makes you way better relative to others.

So learn to code, design, or develop expertise in any other field. It’s extremely valuable.

You can stay up to date with my skills here:

[Sign Up To The Newsletter](https://aiforui.dev/newsletter)

## Install

```bash
npx skills@latest add oldwinter/emilkowalski-skills --full-depth
```

Every skill page at [aiforui.dev/skills](https://aiforui.dev/skills) shows when to use the skill, an example of the result, and prompts to try.

## Why use it?

Agents don’t have great taste

I have seen plenty of times that agents don’t pick the right ingredients for an animation. An `ease-in` easing for an enter animation when it’s supposed to be `ease-out` ([here’s why](https://emilkowal.ski/ui/7-practical-animation-tips#4.-choose-the-right-easing)). Or they choose a solid border instead of a semi-transparent shadow for your UIs.

All these small things compound and make your interface either amazing, or just... not that great.

As explained in [Agents with Taste](https://emilkowal.ski/ui/agents-with-taste), these skills list all the little mistakes agents can potentially make and explain how to fix them.

This is your shortcut to great interfaces. A shortcut to stand out in a sea of slop.

## Reference

- **[emil-design-eng](./skills/emil-design-eng/SKILL.md)** — The main skill that consists of mostly animation, but also some design advice. Component patterns: [COMPONENTS.md](./skills/emil-design-eng/COMPONENTS.md). Performance reference: [PERFORMANCE.md](./skills/emil-design-eng/PERFORMANCE.md).
- **[animate](./skills/animate/SKILL.md)** — Builds an animation from scratch while choosing the correct curve, duration, properties, and so on. Exact recipes: [RECIPES.md](./skills/animate/RECIPES.md).
- **[animate-expo](./skills/animate-expo/SKILL.md)** — The same bar, for React Native and Expo: gestures, sheets, haptics, screen transitions, and keeping motion off the JS thread. Recipes: [RECIPES.md](./skills/animate-expo/RECIPES.md).
- **[review-animations](./skills/review-animations/SKILL.md)** — Review your animations in a strict way, based on my rules. Precise values: [STANDARDS.md](./skills/review-animations/STANDARDS.md).
- **[improve-animations](./skills/improve-animations/SKILL.md)** — Audit all the animations in your codebase and get prioritized, self-contained plans that any agent can execute. Playbook: [AUDIT.md](./skills/improve-animations/AUDIT.md). Plan shape: [PLAN-TEMPLATE.md](./skills/improve-animations/PLAN-TEMPLATE.md).
- **[find-animation-opportunities](./skills/find-animation-opportunities/SKILL.md)** — Search your UI for places that would genuinely benefit from motion, while also telling you what not to animate.
- **[remove-animations](./skills/remove-animations/SKILL.md)** — The opposite of finding opportunities: remove the animations your app doesn't need, think of motion on keyboard shortcuts, fade-ins on every section, and delay on every tooltip in a group.
- **[choreograph](./skills/choreograph/SKILL.md)** — Coordinate several elements that animate together: what leads, what follows, what runs in parallel, and what shouldn't move at all. Recipes: [RECIPES.md](./skills/choreograph/RECIPES.md).
- **[animation-performance](./skills/animation-performance/SKILL.md)** — Fix animations that drop frames. It includes lots of subtle issues that most agents miss.
- **[animation-vocabulary](./skills/animation-vocabulary/SKILL.md)** — Get better animations from an AI by telling it exactly what you want by using the right words.
- **[apple-design](./skills/apple-design/SKILL.md)** — Apple’s principles for interface design and fluid motion, distilled from their WWDC design talks and translated for the web.
- **[gestures](./skills/gestures/SKILL.md)** — Build drag, swipe, and sheet interactions that track the finger 1:1, carry the speed of the release, and can be caught mid-animation.
- **[pick-ui-library](./skills/pick-ui-library/SKILL.md)** — Have your agent pick the right library for the task based on libraries I use and trust, instead of letting AI hand-roll a toast component or install an abandoned package.
- **[prototype](./skills/prototype/SKILL.md)** — Build multiple different versions of a UI piece you describe and go through them using a switcher. Picker spec: [PICKER.md](./skills/prototype/PICKER.md).
- **[mobile-native](./skills/mobile-native/SKILL.md)** — Make your web app feel native on a phone: sticky hover states, tap highlight flashes, the 100vh bug, inputs that zoom the page, laggy taps, safe areas, and the rest of the small fixes that separate a website from an app.
- **[break-ui](./skills/break-ui/SKILL.md)** — Try to break the UI you built with worst-case data: long names, unusual emails, one-letter names, huge counts, empty lists, long labels. Test data: [CATALOG.md](./skills/break-ui/CATALOG.md).
- **[fix-layout-shift](./skills/fix-layout-shift/SKILL.md)** — Load every page on a slow connection at mobile and desktop widths, record every layout shift (on load and after interaction), fix the cause instead of the symptom, and get a before and after video of every fix. Shift catalog: [CATALOG.md](./skills/fix-layout-shift/CATALOG.md).
- **[interrupt-ui](./skills/interrupt-ui/SKILL.md)** — Interrupt every animation in your app halfway, and fix the ones that jump, restart, or ignore your clicks.
- **[learn-taste](./skills/learn-taste/SKILL.md)** — Run it at the end of a session. It collects every design correction you made, including the edits you made yourself, and turns each one into a rule with its reason in your `DESIGN.md`, so the next agent doesn’t make the same mistake.
- **[ask-emil](./skills/ask-emil/SKILL.md)** — Not sure which skill to use? Describe your situation and it points you to the right skill, or the right sequence of them, from idea to shipped.
- **[ask-sonner](./skills/ask-sonner/SKILL.md)** — Your guide to working with [Sonner](https://sonner.emilkowal.ski), my toast library. Contains setup, styling, recipes, and fixes for the most common issues. Prop tables: [API.md](./skills/ask-sonner/API.md).
- **[write-swift](./skills/write-swift/SKILL.md)** — Write modern Swift. Includes: value types, Swift 6 concurrency, generics, performance, and Swift Testing.
