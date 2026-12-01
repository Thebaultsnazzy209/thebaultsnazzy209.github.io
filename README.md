# Tech sharings

Technical write-ups by Tom Quach, an engineer at Momos, collected from internal Slack channels and Notion pages and edited for public reading.

Each note keeps the original reasoning and conclusions. Customer names, colleagues' names, internal links, identifiers and other confidential details have been removed or generalised. Every file ends with a **Sources** line giving the original date(s) and where it was first posted.

A few terms come up often:

- **FEv1 / FEv2:** the legacy React web app (which also hosts the newer app in an iframe) and the newer front-end monorepo (the Merchant Portal).
- **BEv1 / BEv2:** the legacy and the newer back ends, which share one Postgres database.

## Contents

### Frontend

| Note | What it covers |
| --- | --- |
| [Front-end performance with large data](frontend/performance-large-data-and-api-calls.md) | Don't fetch everything, avoid O(n^2) work on large arrays, and cut redundant API calls (97% fewer calls on one endpoint). |
| [Component structure and refactoring](frontend/component-structure-and-refactoring.md) | Split giant files, call APIs where the data is used, and refactor when you are already in a file. |
| [React patterns](frontend/react-patterns-and-hooks.md) | Exhaustive deps, no wrapper hooks, styled-components outside render, typed Redux hooks. |
| [Feature flags](frontend/feature-flags.md) | One flag structure, fail-open vs fail-closed when config is missing, and removing flags after GA. |
| [Data fetching and error notifications](frontend/fetching-and-error-notifications.md) | Two fetch tools with different behaviour, grouping duplicate error toasts, named parameters. |
| [Image uploads](frontend/images-and-upload-size-caps.md) | How one oversized image caused an egress bill, and why to cap both bytes and pixels. |
| [Rendering HTML safely](frontend/rendering-html-safely.md) | Sanitize at the source and avoid `dangerouslySetInnerHTML`. |
| [SVGs and icons](frontend/svg-and-icon-guidelines.md) | Bundle size, naming by meaning, avoiding duplicates, image vs component. |
| [Testing and logging hygiene](frontend/testing-and-logging-hygiene.md) | Select elements by data attributes; stop shipping debug logs. |

### Architecture

| Note | What it covers |
| --- | --- |
| [Monitoring a multi-service workflow pipeline](architecture/monitoring-a-workflow-pipeline-end-to-end.md) | Map every hop, choose the right monitoring mechanism, and watch an engine migration for silent failures. |
| [Detecting active users](architecture/detecting-active-users.md) | Why the front end should detect activity and the back end should record it. |
| [Unifying the ticket permission check](architecture/single-source-ticket-permission-check.md) | One source of truth for ticket access when consumers ask different questions. |
| [SaaS SSO case study](architecture/saas-sso-case-study-datadog-slack-atlassian.md) | How Datadog, Slack and Atlassian separate identity, membership and login policy. |
| [FEv1 to FEv2 migration lessons](architecture/fev1-fev2-migration-lessons.md) | Iframe embedding, who owns the base URL, endpoint constants, a shared package. |
| [Decision: zustand alongside redux](architecture/zustand-alongside-redux.md) | Adopting zustand for new modules without migrating existing redux code. |

### i18n

| Note | What it covers |
| --- | --- |
| [i18n foundation and typed keys](i18n/fev1-i18n-foundation-and-typed-keys.md) | Nested per-module locale files, compile-time key checks, and a generated key type when TypeScript hit its recursion limit. |
| [Why flat i18n keys](i18n/flat-keys-and-duplicate-strings.md) | Single-level keys, i18next-cli, and stopping AI from creating duplicate strings. |
| [i18n migration pitfalls](i18n/i18n-migration-pitfalls.md) | A global `t()` from a third-party package, `t` without hooks, TS-only key checks, AI behaviour drift. |
| [Translating notifications](i18n/notifications-translation-and-customization.md) | Backend notification translation rules, and the cost of fully custom templates. |

### Email

| Note | What it covers |
| --- | --- |
| [Working with email templates](email/email-templates-mjml-handlebars-sendgrid.md) | Email client limits, MJML, Handlebars in hosted templates, preview pitfalls, hidden coupling. |
| [Decision: piloting Amazon SES alongside SendGrid](email/decision-sendgrid-vs-ses.md) | Why the new workflow emails are the pilot, and a class-by-class migration plan. |

### CI and tooling

| Note | What it covers |
| --- | --- |
| [Speeding up CI](ci-and-tooling/speeding-up-ci.md) | Two rounds of CI changes across four repos, with timings, risks and branch-protection follow-ups. |
| [Spell checking with CSpell](ci-and-tooling/spell-checking-with-cspell.md) | `words` vs `ignoreWords`, editor vs CI, and why we eventually removed it. |
| [Feature environments](ci-and-tooling/feature-environments.md) | Spinning up a preview environment with all four services. |

### AI agents

| Note | What it covers |
| --- | --- |
| [Verification and context engineering](ai-agents/agent-verification-and-context-engineering.md) | Verification is the bottleneck; a feature map gives agents product context. |
| [Encoding a process as a Claude Code skill](ai-agents/claude-code-skill-for-repeatable-workflow-setup.md) | Turning a one-off build into a repeatable skill, and what the first run uncovered. |
| [Getting better results from Cursor](ai-agents/cursor-prompting-tips-and-debugging-case.md) | Prompting tips and a debugging case study. |

### Engineering process

| Note | What it covers |
| --- | --- |
| [Code review and git workflow](engineering-process/code-review-and-git-workflow.md) | Code owners, small stacked PRs, squash merges, merging to main first. |

### Incidents

| Note | What it covers |
| --- | --- |
| [TLS inspection vs a TLS 1.3-only CDN](incidents/tls-inspection-vs-tls13-cdn-outage.md) | Diagnosing an outage for clients behind TLS 1.2 inspection, and alerting on boot rate. |
