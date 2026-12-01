---
title: Tom Quách, senior frontend engineer
hide:
  - navigation
  - toc
---

<div class="hero" markdown>

# Tom Quách

<p class="headline">Senior frontend engineer · React, TypeScript, React Native</p>

<p class="summary">Software engineer with 7 years across web, mobile and design systems. I make slow products fast, lead large migrations to a clean finish, and write things down so whole teams move faster. I use AI coding agents every day and teach teams to use them well.</p>

<div class="contact" markdown>
:material-map-marker: Ho Chi Minh City, Vietnam
:material-email: [qtthong1997@gmail.com](mailto:qtthong1997@gmail.com)
:material-github: GitHub: [thongquach](https://github.com/thongquach)
:material-linkedin: LinkedIn: [tomquach1997](https://www.linkedin.com/in/tomquach1997/)
</div>

[:material-download: Download CV (PDF)](assets/tom-quach-cv.pdf){ .md-button .md-button--primary }
[:material-book-open-variant: Read my writing](writing/index.md){ .md-button }

</div>

## Impact at a glance

<div class="grid cards" markdown>

-   <span class="metric">60% faster</span>
    **Page load time (P95), 10 s → 4 s**

    Shipped the first feature of a new frontend inside the legacy app, then cut its load time and payload (6.6 MB → 1.5 MB) with a CDN, compression and caching.

    [:octicons-arrow-right-24: How it was done](writing/frontend/asset-caching-and-cdn-rollout.md)

-   <span class="metric">12 languages</span>
    **Localization, from prototype to launch**

    Led the frontend side of translating the whole product: 30 modules, frontend and notifications, with a shared glossary and automated checks. Zero regressions at launch.

    [:octicons-arrow-right-24: The foundation](writing/i18n/fev1-i18n-foundation-and-typed-keys.md)

-   <span class="metric">6.4 GB → 0.43 GB</span>
    **A crashing page made fast**

    Took an enterprise permissions page from about a minute and frequent browser crashes to 10–25 seconds, by fixing data loading on both frontend and backend.

    [:octicons-arrow-right-24: Performance lessons](writing/frontend/performance-large-data-and-api-calls.md)

-   <span class="metric">~50% faster tests</span>
    **Hours back for every engineer**

    Measured CI across four repos, ranked 29 fixes, and cut end-to-end tests from 15 to 8 minutes and unit tests from 11–17 to about 5, which also speeds up urgent fixes.

    [:octicons-arrow-right-24: Speeding up CI](writing/ci-and-tooling/speeding-up-ci.md)

-   <span class="metric">End to end</span>
    **Automation platform migration**

    Owned the move of customers' automation rules to a new workflow engine: reports, rollback plan, about 30 parity fixes, and a self-service migration tool with dry run and one-click undo.

    [:octicons-arrow-right-24: Engine design patterns](writing/architecture/durable-workflow-engine-design-patterns.md)

-   <span class="metric">Team multiplier</span>
    **AI agents, used well**

    Gave the engineering team a talk and playbook on managing AI coding agents, and built shared skills and instruction files that the team uses daily.

    [:octicons-arrow-right-24: Managing agents like a team](writing/ai-agents/managing-ai-agents-like-a-team.md)

</div>

## Experience

### Momos · Frontend Software Engineer II
<p class="job-meta">Aug 2024 – now · US startup: an all-in-one engagement platform for restaurant brands (reviews, inbox, cases, surveys, marketing, analytics)</p>

- Implemented the first feature in the new frontend codebase, embedded in the legacy app, and cut its **P95 load time 60%** (10 s → 4 s) and payload **6.6 MB → 1.5 MB** with a CDN, pre-compressed assets and long-lived caching.
- Led localization from proof of concept to general availability as **frontend lead**: **12 languages, 30 modules**, frontend and backend notifications, with a glossary, automated key generation and AI-agent skills. Shipped with zero regressions.
- Owned **Automation 3.0** end to end, starting with migrating customers' legacy rules: convertibility report, rollback plan, before/after snapshots and a monitoring runbook. Extended the workflow builder to surveys, reviews and Facebook/Instagram messages.
- Built a **self-service migration tool** for support to move a customer's legacy automation rules to the new engine, with a dry-run safety gate, rule-by-rule explanations, confirmation prompts and one-click undo, proven on production.
- Closed the behaviour gaps between the old and new automation engines across **about 30 changes**, so migrated rules reply, assign, retry and skip exactly as before, without touching the legacy system.
- Delivered automation triggers driven by **AI-assigned feedback tags** across cases, reviews and surveys, verified end to end and released to all accounts after a phased rollout.
- Retired the legacy automation product for new customers and opened the new workflow builder to every account, using a fail-safe cutoff and a feature flag.
- Removed misleading failure alerts by separating deliberate skips from real errors, and added automatic retry and clean-up of stuck workflow starts.
- Built workflow notification emails: localized templates, rendering of brand-authored emails, masking of customers' personal data per recipient, and SLA escalation alerts.
- Built the company-wide **type-safe feature flag system**, unifying behaviour across both frontends and driving flag clean-up after launch.
- Cut a permissions page from **about 1 min to 10–25 s** and memory use from **6.4 GB to 0.43 GB**, ending browser crashes.
- Improved Analytics **P75 load time 13%** by removing **41–97%** of unnecessary API calls on key pages, verified in Datadog.
- Owned frontend CI/CD: self-hosted runners, unit tests in CI, lint rules that fail the build, and required checks. Measured CI across four repos, ranked 29 improvements and cut test time **about 50%** (end-to-end tests 15 → 8 min, unit tests 11–17 → about 5 min).
- Hardened logging against credential leaks with a redaction layer for all outbound request logs, and built automated abuse monitoring that runs every 15 minutes.
- Built a split-tunnel VPN tool for engineers that cut VPN traffic **~31%**.
- Added two-factor authentication to the mobile app with backward compatibility, and a developer mode that replaced a 20-minute rebuild with instant endpoint switching.

<p class="job-meta">React, React Native, TypeScript, Node.js, Zustand, TanStack Query, Ant Design, Datadog, AWS, Auth0, Claude Code</p>

### Yojee · Frontend Developer, web and mobile
<p class="job-meta">Jan 2023 – Aug 2024 · Singapore startup: transport management for road carrier networks</p>

- **Sole mobile maintainer**: owned the React Native app end to end, from features and upgrades to store releases.
- Upgraded React Native **0.67 → 0.73**, improving app **startup time 20%**.
- Cut mobile deployment time **40%** by removing redundant CI steps.
- Simplified driver workflows with text recognition, autocomplete and barcode scanning; added location-based task suggestions.
- Introduced a semantic theming system and a type-safe i18n utility that catches missing translation keys at compile time.

<p class="job-meta">React, React Native, redux-saga, Vision Camera, CircleCI, Fastlane, MUI, Nx</p>

### Employment Hero · Frontend Developer, web and mobile
<p class="job-meta">Apr 2021 – Dec 2022 · Australian unicorn: cloud HR, payroll and benefits</p>

- Maintained the company **design system**: reusable components following Atomic Design, UI/UX and accessibility reviews.
- Owned the library's API, versioning and deprecations, including custom ESLint rules to retire legacy components.
- Drove **TypeScript adoption**: delivered the company's first TypeScript feature and migrated Flow, JavaScript and ReasonML code.
- Implemented a super-app feature flag for partial rollout and instant reversal; added analytics tracking and mobile end-to-end tests.

<p class="job-meta">React, React Native, Redux Toolkit, styled-components, Emotion, Jest, Detox, Docusaurus</p>

### Netcompany · Developer
<p class="job-meta">Feb 2020 – Mar 2021 · Large Northern European IT services company</p>

- Built insurance and public-health websites for Danish clients (React, Guidewire Jutro, Microsoft Dynamics CRM, .NET, SQL).

## Skills

**Core:** React · TypeScript · React Native · Zustand · Redux · TanStack Query · i18n · design systems · web performance and CDNs · Jest

**Also:** Node.js · SQL · AWS · Datadog · GitHub Actions · CircleCI · Fastlane · Detox · Claude Code and AI-agent workflows

## Education

**B.Sc. Computer Science**, Vietnamese-German University with Frankfurt University of Applied Sciences, 2016–2020. GPA 8.7 (Excellent), **ranked 2nd**.

- 100% tuition scholarship for 3 years; DAAD scholarship for a semester in Germany
- Thesis: deep neural networks to segment COVID-19 CT images
- English: IELTS 7.5 · Vietnamese: native
