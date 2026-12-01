# Speeding up CI across four repos: two rounds, timings and risks

Slow CI slows development and hot-fix releases. Two rounds of changes, each reviewed by two independent AI reviewers with all checks green, cut PR wait times across the web frontends and the legacy backend.

## Round 1 (October 2026)

| Repo | Change | Before | After | Risk |
| --- | --- | --- | --- | --- |
| FEv1 | Jobs no longer wait for `install`; lighter Cypress compile | Cypress tests 15-20 min; job 17-22 min; PR wait ~13.5 min | Tests 7-8 min; job ~9.5 min; PR wait ~9.5 min | None for the app; only CI and test config |
| FEv2 | Merchant Portal unit tests run in 2 shards; date library imported by subpath | Test step 11-18 min; job 11-13.5 min | ~5 min per shard; job 8.5-9 min. The import change alone made the suite ~25% faster | Low; only imports change, tests, type-check and prod builds pass |
| BEv1 | The swc and ts-jest suites run in parallel, more caching | PR wait median -1.5 to -2 min; p90 24 -> 17 min | ts-jest now runs alongside swc (~7 min) instead of after it | None for the app; the same tests run as on master |
| BEv1 | Format and lint check only changed files, falling back to the whole repo when a config could affect every file | Build and Lint 10-14 min | ~4.5 min where `tsc` comes from cache; frees ~7 CPU-minutes per PR on shared runners | Low; master pushes still check everything, and a broken file was shown to fail |

## Round 2: four small PRs

These change only CI and tests, nothing in the product.

| Repo | Change | Effect | Risk |
| --- | --- | --- | --- |
| FEv2 | A heavy test group runs in its own job | PR checks ~8 min instead of 13 | Very low; CI config only |
| FEv2 | Tests stop loading a large date library they do not need | Each test shard roughly 2x faster | Low; test config only. A future library upgrade could silently undo the speed-up, though tests would still pass |
| BEv1 | Fixed a flaky permissions test that forced reruns of the ~12 min test job | Fewer reruns; the test now uses smaller sample data | Low; tests only |
| BEv1 | The Lambda test job reuses the cached build instead of rebuilding | ~11.5 -> ~5.5 min | Low to medium; CI only, falls back to a full install if the cache is missing |

## Follow-up: branch protection must match the new jobs

Faster CI is only useful if merges are actually gated by it.

- **Make lint required on FEv2's main branch** with a ruleset. The required check names must match exactly what CI reports (including any emoji in the job names), or every PR stays stuck on "Expected - Waiting for status to be reported".
- **Make unit tests and type-check required too.** Main had stayed red on unit tests for seven consecutive pushes and nothing blocked the merges.
- **When tests are sharded, require the aggregate job** ("Unit tests") instead of the individual shard checks, so the ruleset does not depend on the shard count. Update the ruleset through the GitHub API and verify with the branch rules endpoint.

## Lessons

- Remove unnecessary job dependencies before optimizing tests: `install` gating unrelated jobs cost minutes on every PR.
- Shard long test suites, and add an aggregate check so protection rules stay stable.
- Check only what changed on PRs, but keep the full check on the default branch.
- Cache builds across jobs and keep a safe fallback when the cache misses.
- Fix flaky tests: each rerun of a 12-minute job costs more than the fix.
- Treat required-check names as an interface. Renaming a job silently blocks merges.

Sources: Slack #engineering_general (2026-10-21 and 2026-10-29), plus branch-protection requests dated 2026-09-30, 2026-10-21 and 2026-10-22.
