# Unifying the ticket permission check into one source of truth

Automation and Inbox apply the same permission check to a ticket, yet no single place answers the question "does this user have access to this ticket/feedback?". This proposal adds one in the backend.

## Proposal

A unified ticket permission check was added to the main backend, spread across three pieces: the permission definitions, the ticket access logic, and a unit test file. The goal is for every feature to call the same check so the logic cannot drift between modules.

## Discussion

A teammate argued that the three consumers ask different questions, so a single function does not fit directly:

| Consumer | Question |
| --- | --- |
| Inbox list | One user: which tickets can they see? |
| Inbox thread | One user and one ticket: can they read or edit? |
| Automation | One ticket and N users: what permission level does each have? |

Adopting the new check in Inbox would also need many changes.

## Outcome

Both points were accepted:

- Do not migrate Inbox immediately. Do it when a permission change has to land in both Automation and Inbox anyway (for example, adding case permissions to a role). That avoids implementing twice and lets everything be retested together.
- The real aim is a single source of truth for "does this user have access to this ticket/feedback". The way to get there is to extract the common permission logic into shared functions and let each module add its own checks on top.

---

Sources: 2026-10-15, Slack #engineering_general.
