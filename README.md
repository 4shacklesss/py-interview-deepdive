<p align="center">
  <img src=".github/logo.svg" alt="py-interview-deepdive" width="560">
</p>

<p align="center"><b>Python 后端 + AI 应用面试复习 · 官方文档为资料 · 按你的简历和代码出题</b></p>

<p align="center">
  <b>简体中文</b> | <a href="README.en.md">English</a>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT"></a>
  <img src="https://img.shields.io/badge/Agent%20Skills-compatible-orange" alt="Agent Skills">
  <img src="https://img.shields.io/badge/Python-FastAPI%20%7C%20PostgreSQL%20%7C%20RAG-3776ab" alt="stack">
</p>

# py-interview-deepdive

看懂了，合上资料还是讲不出来？这个 skill 让 AI 当你的辅导老师兼模拟面试官：**先审查你的简历和项目代码，再出落到你自己代码文件和行号上的题；你查资料、合上资料口述，AI 原样记下原话，指出错在哪，再顺着你的思路整理成一份能讲出口的答案（可以出英文版）。**

> 方法来自 [InterviewRecall](https://github.com/ZaughterCoding/interviewrecall)（Java + JavaGuide 版，MIT 许可）。这里把它改成了 Python 技术栈，并加了讲解题、英文口述版等功能，见下文「和原版的区别」。

## 🆚 它和"让 AI 出几道八股题"有什么不同

| | 普通的 AI 出题 | py-interview-deepdive |
|---|---|---|
| 题从哪来 | 随机，或者按热门题 | 一份**标准题库**：核心 9 个模块 94 题，可选 5 个模块 30 题。每题都配官方文档链接 |
| 先学什么 | 自己决定 | 先**审查你的简历和项目代码**，项目链路上的题排在最前面 |
| 题目长什么样 | 通用题干 | 结合你项目里真实的文件、函数、行号出题，带"拷打"：拿官方文档和你的代码对质、推演并发和故障、问取舍、追问简历里的数字 |
| 答完之后 | 给一份标准答案 | **保留原话 → 纠错表 → 顺着你思路的口述版（30 秒版 + 展开版，可加英文版）→ 按档位追问** |
| 之后 | 结束 | 第 1、3、7 天闭卷复述，答不顺就降档重来 |

## 📚 题库覆盖

| 核心模块（默认全学） | 可选模块（按需加） |
|---|---|
| Python 语言 · Python 并发与 asyncio · FastAPI · SQLAlchemy 2.0 与 Alembic · PostgreSQL · 网络与 HTTP · 操作系统 · 认证与 Web 安全 · 工程实践 | Redis · 任务队列 · AI 应用工程（LLM / RAG / Agent / MCP）· Transformer 原理 · 系统设计 |

资料一律用官方文档或一手来源：Python、FastAPI、SQLAlchemy、PostgreSQL、MDN、RFC、OWASP、Redis、pgvector、MCP 规范、原论文。192 个链接里，165 个对照各文档的源码仓库核对过；其余是论文、RFC 和博客，可以运行 `python scripts/check_links.py` 联网检查。

## 🔄 工作流程

```
配置 ─→ 审查简历和项目 ─→ 生成题目大纲 ─→ 出题 ─→ 你查资料、口述 ─→ 纠错 ─→ 口述版 ─→ 追问 ─→ 间隔复习
         （项目画像）       （按画像分优先级）  ↑                                              │
                                              └──── 暴露出前置知识缺口时，开补漏题先补 ←──────┘
```

1. **配置**：一轮问完简历、项目、追问深度、目标市场（国内 / 外企）、口述版语言。
2. **审查简历和项目**：按 [Python 信号清单](references/project-review.md) 在代码里搜阻塞事件循环、先查再插、N+1、JWT 吊销、RAG 切块和向量索引等，每条结论都定位到文件和行号，写成 `01-项目画像.md`。
3. **生成大纲**：从标准题库复制，只按画像分优先级。P0 只给项目链路上的题。
4. **一道题**：出题 → 你口述 → 原话存档 → 纠错 → 口述版 → 追问 → 更新掌握度。
5. **间隔复习**：到期的题闭卷复述。

想看一道题完整做下来是什么样，见 [assets/examples/example-question.md](assets/examples/example-question.md)（构造的示范）。

## ✨ 和原版的区别

- **Python 技术栈**：题库、信号清单、示范全部重写。
- **不绑定某一份资料**：用官方文档，中文八股资料（如小林coding）可以登记成辅助资料，冲突时以官方为准。
- **🧭 讲解题**：代码不是你自己写的（AI 生成、别人给的）时，先练"带我走一遍这条请求链路"，再拷打细节。面试官最常问的就是这句。
- **目标市场**：面美国 / 外企时，项目、数据库、网络、系统设计保持高优先级，纯语言细节降级。
- **英文口述版**：30 秒版和展开版都可以出英文。
- **验证**：推理出来的结论要标「待验证」，并给出本地验证方法（并发脚本、`EXPLAIN ANALYZE`）。

## 🧰 需要准备什么

| 输入 | 必需？ | 说明 |
|---|---|---|
| 简历 | 必需 | PDF、Markdown、纯文本都行。重点是项目经历的每条 bullet |
| 项目代码 | 强烈建议 | 本地文件夹或 GitHub 仓库地址。没有代码也能用，但项目相关的结论会标「未对照实现」 |
| 追问深度 | 必需 | 面试高频（推荐）/ 标准 / 深挖 |
| 目标市场、口述版语言、代码是不是自己写的、想优先补的模块 | 选填 | 不填就用默认值 |
| 一个放笔记的空文件夹 | 建议 | 笔记都写在这里，不会写进你的项目 |

不用提前背这张表：**第一次运行时，AI 会把这些一次性列出来问你**，缺什么它会追问。之后每道题你只需要做一件事：查完资料、合上资料，用自己的话讲一遍。

## 📦 安装

仓库根目录就是 skill 本身。

**Claude Code**（推荐，能直接读你的项目代码、写笔记）：

```bash
git clone https://github.com/4shacklesss/py-interview-deepdive.git ~/.claude/skills/py-interview-deepdive
```

装在 `~/.claude/skills/` 下是全局可用的，不会混进你的任何项目。

**Codex CLI**：

```bash
git clone https://github.com/4shacklesss/py-interview-deepdive.git ~/.agents/skills/py-interview-deepdive
```

**推荐同时安装 [archify](https://github.com/tt-a1i/archify)**（可选）：装了以后，审查项目时会自动画出一张可交互的架构图，先看懂全局再做题。不装也能正常使用。

```bash
npx skills add tt-a1i/archify -g
```

**Claude 网页版 / App**：把仓库打成 zip，作为 skill 上传。网页版读不到你电脑上的代码，需要把关键文件（入口、模型、路由、迁移脚本）上传进对话；笔记它会输出成 Markdown，由你保存。

## 🚀 开始使用

建一个单独的笔记目录，在里面打开 Claude Code：

```
开始复习。简历在 ./resume.md，项目在 ../my-fastapi-project，笔记放 ./笔记。
```

AI 会依次：确认配置 → 审查项目，给你看项目画像 → 生成大纲 → 出第一道题，然后停下来等你查资料、合上资料，再用自己的话讲。打字或者贴语音转文字都可以。

它只读你的项目代码，不会改；发现的 bug 记进项目画像，修不修由你决定。

## 📝 生成的笔记

```
笔记/
├── 学习配置.md        # 简历、项目、范围、追问深度等
├── 01-项目画像.md      # 审查结果，每条都定位到代码
├── 00-题目大纲.md      # 全部题目、优先级、进度、待复习
├── PostgreSQL.md      # 每个模块一个文件：原话、纠错、口述版、追问
└── ...
```

## 🗂️ 文件说明

```
py-interview-deepdive/
├── SKILL.md                    # 主流程
├── references/
│   ├── syllabus.md             # 标准题库（124 题）
│   ├── project-review.md       # 项目审查：方法、Python 信号清单、画像格式
│   └── config.md               # 首次配置
├── assets/
│   ├── outline-template.md     # 题目大纲模板
│   ├── question-template.md    # 单题笔记模板
│   ├── readme-template.md      # 笔记目录说明页模板
│   └── examples/example-question.md
└── scripts/check_links.py      # 核对题库链接
```

## ❓ 常见问题

**能练算法题和 behavioral 吗？**
不能。这套方法针对知识题和项目深挖。外企面试的算法题和 behavioral 需要另外准备。

**我的项目很简单（比如一个 CRUD 博客），有用吗？**
有用。简单项目里一样有并发、索引、事务、认证这些面试官爱问的点，审查会把它们挖出来。比起项目多复杂，能不能把每一行讲清楚更重要。

**追问太细、太慢怎么办？**
追问深度选「面试高频」，每题只追 1～2 个面试真会问的问题；也可以只对某个模块调深。

## 📄 许可证

[MIT](LICENSE)。保留原作者的版权声明。

## 🙏 致谢

- 架构图由 [archify](https://github.com/tt-a1i/archify)（作者 tt-a1i）生成，本项目只调用它，不包含它的代码。
- 方法和整体结构来自 [InterviewRecall](https://github.com/ZaughterCoding/interviewrecall)，作者 Haokun Zheng（MIT）。
- 资料来自各项目的官方文档；题库只引用链接，不附带原文。
