# Peleka skills for Claude and other AI tools

Seven skills that teach your AI tool how to do email marketing well in [Peleka](https://peleka.io). They work alongside the Peleka connector: the connector lets the AI read and change your Peleka account, and the skills give it Peleka's rules and good judgment. They draft and build, show you a real preview, and stop before anything is sent or switched on.

| Skill | What it covers |
|---|---|
| `peleka-email-writing` | Writing and building broadcasts on brand, from templates and sections or plain, with real links and a true preview |
| `peleka-results-analysis` | Reading results honestly: counts first, small samples called out, no invented numbers |
| `peleka-deliverability` | Domains, DNS, warmup, bounces, complaints, paused sends |
| `peleka-automation-design` | Lifecycle maps per business type, overlap checks, building switched off |
| `peleka-list-care` | Statuses, consent, tags and segments, quiet contacts, privacy requests |
| `peleka-migration` | Moving from Mailchimp and other platforms, and importing contact files, without losing consent or opt-outs |
| `peleka-replies-setup` | Building Knowledge and answering replies only when Knowledge covers them |

## Before you start

Connect Peleka to your AI tool first. The connector address is `https://api.peleka.io/api/v1/mcp`; add it wherever your tool lets you add an MCP server (in Claude and ChatGPT, under connectors). In Peleka, open **Assistant → Connected AI** for the steps, or see the [developer docs](https://developers.peleka.io/docs/mcp). The skills only describe how to use Peleka's tools, so without the connector they have nothing to work with.

## Install

The skills use the open [Agent Skills](https://agentskills.io) format: a folder per skill with a `SKILL.md` inside, which many AI tools read. We test them in Claude and Claude Code; the other tools below follow the same format but we haven't tested each one yet. If something doesn't work in your tool, [open an issue](../../issues).

### Claude app (web, desktop and mobile)

Download the zips from this repo's [releases](../../releases), then upload each one in Claude's settings under Skills. Skills need a paid plan with code execution turned on. Skills added here don't carry over to Claude Code or the API.

### Any coding tool, with one command

The [`skills`](https://skills.sh) installer finds the AI tools on your computer and puts the skills where each one looks:

```bash
npx skills add pelekahq/skills          # this project only
npx skills add pelekahq/skills -g       # every project
npx skills add pelekahq/skills -g -a codex -a cursor   # only the tools you name
```

Tool names for `-a` include `claude-code`, `codex`, `github-copilot`, `gemini-cli`, `cursor`, `windsurf`, `opencode` and `antigravity`. Update later with `npx skills update`.

### By hand

Copy the folders inside `skills/` into the folder your tool reads:

| Tool | Every project | One project |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| OpenAI Codex | `~/.codex/skills/` | `.agents/skills/` |
| GitHub Copilot | `~/.copilot/skills/` | `.agents/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.agents/skills/` |
| Windsurf | `~/.codeium/windsurf/skills/` | `.windsurf/skills/` |
| OpenCode | `~/.config/opencode/skills/` | `.agents/skills/` |
| Antigravity | `~/.gemini/antigravity/skills/` | `.agents/skills/` |

For example, for Claude Code:

```bash
git clone https://github.com/pelekahq/skills.git
cp -R skills/skills/peleka-* ~/.claude/skills/
```

These folders come from the `skills` installer's list and can change as tools update; your tool's own documentation has the final word.

### ChatGPT

We haven't confirmed how ChatGPT adds skills yet. You can still connect Peleka to ChatGPT as a connector and use it without the skills.

## Building the zips yourself

```bash
python3 scripts/check.py --zip
# checks every skill, then writes the zips to dist/
```

## Contributing

Corrections are welcome, especially when Peleka changes and a skill falls behind. Open an issue or a pull request.

- Facts must match Peleka's product and the [help center](https://help.peleka.io).
- Each skill is a folder in `skills/`. Keep each `SKILL.md` short; detail goes in a file next to it, linked from `SKILL.md` (one level deep).
- Tool names are written plainly, `peleka_<tool>`, so every AI tool can match them to the connector's tools.
- Say "broadcast" and "automation"; use "nonprofits" in examples. `scripts/check.py` checks these.
- Run `python3 scripts/check.py` before opening a pull request.

## License

[MIT](LICENSE)
