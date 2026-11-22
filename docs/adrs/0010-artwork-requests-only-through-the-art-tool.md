# 0010. Artwork requests only through the art tool

- Status: Accepted
- Date: 2026-11-22
- Decided by: the owner, on an agent's proposal
- Depends on: [0007](0007-generated-artwork-through-an-image-api.md)

## Context

The owner turned on the OpenRouter plugin for Claude Code in this repository. The plugin has a skill that generates and edits images, and it offers itself whenever an agent is asked for an illustration. So there are now two ways for an agent to request an image from the same account.

`factory/art.py` adds the book's style text and reference images to every request, logs the cost, and stops at the book's budget. The plugin's scripts do none of this. The two are compared in the [re-check note](../research/2026-11-22-cloud-session-recheck.md).

Spending past a book's budget is one of the things an agent must stop and ask about ([0006](0006-agents-decide-under-delegation.md)). That rule only holds if every request is counted.

## Decision

Every image for a book is requested through `factory/art.py`. The OpenRouter plugin is used to look things up, not to make or edit artwork.

- Lookups the plugin is for: model ids, prices, parameters, and rankings, mainly when the image models are compared again.
- `factory/art.py` asks OpenRouter what a model accepts and builds each request from the answer. `python3 -m factory.art model <model>` prints it, so the common lookup does not need the plugin.
- In cloud sessions the plugin is installed by the environment's setup script. The entry in `.claude/settings.json` stays for people who work on their own machine.
- The real key is held only as a network secret on the cloud environment. The `OPENROUTER_API_KEY` variable there holds a placeholder, which is enough for the plugin's scripts and for `factory/art.py`.

## Alternatives considered

| Alternative | Why not |
|---|---|
| Replace `factory/art.py` with the plugin's image scripts | They have no budget, no spend ledger, no retry, and take at most one reference image |
| Turn the plugin off | Its model and ranking lookups are useful when models are re-checked, and the owner chose to have it |
| Copy the useful skills into `.claude/skills/` | The plugin's repository has no license file, and a copy would not follow its updates |
| Rely on the entry in `.claude/settings.json` | Cloud sessions do not load plugins from a repository's settings |

## Consequences

- The spend ledger and the budget stay complete, as long as agents follow the rule. Nothing enforces it: the plugin's scripts would work if run.
- Every session loads 18 skill descriptions, most of them unrelated to books.
- The setup script depends on one more outside repository. It warns and carries on if the install fails.
- `factory/art.py` makes one extra request per run, to a public endpoint, before the paid ones.

## Verification

Run on 2026-11-22: the install command succeeded in a cloud session, and the requests `factory/art.py` builds for four models matched what the earlier code built. Not run: a fresh session started from the new setup script, and an image request after the change. Both are listed in the re-check note.
