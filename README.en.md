<p align="center">
  <img src=".github/logo.svg" alt="py-interview-deepdive" width="560">
</p>

<p align="center"><b>Project-first interview prep · Resume audit · Project deep dives · STAR stories · A resume you can actually defend</b></p>

<p align="center">
  <a href="README.md">简体中文</a> | <b>English</b>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT"></a>
  <img src="https://img.shields.io/badge/Agent%20Skills-compatible-orange" alt="Agent Skills">
  <img src="https://img.shields.io/badge/Python-FastAPI%20%7C%20PostgreSQL%20%7C%20RAG-3776ab" alt="stack">
</p>

# py-interview-deepdive

It's on your resume, but you get stuck as soon as the interviewer asks a follow-up? This skill turns your AI agent into a tutor and mock interviewer. **It reviews your project and resume and checks every point you wrote. Then it starts with "walk me through it" and works through three tiers of questions until you can explain your project. Finally, it helps you build STAR stories and a set of resume points that only contains things you can explain.**

Every question works the same way: you read the docs → close them and answer in your own words → the AI keeps your exact words, corrects them, and rewrites your answer into something you can say in an interview, following your own line of thought (English versions available) → one or two follow-ups.

> Based on [InterviewRecall](https://github.com/ZaughterCoding/interviewrecall) (MIT). The original focuses on standard knowledge questions; this version puts **your projects and resume first**, and the question bank becomes background for the "fundamentals" tier.
>
> The skill's instructions are written in Chinese. The agent can run the whole session in English if you ask.

## 🔄 Workflow

```
Setup → Project review (archify diagram + project profile) → Resume audit → Question list
      → per project: 🧭 walkthrough → ① fundamentals → ② deep dive → STAR stories → resume points → spaced review
```

| Step | What happens | Output |
|---|---|---|
| Project review | Draws an architecture diagram (optional), maps your resume to your code, separates "required by the spec" from "your own choice", finds what's worth digging into | `01-项目画像.md` (project profile), `架构图/` (diagrams) |
| Resume audit | One quick question per bullet, then marks it ✅ can explain / 📖 needs learning / ✂️ suggest rewriting | In the project profile |
| 🧭 Walkthrough | "Walk me through it": explain each step of a real request path. If you can't yet, learning mode kicks in: the AI explains first, then you retell it | One notes file per project |
| ① Fundamentals from your experience | "You used JWT. How does the server know who sent the request?" | Same |
| ② Deep dive | Why this design, what if you'd done it differently, what happens when two requests arrive at once | Same |
| ③ STAR | Teaches you how STAR works, then asks questions to dig real stories out of your projects (tagged with Amazon Leadership Principles) | `STAR故事库.md` (story bank) |
| Resume points | Only what you've shown you can explain, each with its evidence; untested numbers stay out | `简历重点.md` (resume points) |

## ✨ Principles

- **Your resume is the interviewer's question list**: audit it first; anything you can't explain, either learn it or change the wording.
- **Ask "why", don't quiz line numbers**: questions tell you where the code is, but interviews test the flow and the reasoning, not memorized code.
- **One question at a time**: it explains the rhythm up front, then stops and waits after every question.
- **Nothing made up**: STAR stories and numbers come only from your answers; conclusions that were reasoned out are marked as unverified.
- **No long test runs by default**: anything over two minutes asks you first.
- **Never edits your code or resume**: findings and suggestions go into your notes, and you decide.

## 🧰 What you need

| Input | Required? | Notes |
|---|---|---|
| Resume | Yes | PDF, Markdown or plain text |
| Project code | Strongly recommended | A local folder or a GitHub URL; works without code, but findings are marked "not checked against code" |
| Which tiers to practice | Optional | Defaults to all three |
| Follow-up intensity, target market, answer language, whether you wrote the code yourself | Optional | Defaults are used if you skip them |

You don't need to memorize this: **on the first run the agent asks for all of it in one message.**

## 📦 Install

The repository root is the skill itself.

**Claude Code** (recommended: it can read your project and write notes):

```bash
git clone https://github.com/4shacklesss/py-interview-deepdive.git ~/.claude/skills/py-interview-deepdive
```

**Codex CLI**:

```bash
git clone https://github.com/4shacklesss/py-interview-deepdive.git ~/.agents/skills/py-interview-deepdive
```

**Recommended: also install [archify](https://github.com/tt-a1i/archify)** (optional). With it installed, the project review draws an interactive architecture diagram so you see the big picture before the questions start. Everything still works without it.

```bash
npx skills add tt-a1i/archify -g
```

**Claude web / app**: zip the repository and upload it as a skill. The web version can't read code on your computer, so upload the key files into the chat. Notes come back as Markdown for you to save.

## 🚀 Getting started

Create a separate notes folder and open Claude Code there:

```
Help me prepare for interviews. My resume is ./resume.pdf, the project is ../my-project, I'm targeting US companies, and I want answers in English. Please run the session in English.
```

## ❓ FAQ

**Does it cover LeetCode?** No. It covers project deep dives, fundamentals and behavioral questions. Prepare algorithms separately.

**My project is simple. Is this still useful?** Yes. Simple projects still involve concurrency, indexing, transactions and auth, which is what interviewers dig into. Explaining every decision matters more than how complex the project is.

**I built it by following a tutorial or with AI?** That's exactly what it's for. Say so during setup; the agent will ask which parts you can't explain yet and start with walkthroughs and learning mode.

## 📄 License

[MIT](LICENSE). The original author's copyright notice is kept.

## 🙏 Credits

- The method and overall structure come from [InterviewRecall](https://github.com/ZaughterCoding/interviewrecall) by Haokun Zheng (MIT).
- Architecture diagrams are generated by [archify](https://github.com/tt-a1i/archify) by tt-a1i. This project only calls it and does not include its code.
- Question bank sources are the official documentation of each project; it only links to them and does not copy their content.
