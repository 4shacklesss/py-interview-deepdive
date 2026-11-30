# STAR 行为故事

行为面试的问题通常以 "Tell me about a time…" 开头，问你过去真实做过的事。面试官想从具体经历里判断你遇到问题时怎么想、怎么做。准备方法是：**提前从自己的经历里整理出 6～8 个真实故事，每个都能用 STAR 结构在 1.5～2 分钟内讲完。**

## 第一次使用：先教用户

用下面这段话讲清结构，再给示范：

| 部分 | 讲什么 | 大概占多少时间 |
|---|---|---|
| **S** Situation（情境） | 在什么项目、什么背景下，一两句话 | 约 10% |
| **T** Task（任务） | **你**要解决的具体问题或目标 | 约 10% |
| **A** Action（行动） | **你**具体做了什么、为什么这么做。这是重点 | 约 60% |
| **R** Result（结果） | 结果怎样，最好有数字；学到了什么，下次会怎么做 | 约 20% |

讲给用户的几条要点：
- **用"我"而不是"我们"。** 团队项目也要讲清自己做的那部分。
- **Action 要具体到决定。** "我先查了日志，发现 X，于是试了 Y，因为 Z"，而不是"我修好了 bug"。
- **结果要真实。** 没有数字就说定性的结果，不要编数字。失败的结果也可以讲，重点讲学到了什么、之后怎么做的。
- **准备一个失败或犯错的故事。** 这类题几乎必问，没准备的人最容易卡住。

## 挖故事：用提问把事实问出来

**不能编造任何经历、数字或结果。** 从项目画像和已经做过的题里找线索，然后问用户：

- 这个项目里最难的一个问题是什么？卡了多久？最后怎么解决的？
- 有没有一个决定，你考虑过别的方案？为什么选了现在这个？
- 有没有做错过什么，后来发现要改？
- 有没有赶截止、时间不够的时候？你砍掉了什么、保留了什么？
- 有没有和队友、老师意见不一样的时候？最后怎么处理的？
- 有没有一个之前完全不会、短时间学会的东西？怎么学的？
- 有没有你主动多做了一步、没人要求你做的事？

用户回答模糊时继续追问具体细节（哪一天、什么报错、试了几种办法、结果是多少），直到能拼出完整的 STAR。用户想不起来的部分就空着，不要替他补。

## 常见问题和对应的故事类型

| 常见问题 | 需要的故事 |
|---|---|
| Tell me about a challenging bug / technical problem | 排查过程清楚、有根因的问题 |
| Tell me about a time you failed / made a mistake | 犯过的错、怎么补救、之后改了什么习惯 |
| Tell me about a time you had a tight deadline | 时间压力下的取舍 |
| Tell me about a time you disagreed with someone | 有分歧、讲道理、最终的结果（包括自己被说服） |
| Tell me about a time you learned something quickly | 快速上手新技术的方法 |
| Tell me about a time you went beyond what was asked | 主动发现问题并解决 |
| Tell me about a time you simplified something / improved a process | 让东西更快、更简单、更可靠，最好有前后对比 |
| Tell me about a time you used data to make a decision | 先测量、再决定 |

一个故事通常能回答 2～3 个问题。6～8 个故事就能覆盖大部分行为面试。

## Amazon：Leadership Principles

目标市场里有 Amazon 时，每个故事标注它能体现的 2～3 条 Leadership Principles（LP）。Amazon 的面试官通常会按分到的几条 LP 来问，并顺着你的回答连续追问细节。当前共 16 条：

Customer Obsession · Ownership · Invent and Simplify · Are Right, A Lot · Learn and Be Curious · Hire and Develop the Best · Insist on the Highest Standards · Think Big · Bias for Action · Frugality · Earn Trust · Dive Deep · Have Backbone; Disagree and Commit · Deliver Results · Strive to be Earth's Best Employer · Success and Scale Bring Broad Responsibility

学生最常用到的是：Ownership、Dive Deep、Learn and Be Curious、Bias for Action、Deliver Results、Invent and Simplify、Earn Trust、Have Backbone; Disagree and Commit。不确定 LP 的最新列表时，到 Amazon 官方的 Leadership Principles 页面核对。

## 示范（构造的，不是真人经历）

> **问题**：Tell me about a time you used data to make a decision.
>
> **S**：In a personal project, I built a blog API with FastAPI and PostgreSQL. After I loaded about 300,000 test posts, the home page felt slow.
> **T**：I wanted to find out what was actually slow before changing anything, and fix it without breaking pagination.
> **A**：I ran `EXPLAIN ANALYZE` on the home page query and saw a full table scan plus a sort, because the column I ordered by had no index. I added an index on that column and ran the same query again. I also checked deep pages, because I was using OFFSET, and saw they were still slow, so I wrote down keyset pagination as the next step instead of claiming the problem was fully solved.
> **R**：The first page went from about 85 ms to a few milliseconds in my local test. I learned to measure first, and to say clearly which part I fixed and which part I didn't.
>
> **能回答**：used data to make a decision / technical challenge / improved a process
> **Amazon LP**：Dive Deep · Insist on the Highest Standards · Are Right, A Lot

示范里的每个数字都要来自用户真实测过的结果。用户没测过，就把 R 改成定性描述，或者先去测。

## 纠错时看什么

- 有没有讲清**自己**做了什么（不是"我们"）；
- Action 里有没有**决定和理由**，而不只是动作清单；
- 结果有没有数字或可验证的结果；没有的话，是不是诚实地说了定性结果；
- 时间是否在 2 分钟以内：S 和 T 太长是最常见的问题；
- 面试官最可能追问哪一句（"为什么不用另一种办法？""如果重来你会怎么做？"），把追问也练一遍。
