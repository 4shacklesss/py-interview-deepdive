<p align="center">
  <img src=".github/logo.svg" alt="py-interview-deepdive" width="560">
</p>

<p align="center"><b>Interview prep for Python backend + AI engineering · Official docs as sources · Questions built from your resume and code</b></p>

<p align="center">
  <a href="README.md">简体中文</a> | <b>English</b>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT"></a>
  <img src="https://img.shields.io/badge/Agent%20Skills-compatible-orange" alt="Agent Skills">
  <img src="https://img.shields.io/badge/Python-FastAPI%20%7C%20PostgreSQL%20%7C%20RAG-3776ab" alt="stack">
</p>

# py-interview-deepdive

You understood it while reading, but you can't explain it once the docs are closed? This skill turns your AI agent into a tutor and mock interviewer. **It reviews your resume and project code first, then asks questions anchored to your own files and line numbers. You read the docs, close them, and answer out loud. The AI keeps your exact words, marks what's wrong, and rewrites your answer into something you can actually say in an interview, following your own line of thought. English versions are available.**

> Based on [InterviewRecall](https://github.com/ZaughterCoding/interviewrecall) (Java + JavaGuide, MIT). This fork rewrites it for the Python stack and adds walkthrough questions, English answer versions and more. See "Differences from the original" below.
>
> The skill's instructions and question bank are written in Chinese. The agent can still run the whole session in English if you ask it to.

## 🆚 How it differs from "AI, give me some interview questions"

| | Typical AI quiz | py-interview-deepdive |
|---|---|---|
| Where questions come from | Random or "popular" | A **fixed question bank**: 94 core questions in 9 modules, 30 optional in 5 modules, each linked to official docs |
| What comes first | You decide | It **reviews your resume and code first**. Questions on your project's request paths come first |
| What a question looks like | Generic | Built on real files, functions and line numbers from your project, and it pushes back: your code vs. the official docs, concurrency and failure scenarios, trade-offs, the numbers on your resume |
| After you answer | A model answer | **Your exact words → correction table → spoken version that follows your reasoning (30-second + expanded, optionally in English) → follow-ups** |
| Afterwards | Done | Closed-book recall on day 1, 3 and 7; if you stumble, the level drops and you redo it |

## 📚 Coverage

| Core (on by default) | Optional (opt in) |
|---|---|
| Python language · Concurrency & asyncio · FastAPI · SQLAlchemy 2.0 & Alembic · PostgreSQL · Networking & HTTP · Operating systems · Auth & web security · Engineering practice | Redis · Task queues · AI engineering (LLM / RAG / Agents / MCP) · Transformer basics · System design |

Every source is an official doc or a primary source: Python, FastAPI, SQLAlchemy, PostgreSQL, MDN, RFCs, OWASP, Redis, pgvector, the MCP spec, and the original papers. 165 of the 192 links were checked against the docs' source repositories. The rest (papers, RFCs, blog posts) can be checked online with `python scripts/check_links.py`.

## 🔄 Workflow

```
Setup ─→ Review resume & code ─→ Build outline ─→ Question ─→ You study, then answer ─→ Corrections ─→ Spoken version ─→ Follow-ups ─→ Spaced review
         (project profile)       (prioritized)       ↑                                                              │
                                                     └────────── a prerequisite gap shows up → patch question first ←┘
```

1. **Setup**: one round of questions covering your resume, project, follow-up depth, target market (China / US & international) and answer language.
2. **Project review**: it searches your code using a [Python signal checklist](references/project-review.md): blocking calls inside `async def`, check-then-insert races, N+1 queries, JWT revocation, RAG chunking and vector indexes, and more. Every finding points to a file and line, and goes into `01-项目画像.md` (project profile).
3. **Outline**: copied from the question bank and prioritized using the profile. P0 is reserved for questions on your project's request paths.
4. **One question**: question → you answer → words saved verbatim → corrections → spoken version → follow-ups → mastery update.
5. **Spaced review**: closed-book recall when a question is due.

A complete worked example (constructed): [assets/examples/example-question.md](assets/examples/example-question.md).

## ✨ Differences from the original

- **Python stack**: the question bank, signal checklist and example are all new.
- **No single required source**: uses official docs. You can register a secondary source (Chinese interview guides, your own notes); official docs win when they disagree.
- **🧭 Walkthrough questions**: if you didn't write the code yourself (AI-generated or inherited), you first practice "walk me through this request path", then get grilled on details. It's the question interviewers ask most.
- **Target market**: for US / international interviews, questions on your project, databases, networking and system design stay high priority, and language trivia moves down.
- **English answers**: both the 30-second and expanded versions can be generated in English.
- **Verification**: conclusions the AI reasoned out without running anything are marked as unverified, with a way to check them locally (a concurrency script, `EXPLAIN ANALYZE`).

## 🧰 What you need

| Input | Required? | Notes |
|---|---|---|
| Resume | Yes | PDF, Markdown or plain text. The project bullets matter most |
| Project code | Strongly recommended | A local folder or a GitHub URL. Without code it still works, but project findings are marked "not checked against code" |
| Follow-up depth | Yes | Interview-frequent (recommended) / standard / deep |
| Target market, answer language, whether you wrote the code yourself, modules to prioritize | Optional | Defaults are used if you skip them |
| An empty notes folder | Recommended | All notes go here, never into your project |

You don't need to memorize this: **on the first run the agent lists all of these in one message** and follows up on anything missing. After that, each question asks just one thing of you: read the docs, close them, and explain it in your own words.

## 📦 Install

The repository root is the skill itself.

**Claude Code** (recommended: it can read your project and write notes):

```bash
git clone https://github.com/4shacklesss/py-interview-deepdive.git ~/.claude/skills/py-interview-deepdive
```

Installing under `~/.claude/skills/` makes it available everywhere without adding anything to your projects.

**Codex CLI**:

```bash
git clone https://github.com/4shacklesss/py-interview-deepdive.git ~/.agents/skills/py-interview-deepdive
```

**Recommended: also install [archify](https://github.com/tt-a1i/archify)** (optional). With it installed, the project review step draws an interactive architecture diagram so you see the big picture before the questions start. Everything still works without it.

```bash
npx skills add tt-a1i/archify -g
```

**Claude web / app**: zip the repository and upload it as a skill. The web version can't read code on your computer, so upload the key files (entry point, models, routes, migrations) into the chat. Notes come back as Markdown for you to save.

## 🚀 Getting started

Create a separate notes folder and open Claude Code there:

```
Start a review session. My resume is ./resume.md, the project is ../my-fastapi-project, put notes in ./notes. Please run the session in English.
```

The agent confirms the setup, reviews your project and shows you the profile, builds the outline, and asks the first question. Then it stops and waits until you've read the docs, closed them, and answered in your own words. Typing or pasting a voice transcript both work.

It only reads your project and never edits it. Bugs it finds go into the project profile, and you decide whether to fix them.

## ❓ FAQ

**Does it cover LeetCode or behavioral interviews?**
No. It covers knowledge questions and deep dives into your projects. Prepare algorithms and behavioral questions separately.

**My project is simple (say, a CRUD blog). Is this still useful?**
Yes. Simple projects still have concurrency, indexing, transactions and auth, which is what interviewers dig into, and the review surfaces them. Being able to explain every line matters more than how complex the project is.

**Follow-ups are too deep or too slow?**
Pick the "interview-frequent" depth: 1–2 follow-ups per question, only ones interviewers actually ask. You can go deeper for specific modules.

## 📄 License

[MIT](LICENSE). The original author's copyright notice is kept.

## 🙏 Credits

- Architecture diagrams are generated by [archify](https://github.com/tt-a1i/archify) by tt-a1i. This project only calls it and does not include its code.
- The method and overall structure come from [InterviewRecall](https://github.com/ZaughterCoding/interviewrecall) by Haokun Zheng (MIT).
- Sources are the official documentation of each project. The question bank only links to them and does not copy their content.
