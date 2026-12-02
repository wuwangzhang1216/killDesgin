![killDesgin · 面向 Codex 的 Web 设计与审查工作流 / Web design and review workflow for Codex](assets/banner-bilingual.png)

[独立英文版 / English-only README](README.en.md)

# killDesgin

**把 Web 设计从视觉方向推进到浏览器验收。**<br>
**Take web design from visual direction to evidence-backed review.**

killDesgin 是一个项目级 Codex Skill。它根据页面的首要用户任务选择设计方法，明确视觉方向和验收条件，再用实际交互、截图和评分决定下一轮改进。适用于新建、改版、局部打磨和只审查。

killDesgin is a project-scoped Codex skill. It chooses a design approach around the user's primary task, defines visual direction and acceptance criteria, then uses browser interactions, screenshots, and scoring to guide the next iteration. Use it for new builds, redesigns, focused polish, or review.

- **按任务做设计 / Design around the task.** 营销页、工作台和管理后台可各选路线，共享品牌与基础组件。<br>
  A marketing site, product workspace, and admin console can follow different routes while sharing a brand and component system.
- **用证据做取舍 / Use evidence to make trade-offs.** 转化入口、信息密度、动效与性能发生冲突时，依据项目约束和可复现的用户路径决定。<br>
  Resolve trade-offs among conversion, density, motion, and performance using project constraints and reproducible user flows.
- **按同样的条件复测 / Retest under the same conditions.** 记录路由、视口和状态，修复阻断后复拍。<br>
  Record the route, viewport, and state, then address blockers and recapture the affected views.

## 开始使用 / Get started

### 在独立工作区试用 / Try it in its own workspace

克隆后用 Codex 打开 `killDesgin` 目录，Skill 已随仓库提供。<br>
Clone this repository and open `killDesgin` in Codex. The skill is already present.

```sh
git clone https://github.com/wuwangzhang1216/killDesgin.git
cd killDesgin
```

### 首次接入现有项目 / Install in an existing project

在目标项目根目录运行以下命令，将完整 Skill 复制到 `.agents/skills/`。支持 macOS、Linux 和 Git Bash。已有同名 Skill 时，请先对比文件再升级。

From the target project root, run the following with macOS, Linux, or Git Bash to copy the full skill into `.agents/skills/`. If a copy is already installed, compare the files before upgrading.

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

在目标目录开启 Codex 会话，用 `$killdesgin` 开始任务。<br>
Start a Codex session in the target directory and invoke the skill with `$killdesgin`. [项目级 Skill / Repository-local skills](https://developers.openai.com/blog/skills-agents-sdk) · [显式调用 / Explicit invocation](https://developers.openai.com/blog/eval-skills)

### 调用示例 / Example prompts

- **新建 / Build**<br>
  用 `$killdesgin` 做一款工业相机的产品官网，用真实样张说明成像能力，突出预约演示。<br>
  Use `$killdesgin` to design an industrial camera site. Show real sample images and make booking a demo the primary action.
- **打磨 / Polish**<br>
  用 `$killdesgin` 优化现有交易终端的订单状态和窄屏布局，保留已批准的设计令牌，提供前后截图。<br>
  Use `$killdesgin` to improve the trading terminal's order states and narrow-screen layout. Keep the approved design tokens and provide before-and-after screenshots.
- **审查 / Review**<br>
  用 `$killdesgin` 审查 AI Agent 的运行审批流程，检查手机和键盘操作，只交付证据和问题优先级。<br>
  Use `$killdesgin` to review this AI agent's approval flow on mobile and with the keyboard. Return evidence and prioritized findings only.

## 选择设计路线 / Design routes

| 场景 / Project type | 能力与验收重点 / Capabilities and checks |
| --- | --- |
| Apple 风格产品官网<br>Apple-inspired product site | **Taste · Impeccable · Emil**<br>首屏用途、真实产品素材、移动端裁切<br>Product clarity above the fold, authentic imagery, mobile crops |
| Linear 风格 SaaS<br>Linear-inspired SaaS | **Frontend Design · Emil · Impeccable**<br>数据行扫读、快捷操作、反馈与恢复<br>Scannable rows, shortcuts, feedback and recovery |
| Stripe 风格商业官网<br>Stripe-inspired business site | **Taste · Hallmark · Impeccable**<br>价值主张、方案比较、转化路径<br>Value proposition, plan comparison, conversion path |
| 企业级管理后台<br>Enterprise admin | **UI/UX Pro Max · Vercel**<br>权限、表格密度、筛选和异常状态<br>Permissions, table density, filters and error states |
| 金融交易及数据平台<br>Trading and data platform | **UI/UX Pro Max · Emil · Vercel**<br>数字精度、数据时效、操作中焦点<br>Numeric precision, data freshness, focus during updates |
| 高端 AI Agent 产品<br>AI agent product | **Taste · Emil · Impeccable**<br>进度、人工审批、取消与失败恢复<br>Progress, human approval, cancellation and recovery |
| 创意品牌展示网站<br>Creative brand site | **Hallmark · Impeccable · Emil**<br>作品呈现、导航、触屏与低动态模式<br>Presentation, navigation, touch and reduced motion |

Skill 按任务选用本地能力，缺少某项时采用内置方法。Apple、Linear 和 Stripe 提供叙事、层级或交互参考，页面采用项目自身的品牌表达。

The skill uses relevant local capabilities and applies its built-in guidance for the rest. Apple, Linear, and Stripe inform storytelling, hierarchy, or interaction. The project supplies its own brand. [项目路由指南 / Routing guide](.agents/skills/killdesgin/references/routing.md)

## 用浏览器证据验收 / Review with browser evidence

完整的浏览器验收需要可运行的项目预览和浏览器工具。审查代表性的桌面与窄屏视口，以及相关的默认、打开、加载、失败或完成状态。每条发现都附截图或复现步骤，并说明实际影响。

A full browser review requires a running preview and browser tooling. Review representative desktop and narrow viewports and relevant states such as default, open, loading, error, or complete. Each finding references a screenshot or reproduction steps and explains its impact.

例如，检查窄屏交易终端是否显示关键金额，以及键盘能否完成 AI Agent 审批并收到明确反馈。<br>
For example, check that key amounts stay visible on a narrow trading terminal and that keyboard users can approve agent runs and get clear feedback.

评审者依据截图和交互记录，对信息层级、布局、排版、视觉表达、响应式、交互与状态、无障碍七项评分。Python 3 脚本校验报告结构和截图引用，并计算加权结果。

The reviewer scores hierarchy, layout, typography, visual identity, responsiveness, interaction and states, and accessibility from screenshots and interaction records. The Python 3 script validates report structure and screenshot references, then calculates the weighted score.

### 默认通过条件 / Default pass criteria

- **总分 / Overall score** ≥ 85/100
- **每项 / Each criterion** ≥ 3/4
- **阻断 / Blockers** 无未解决的阻断 / Zero unresolved blockers

证据不足时标记为 `unrated`。<br>
Mark reviews with insufficient evidence as `unrated`.

```sh
python3 .agents/skills/killdesgin/scripts/score_review.py /path/to/review.json
```

[报告字段、权重和迭代步骤 / Report fields, weights, and iteration](.agents/skills/killdesgin/references/visual-review.md)

## 参与改进 / Contribute

欢迎分享复现案例，附上原始任务、设计路线、视口和实际结果。<br>
Share a reproducible case with the original task, design route, viewport, and observed outcome. [问题反馈 / Issues](https://github.com/wuwangzhang1216/killDesgin/issues)

[MIT 许可证 / MIT License](LICENSE)
