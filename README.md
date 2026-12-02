![killDesgin · 面向 Codex 的 Web 设计与审查工作流](assets/banner.png)

[English](README.en.md)

# killDesgin

**把 Web 设计从视觉方向推进到浏览器验收。**

killDesgin 是一个项目级 Codex Skill。它根据页面的首要用户任务选择设计方法，明确视觉方向和验收条件，再用实际交互、截图和评分决定下一轮要改什么。可用于新建、改版、局部打磨和只审查。

- **按任务做设计决策。** 同一个产品的营销页、工作台与管理后台可采用不同方法，并共享品牌与基础组件。
- **用证据解决分歧。** 转化入口、信息密度、动效与性能发生冲突时，依据项目约束和可复现的用户路径取舍。
- **用同样的条件复测。** 记录路由、视口和交互状态，优先修复阻断，再复拍受影响的页面。

## 开始使用

**在独立工作区试用。** 克隆后用 Codex 打开 `killDesgin` 目录，Skill 已随仓库提供。

```sh
git clone https://github.com/wuwangzhang1216/killDesgin.git
cd killDesgin
```

**首次接入现有项目。** 在目标项目根目录运行以下命令，将完整 Skill 放到项目的 `.agents/skills/` 下。命令适用于 macOS、Linux 和 Git Bash。已有同名 Skill 时，请先对比文件再升级。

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

在目标目录开启 Codex 会话，用 `$killdesgin` 开始任务。项目级目录和调用方式也可参见 [OpenAI 的项目内 Skill 示例](https://developers.openai.com/blog/skills-agents-sdk)与 [显式调用指南](https://developers.openai.com/blog/eval-skills)。

| 场景 | 可以这样写 |
| --- | --- |
| 新建 | 用 `$killdesgin` 做一款工业相机的产品官网，用真实样张说明成像能力，把预约演示设为主行动。 |
| 打磨 | 用 `$killdesgin` 优化现有交易终端的订单状态和窄屏布局，保留已批准的设计令牌，提供前后截图。 |
| 审查 | 用 `$killdesgin` 审查 AI Agent 的运行审批流程，检查手机和键盘操作，只交付证据和问题优先级。 |

## 选择设计路线

| 主要场景 | 可组合的能力 | 示例验收重点 |
| --- | --- | --- |
| Apple 风格产品官网 | Taste · Impeccable · Emil | 首屏用途、真实产品素材、移动端裁切 |
| Linear 风格 SaaS | Frontend Design · Emil · Impeccable | 数据行扫读、快捷操作、反馈与恢复 |
| Stripe 风格商业官网 | Taste · Hallmark · Impeccable | 价值主张、方案比较、转化路径 |
| 企业级管理后台 | UI/UX Pro Max · Vercel | 权限、表格密度、筛选和异常状态 |
| 金融交易及数据平台 | UI/UX Pro Max · Emil · Vercel | 数字精度、数据时效、操作中焦点 |
| 高端 AI Agent 产品 | Taste · Emil · Impeccable | 进度、人工审批、取消与失败恢复 |
| 创意品牌展示网站 | Hallmark · Impeccable · Emil | 作品呈现、导航、触屏与低动态模式 |

表中的外部能力会按任务与本地可用性选用。缺少某项时，Skill 会采用内置方法完成对应工作。Apple、Linear 和 Stripe 提供的是叙事、层级或交互参考，页面沿用项目自身的品牌表达。各能力的来源、分工和回退方法见 [项目路由指南](.agents/skills/killdesgin/references/routing.md)。

## 用浏览器证据验收

完整的浏览器验收需要可运行的项目预览和浏览器工具。审查覆盖代表性的桌面与窄屏视口，以及任务相关的默认、打开、加载、失败或完成状态。每条发现指向截图或复现步骤，说明实际影响。例如，交易终端在窄屏仍需显示关键金额，AI Agent 审批须能用键盘完成并提供清晰反馈。

评审者基于截图和交互记录，对信息层级、布局、排版、视觉表达、响应式、交互与状态、无障碍七项逐一评分。Python 3 脚本校验报告结构和截图引用，并计算加权结果。默认通过条件为总分 **≥ 85/100**、每项 **≥ 3/4**、无未解决的阻断。证据不足时记录为 `unrated`。

```sh
python3 .agents/skills/killdesgin/scripts/score_review.py /path/to/review.json
```

报告字段、权重和迭代步骤见 [截图审查与视觉验收](.agents/skills/killdesgin/references/visual-review.md)。

## 参与改进

欢迎在 [Issues](https://github.com/wuwangzhang1216/killDesgin/issues) 分享复现案例。可附原始任务、选中的设计路线、视口和实际结果，帮助定位路由或审查规则的问题。

本项目采用 [MIT 许可证](LICENSE)。
