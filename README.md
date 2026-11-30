<p align="center">
  <img src=".github/logo.svg" alt="py-interview-deepdive" width="560">
</p>

<p align="center"><b>以项目为主的技术面试准备 · 简历体检 · 项目深挖 · STAR 故事 · 生成你讲得清的简历</b></p>

<p align="center">
  <b>简体中文</b> | <a href="README.en.md">English</a>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT"></a>
  <img src="https://img.shields.io/badge/Agent%20Skills-compatible-orange" alt="Agent Skills">
  <img src="https://img.shields.io/badge/Python-FastAPI%20%7C%20PostgreSQL%20%7C%20RAG-3776ab" alt="stack">
</p>

# py-interview-deepdive

简历上写了，面试官一追问就讲不清？这个 skill 让 AI 当你的辅导老师兼模拟面试官：**先审查你的项目和简历，逐条考察你写的点；再从"带我走一遍"开始，按三档问到你能讲清；最后整理出 STAR 故事，并生成一份只包含你讲得清的内容的简历重点。**

每道题都是：你查资料 → 合上资料用自己的话讲 → AI 原样记下原话、纠错、顺着你的思路整理成能讲出口的口述版（可出英文版）→ 追问一两句。

> 方法来自 [InterviewRecall](https://github.com/ZaughterCoding/interviewrecall)（MIT）。原版以八股为主；这一版以**项目和简历为主体**，八股题库降为"问基础"时的知识储备。

## 🔄 工作流程

```
配置 → 审查项目（archify 架构图 + 项目画像）→ 简历逐条体检 → 建题单
     → 每个项目：🧭 讲解 → ① 问基础 → ② 深挖 → STAR 故事 → 简历重点 → 间隔复习
```

| 步骤 | 做什么 | 产出 |
|---|---|---|
| 审查项目 | 画架构图（可选），对照简历和代码，区分"规格要求"和"自己的选择"，找出值得深挖的点 | `01-项目画像.md`、`架构图/` |
| 简历体检 | 每条 bullet 问一个简单问题，标成 ✅ 能讲清 / 📖 需要学习 / ✂️ 建议改写 | 写进项目画像 |
| 🧭 讲解 | "带我走一遍"：沿一条真实请求链路讲清每一步。讲不出就进入学习模式，AI 先讲、你再复述 | 每个项目一个笔记文件 |
| ① 经历出发问基础 | "你用了 JWT，服务端怎么知道是谁？" | 同上 |
| ② 深挖 | 为什么这么设计、换个做法会怎样、两个请求同时来会怎样 | 同上 |
| ③ STAR | 先教你 STAR 怎么讲，再用提问从你的项目里挖出真实故事（标注 Amazon LP） | `STAR故事库.md` |
| 简历重点 | 只写你已经讲清楚的内容，每条注明依据；没测过的数字不写 | `简历重点.md` |

## ✨ 设计原则

- **简历是面试官的提问清单**：先体检，讲不清的要么学会，要么改掉。
- **问"为什么"，不考行号**：题目会告诉你代码在哪，但面试要的是链路和理由，不是背代码。
- **一次一道题**：开场先说清节奏，之后每道题问完都停下来等你。
- **不编造**：STAR 故事里的经历和数字只来自你的回答；推理出来的结论都标"待验证"。
- **默认不跑耗时长的测试**：超过两分钟的运行先问你。
- **不改你的代码和简历**：发现的问题和建议都写进笔记，由你决定。

## 🧰 需要准备什么

| 输入 | 必需？ | 说明 |
|---|---|---|
| 简历 | 必需 | PDF、Markdown、纯文本都行 |
| 项目代码 | 强烈建议 | 本地文件夹或 GitHub 仓库地址；没有代码也能用，结论会标「未对照实现」 |
| 练到第几档 | 选填 | 默认三档都练 |
| 追问强度、目标市场、口述版语言、代码是不是自己写的 | 选填 | 不填就用默认值 |

不用提前背这张表：**第一次运行时，AI 会一次性列出来问你。**

## 📦 安装

仓库根目录就是 skill 本身。

**Claude Code**（推荐，能直接读你的项目代码、写笔记）：

```bash
git clone https://github.com/4shacklesss/py-interview-deepdive.git ~/.claude/skills/py-interview-deepdive
```

**Codex CLI**：

```bash
git clone https://github.com/4shacklesss/py-interview-deepdive.git ~/.agents/skills/py-interview-deepdive
```

**推荐同时安装 [archify](https://github.com/tt-a1i/archify)**（可选）：装了以后，审查项目时会自动画一张可交互的架构图，先看懂全局再做题。不装也能正常使用。

```bash
npx skills add tt-a1i/archify -g
```

**Claude 网页版 / App**：把仓库打成 zip，作为 skill 上传。网页版读不到你电脑上的代码，需要把关键文件上传进对话；笔记会输出成 Markdown，由你保存。

## 🚀 开始使用

建一个单独的笔记文件夹，在里面打开 Claude Code：

```
开始准备面试。简历在 ./resume.pdf，项目在 ../my-project，目标是外企，口述版要英文。
```

## 📝 生成的笔记

```
笔记/
├── 学习配置.md
├── 01-项目画像.md      # 架构图链接、核心链路、简历体检、对质点、STAR 线索
├── 00-题目大纲.md      # 按项目：讲解 → 基础 → 深挖，进度和待复习
├── 博客项目.md         # 每个项目一个文件：原话、纠错、口述版、追问
├── STAR故事库.md
├── 简历重点.md
└── 架构图/
```

## 🗂️ 文件说明

```
py-interview-deepdive/
├── SKILL.md                         # 主流程
├── references/
│   ├── config.md                    # 首次配置
│   ├── project-review.md            # 项目审查：方法、Python 信号清单、验证政策、画像格式
│   ├── star.md                      # STAR 怎么讲、怎么挖故事、Amazon LP
│   └── syllabus.md                  # 第一档的知识储备：124 道题，配官方文档链接
├── assets/
│   ├── outline-template.md          # 题目大纲
│   ├── question-template.md         # 单题笔记
│   ├── story-template.md            # STAR 故事库
│   ├── resume-points-template.md    # 简历重点
│   ├── readme-template.md           # 笔记目录说明页
│   └── examples/example-question.md # 一道完整的示范题
└── scripts/check_links.py           # 核对题库链接
```

## ❓ 常见问题

**能练算法题吗？** 不能。这套方法针对项目深挖、技术基础和行为问题，算法题需要另外准备。

**我的项目很简单，有用吗？** 有用。简单项目里一样有并发、索引、事务、认证这些面试官爱问的点。能把每个决定讲清楚，比项目多复杂更重要。

**代码是跟着教程或 AI 写的？** 正好适合。配置里说明一下，AI 会先让你自评哪些部分讲不出，从讲解和学习模式开始。

## 📄 许可证

[MIT](LICENSE)。保留原作者的版权声明。

## 🙏 致谢

- 方法和整体结构来自 [InterviewRecall](https://github.com/ZaughterCoding/interviewrecall)，作者 Haokun Zheng（MIT）。
- 架构图由 [archify](https://github.com/tt-a1i/archify)（作者 tt-a1i）生成，本项目只调用它，不包含它的代码。
- 题库资料来自各项目的官方文档；只引用链接，不附带原文。
