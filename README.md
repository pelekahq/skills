# Peleka skills for Claude

Seven skills that teach Claude how to do email marketing well in [Peleka](https://peleka.io). They work alongside the Peleka connector: the connector lets Claude read and change your Peleka account, and the skills give it Peleka's rules and good judgment. They draft and build, show you a real preview, and stop before anything is sent or switched on.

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

Connect Peleka to Claude first. The connector address is `https://api.peleka.io/api/v1/mcp`; in Peleka, open **Assistant → Connected AI** for the steps, or see the [developer docs](https://developers.peleka.io/docs/mcp). The skills only describe how to use Peleka's tools, so without the connector they have nothing to work with.

## Install

**Claude app (web, desktop and mobile):** download the zips from this repo's [releases](../../releases), then upload each one in Claude's settings under Skills. Skills need a paid plan with code execution turned on.

**Claude Code:** copy the skill folders into `~/.claude/skills/` (every project) or `.claude/skills/` in one project:

```bash
git clone https://github.com/pelekahq/skills.git
cp -R skills/peleka-* ~/.claude/skills/
```

Skills added in the Claude app don't carry over to Claude Code or the API; add them in each place you use Claude.

## Building the zips yourself

```bash
python3 scripts/check.py --zip
# checks every skill, then writes the zips to dist/
```

## Contributing

Corrections are welcome, especially when Peleka changes and a skill falls behind. Open an issue or a pull request.

- Facts must match Peleka's product and the [help center](https://help.peleka.io).
- Keep each `SKILL.md` short; detail goes in a file next to it, linked from `SKILL.md` (one level deep).
- Tool names are written `Peleka:peleka_<tool>`.
- Say "broadcast" and "automation"; use "nonprofits" in examples. `scripts/check.py` checks these.
- Run `python3 scripts/check.py` before opening a pull request.

## License

[MIT](LICENSE)
