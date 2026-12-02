![killDesgin · Web design and review workflow for Codex](assets/banner.png)

[简体中文](README.md)

# killDesgin

**Take a web design from visual direction to evidence-backed review.**

killDesgin is a project-scoped Codex skill. It chooses a design approach around the user's primary task, defines observable acceptance criteria, and uses browser interactions, screenshots, and scoring to decide what to improve. Use it for a new build, a redesign, a focused polish pass, or a review.

- **Design around the task.** A marketing site, product workspace, and admin console can use different approaches while sharing one brand and component system.
- **Resolve conflicts with evidence.** Honor project constraints and use reproducible user flows to choose among competing ideas about conversion, density, motion, or performance.
- **Retest under the same conditions.** Record the route, viewport, and state, address the blockers, then recapture the affected views.

## Get started

**Try it in its own workspace.** Clone this repository and open `killDesgin` in Codex. The skill is already present.

```sh
git clone https://github.com/wuwangzhang1216/killDesgin.git
cd killDesgin
```

**Install in an existing project.** Run the following from the target project root with macOS, Linux, or Git Bash. It copies the full skill into `.agents/skills/`. If a copy is already installed, compare the files before upgrading.

```sh
(
  skill_path=.agents/skills/killdesgin
  if [ -e "$skill_path" ] || [ -L "$skill_path" ]; then
    printf 'Install skipped. %s already exists.\n' "$skill_path" >&2
    exit 1
  fi

  skill_source="$(mktemp -d)" || exit 1
  trap 'rm -rf -- "$skill_source"' EXIT
  git clone --depth 1 https://github.com/wuwangzhang1216/killDesgin.git "$skill_source/killDesgin" &&
    mkdir -p .agents/skills &&
    cp -R "$skill_source/killDesgin/.agents/skills/killdesgin" "$skill_path"
)
```

Start a Codex session in the target folder and invoke the skill with `$killdesgin`. See OpenAI's guidance on [repository-local skills](https://developers.openai.com/blog/skills-agents-sdk) and [explicit invocation](https://developers.openai.com/blog/eval-skills).

| Task | Example prompt |
| --- | --- |
| Build | Use `$killdesgin` to design an industrial camera site. Show what the camera can capture with real sample images and make booking a demo the primary action. |
| Polish | Use `$killdesgin` to improve order states and the narrow-screen layout of this trading terminal. Keep the approved design tokens and provide before-and-after screenshots. |
| Review | Use `$killdesgin` to review this AI agent's approval flow on mobile and with the keyboard. Return evidence and prioritized findings only. |

## Design routes

| Project type | Optional capabilities | Example acceptance checks |
| --- | --- | --- |
| Apple-inspired product site | Taste · Impeccable · Emil | Product clarity above the fold, authentic imagery, mobile crops |
| Linear-inspired SaaS | Frontend Design · Emil · Impeccable | Scannable rows, shortcuts, feedback and recovery |
| Stripe-inspired business site | Taste · Hallmark · Impeccable | Value proposition, plan comparison, conversion path |
| Enterprise admin | UI/UX Pro Max · Vercel | Permissions, table density, filters and error states |
| Trading and data platform | UI/UX Pro Max · Emil · Vercel | Numeric precision, data freshness, focus during updates |
| AI agent product | Taste · Emil · Impeccable | Progress, human approval, cancellation and recovery |
| Creative brand site | Hallmark · Impeccable · Emil | Presenting the work, navigation, touch and reduced motion |

The skill uses relevant capabilities when available locally and applies its built-in guidance for the rest. Apple, Linear, and Stripe are references for storytelling, hierarchy, or interaction. The project supplies its own brand. See the [routing guide](.agents/skills/killdesgin/references/routing.md) for capability roles, sources, and fallbacks.

## Review with browser evidence

A full browser review requires a running preview and browser tooling. Review representative desktop and narrow viewports, along with states such as default, open, loading, error, or complete when relevant. A finding points to a screenshot or reproduction steps and explains the impact. For example, key amounts should stay visible on a narrow trading terminal, and a keyboard user should be able to approve an agent run and get clear feedback.

The reviewer scores hierarchy, layout, typography, visual identity, responsiveness, interaction and states, and accessibility from screenshots and interaction records. A Python 3 script validates the report and its screenshot references, then applies the weights. By default, passing requires **≥ 85/100**, **≥ 3/4** in every dimension, and zero unresolved blockers. An evidence gap yields `unrated`.

```sh
python3 .agents/skills/killdesgin/scripts/score_review.py /path/to/review.json
```

See the [visual review guide](.agents/skills/killdesgin/references/visual-review.md) for report fields, weights, and iteration steps.

## Contribute

Share a reproducible case in [Issues](https://github.com/wuwangzhang1216/killDesgin/issues). The original task, selected route, viewport, and observed outcome help pinpoint improvements to the routing and review rules.

Released under the [MIT License](LICENSE).
