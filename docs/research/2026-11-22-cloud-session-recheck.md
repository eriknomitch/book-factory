# Cloud session re-check: the OpenRouter plugin, the key, and Git LFS

Checked: 2026-11-22. Method: commands run in a fresh cloud session on the `book-factory` environment, the first one started after the setup script was saved. Facts marked "read" come from the documentation listed under Sources. Everything else is what the commands printed. No image was requested.

This note supersedes the [build environment note](2026-11-22-build-environment.md) of the same day on three points: the OpenRouter key variable, the setup script, and Git LFS. The rest of that note stands.

## The OpenRouter plugin for Claude Code

`.claude/settings.json` turns on `openrouter@openrouter`. That is the plugin `openrouter` from the marketplace `openrouter`, which is the GitHub repository `OpenRouterTeam/skills`. Read at commit `a110aad` of 2026-11-11.

| | |
|---|---|
| Contents | 18 skills under `skills/`. No hooks, no MCP server, no agents. |
| License | The repository has no license file |
| Scripts | TypeScript, run with `npx tsx` after `npm install` in the skill's `scripts` folder |
| Key | Scripts that need a key read `OPENROUTER_API_KEY` and exit if it is empty |
| Network | Scripts call the API with Node's built-in `fetch` |

Loading in a cloud session:

- Read: a cloud session does not install the plugins a repository turns on under `enabledPlugins`, and does not add the marketplaces it lists under `extraKnownMarketplaces`.
- Observed: at the start of the session, `claude plugin list` showed two plugins synced from the owner's claude.ai account and nothing else. The only marketplace was the built-in Anthropic directory.
- Read: `claude plugin install` can be run from a shell, for example in a setup script. A plugin installed while a session is open loads at the next start, or after `/reload-plugins`.
- Observed: `claude plugin install openrouter --marketplace OpenRouterTeam/skills` succeeded with Claude Code 2.1.330. It cloned the marketplace over HTTPS and installed version 1.0.0 at user scope. Run a second time, it reported the plugin as already installed and exited 0.
- The environment's setup script has run that command since 2026-11-22.

Skills that bear on this repository:

| Skill | What it does | Needs |
|---|---|---|
| `openrouter-images` | `discover.ts` lists image models and their parameters. `generate.ts` and `edit.ts` request images. | A key, except for `discover.ts` |
| `openrouter-models` | Lists, searches, and compares models and prices. Resolves an informal model name to an id. | A key for provider performance only |
| `openrouter-benchmarks` | Model rankings from Artificial Analysis and Design Arena. Design Arena has an `image` category. | A key |
| `openrouter-generations` | Cost and routing of one past request, by generation id | A key, and the id |
| `openrouter-analytics` | Spend and usage over time | A management key. A regular key gets HTTP 403, according to the skill. |

The other 13 cover the TypeScript SDK, agent scaffolds, sign-in, speech, video, decision models, two helpers for the analytics skill, and OpenRouter's own coding agent.

The plugin's image scripts compared with `factory/art.py`:

| | `generate.ts`, `edit.ts` | `factory/art.py` |
|---|---|---|
| Default model | `google/gemini-3.1-flash-image-preview` | The model in the book's `book.yaml` |
| Reference images | None for `generate.ts`. One for `edit.ts`, sent at full size. | Any number the model allows, downscaled to 1536 px |
| Style and layout text | Not added | Added to every page prompt |
| Budget | No limit | Stops at `art.budget_usd` |
| Spend record | Cost printed to the terminal | Appended to `art/spend.csv` |
| HTTP 402 while other requests are in flight | Exits | Waits and retries |

## What image models accept

`GET https://openrouter.ai/api/v1/images/models/<author>/<slug>/endpoints` needs no key. It returns, for each provider of a model, the parameters accepted and the price lines. Results on 2026-11-22:

| Model | Resolution | Quality | References | Images per request | Output price |
|---|---|---|---|---|---|
| `google/gemini-nano-banana-2.1` | 1K, 2K, 4K | Not accepted | Up to 14 | 1 | US$0.00003 per token |
| `google/gemini-3-pro-image` | 1K, 2K, 4K | Not accepted | Up to 14 | 1 | US$0.00012 per token |
| `openai/gpt-image-2.6-sunburst` | Not accepted | auto, low, medium, high, xhigh, max | Up to 16 | 1 to 10 | US$0.00003 per token |
| `black-forest-labs/flux-3-image` | 768, 1K, 1.5K, 2K, 4K | Not accepted | Up to 10 | 1 | US$0.048 at 1K, US$0.10 at 2K, US$0.607 at 4K |

- All four accept `1:1` as the aspect ratio.
- A model id that does not exist returns HTTP 404.
- Since 2026-11-22 `factory/art.py` reads this before it builds a request. For the four models above, the request it builds is the same as the one the earlier code built. This was compared in code, without sending the request.

## The OpenRouter key

- The build environment note says the key is never visible inside the container. In this session the `OPENROUTER_API_KEY` variable held a value 73 characters long that began with the prefix of a real key. The value was not printed.
- A request to `https://openrouter.ai/api/v1/key` with the header `Authorization: Bearer proxy-injected` succeeded. The proxy replaces the header, so code does not need the real key.
- That endpoint reported US$1.63 used on this key, a key limit of US$250, and that it is not a management key.
- `https://openrouter.ai/api/v1/credits` reported US$15.00 of credit bought and US$1.86 used on the account.
- On 2026-11-22 the variable on the environment was set to the placeholder `proxy-injected`. Variables reach sessions started after the change.

## The setup script and Git LFS

- The Python packages and EPUBCheck were present at the start of the session.
- All 7 files tracked in Git LFS were pointer files, a few lines of text each. The setup script's `git lfs pull` had not fetched them.
- `git lfs pull` in the session failed with "Git credentials for https://github.com/eriknomitch/book-factory not found".
- The clone's `.git/config` held `lfs.https://github.com/eriknomitch/book-factory.git/info/lfs.access basic`.
- With that setting removed, a plain `git lfs pull` fetched all 7 files, 130 MB.
- With the setting put back and one object deleted, the pull failed again. The setting is what blocks the pull.
- The build then gave the pilot's result: 52 checks passed, and 2 failed for page count.
- Since 2026-11-22 the setup script removes the setting when its pull fails. Run by hand against the failing state, it left the clone so that the next `git lfs pull` succeeded.

## Not verified

- Whether a plugin installed by the setup script is loaded when a cloud session starts. The documentation does not say. Check `claude plugin list` at the start of the next fresh session.
- The plugin's scripts were not run. The container's proxy notes say Node's built-in `fetch` does not read `HTTPS_PROXY` and needs `NODE_USE_ENV_PROXY=1` on Node 22.21 or later. The container has Node 22.23.5.
- What wrote the `access basic` setting, why the pull fails while the container is built, and whether it will fail again. The revised setup script has not run in a fresh container.
- No image was requested after `factory/art.py` was changed.
- Where the difference between the account's usage (US$1.86) and this key's usage (US$1.63) comes from.
- Whether image responses carry a generation id that `openrouter-generations` could look up.

## Sources

- OpenRouter skills: [repository](https://github.com/OpenRouterTeam/skills)
- OpenRouter: [image models](https://openrouter.ai/api/v1/images/models), [image generation](https://openrouter.ai/docs/guides/overview/multimodal/image-generation)
- Claude Code: [cloud environments](https://code.claude.com/docs/en/cloud-environments), [plugin loading](https://code.claude.com/docs/en/plugins/loading), [installing plugins](https://code.claude.com/docs/en/plugins/install), [settings](https://code.claude.com/docs/en/settings)
