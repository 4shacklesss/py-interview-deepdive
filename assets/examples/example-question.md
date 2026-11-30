# 示范：一道完整的题

> **这是一份构造的示范**，用来说明颗粒度和语气。项目是虚构的短链接服务，「我的原话」是模拟一个中等水平的学生写的，不是真人记录。
> 出题、纠错、整理、追问时，**模仿这份示范的颗粒度和语气**，不要照抄内容。追问数量按用户配置的档位来（这里是「面试高频」档，1 个追问）。

## 这份示范要学的点

| 位置 | 要学什么 |
|---|---|
| 题目 | 开头一句话接上项目代码（文件和行号）；4 个小问从通用知识往项目落；有一问是故障推演，有一问是取舍；最后一问可以本地验证 |
| 我的原话 | 一字不改，"应该""好像""不太确定"都保留 |
| 纠错要点 | 逐条对应原话；硬伤直接写"这是本题的硬伤"；表格后一句话肯定说对的部分；"漏掉的点"只列面试真会问的 |
| 口述版 | 30 秒版能直接开口；展开版沿着原来 4 个小问的顺序；有英文版；"项目里实际是怎么做的"单列 |
| 验证 | 推理出来的结论给出验证方法和实测结果 |
| 追问 | 问题 → 原话 → 纠错 → 这个追问自己的口述版；为下一题埋伏笔 |
| 掌握度 | 说明为什么定这个档，复习时达到什么程度能升档 |

---

### PG-锁-02 「先查再插」的竞态：两个请求同时创建同一个短码

- 掌握度：★★☆ ｜ 首学：2026-12-01 ｜ 复习：⬜ D+1 ⬜ D+3 ⬜ D+7
- 项目：短链接服务 ｜ 类型：② 深挖 ｜ 优先级：P0
- 项目关联：`app/routers/links.py:41-58` 自定义短码接口：先 `select` 查 `code` 是否存在，不存在再 `insert`；`links.code` 有 `UNIQUE` 约束（`alembic/versions/1a2b_init.py:22`）；`IntegrityError` 没有被捕获
- 出处：[PG 事务隔离](https://www.postgresql.org/docs/current/transaction-iso.html)「Read Committed Isolation Level」；[PG 显式锁](https://www.postgresql.org/docs/current/explicit-locking.html)「Row-Level Locks」；[PG INSERT](https://www.postgresql.org/docs/current/sql-insert.html)「ON CONFLICT Clause」

**题目：**

> 你的自定义短码接口是先查 `code` 存不存在，不存在再插入。
> 1. PostgreSQL 默认是什么隔离级别？在这个级别下，两个请求同时用同一个 `code` 创建短链接，按时间线讲一遍会发生什么。
> 2. 你的表上有唯一约束。第二个请求最后会收到什么？用户看到的是什么？
> 3. 有人建议"查询时加 `SELECT ... FOR UPDATE` 锁住就行"，或者"把隔离级别调到 Serializable"。这两个方案在 PG 里分别行不行？代价是什么？
> 4. 你会怎么改这个接口？先推理，再写个并发脚本在本地验证。

**考察边界**：讲清 Read Committed 下的时间线、唯一约束怎么兜底、`FOR UPDATE` 为什么锁不住不存在的行。MVCC 的实现细节不展开（那是 `PG-MVCC-01`）。

#### 我的原话（2026-12-01，查完资料后口述）

> 1. 默认是可重复读，两个请求同时查，都发现没有这个code，然后都去插入，就会插入两条一样的数据
> 2. 有唯一约束的话第二个会报错，应该是IntegrityError，用户那边会看到500，因为我没处理
> 3. FOR UPDATE可以，锁住之后另一个事务就查不到了要等，串行化也可以但是性能差
> 4. 我会加FOR UPDATE，然后再try except一下IntegrityError返回409

#### 纠错要点

| 原话 | 问题 | 正确说法 |
|---|---|---|
| "默认是可重复读" | 说错了，记成了 MySQL InnoDB 的默认值 | PostgreSQL 默认是 **Read Committed**。面试被问"默认隔离级别"一定先说是哪个数据库 |
| "都去插入，就会插入两条一样的数据" | 和第 2 问自相矛盾：有唯一约束就不可能插两条 | 两个事务都查不到，都去插。第二个 INSERT 碰到第一个事务**还没提交**的同值行，会**等**；第一个提交后，第二个报唯一约束冲突。第一个回滚的话，第二个插入成功 |
| "应该是IntegrityError，用户看到500" | 对 | 补一句：PG 错误码是 `23505 unique_violation`，SQLAlchemy 包成 `IntegrityError` |
| "FOR UPDATE可以，锁住之后另一个事务就查不到了要等" | **这是本题的硬伤** | `FOR UPDATE` 只能锁**已经存在的行**。code 还不存在，`SELECT` 返回 0 行，什么也锁不住，两个事务照样都往下走。PG 没有 MySQL 那种间隙锁 |
| "串行化也可以但是性能差" | 方向对，代价说得不完整 | Serializable（SSI）能检测到这种冲突，但做法是让其中一个事务**失败**（`40001 serialization_failure`），应用必须**重试**。代价是要写重试逻辑，冲突多时大量回滚，不只是"慢" |
| "我会加FOR UPDATE，然后再try except" | 前半句无效 | 去掉 `FOR UPDATE`。唯一约束本身就是正确的并发控制，应用层的"先查"只是为了给友好提示，不能用来保证正确性 |

第 2 问完全正确；第 4 问捕获 `IntegrityError` 返回 409 的方向是对的。

**漏掉的点：**
- 捕获 `IntegrityError` 后要 `rollback`。PG 里事务中出错后，整个事务处于失败状态，不回滚的话后续语句都会报错。
- 可以不先查，直接 `INSERT ... ON CONFLICT (code) DO NOTHING RETURNING id`：返回空就说明已被占用。一条语句，没有竞态窗口。

#### 口述版（整理后）

**30 秒版：**
PostgreSQL 默认是 Read Committed。两个请求同时先查后插，都会查到"不存在"，然后都去插。正确性靠的是唯一约束：第二个插入会等第一个事务提交，然后报唯一冲突。我原来的代码没处理这个异常，用户会看到 500。`FOR UPDATE` 在这里没用，因为要锁的行还不存在。我的改法是去掉"先查"对正确性的依赖，直接 `INSERT ... ON CONFLICT DO NOTHING`，或者捕获唯一冲突、回滚，再返回 409。

**展开版：**

**① 时间线（Read Committed）**

| 时刻 | 请求 A | 请求 B |
|---|---|---|
| t1 | `SELECT ... WHERE code='abc'` → 0 行 | |
| t2 | | `SELECT ... WHERE code='abc'` → 0 行 |
| t3 | `INSERT 'abc'` 成功（未提交） | |
| t4 | | `INSERT 'abc'` → **阻塞**，等 A |
| t5 | `COMMIT` | → 报 `23505 unique_violation` |

两个"查"之间没有任何互斥，所以"先查"挡不住并发。真正兜底的是唯一索引。

**② 第二个请求的结果**

SQLAlchemy 抛 `IntegrityError`。我没捕获，FastAPI 返回 500。正确的做法是捕获、`rollback`，再返回 409 "短码已被占用"。

**③ 两个建议方案**

- `SELECT ... FOR UPDATE`：锁的是查出来的行。行不存在就什么都锁不住，PG 也没有间隙锁。**无效。**
- Serializable：SSI 会发现两个事务读写有冲突，让其中一个失败（`40001`），必须重试。能保证正确，但要写重试，冲突多时回滚多。对这种场景是杀鸡用牛刀，唯一约束已经够了。

**④ 我的改法**

```sql
INSERT INTO links (code, url) VALUES (:code, :url)
ON CONFLICT (code) DO NOTHING
RETURNING id;
```

返回 0 行就说明短码已被占用，返回 409。不需要"先查"。

**项目里实际是怎么做的：** `links.py:41-58` 先查后插，没捕获异常。当初先查是为了能返回友好的错误提示，但没意识到并发下这个检查不可靠。改法如上；保留"先查"做友好提示也可以，但正确性只能靠约束。

**English — 30-second version:**
Postgres defaults to Read Committed, so two concurrent "check then insert" requests can both see that the code doesn't exist yet. What actually keeps the data correct is the unique constraint: the second insert waits for the first transaction, then fails with a unique violation. My original code didn't handle that error, so users got a 500. `SELECT FOR UPDATE` doesn't help, because there's no row to lock yet. I'd fix it with `INSERT ... ON CONFLICT DO NOTHING`, or catch the integrity error, roll back, and return a 409.

#### 验证

脚本：用 `httpx.AsyncClient` 同时发 20 个相同 code 的创建请求。

- 改之前：1 个 201，19 个 500，日志里是 `UniqueViolation`。
- 改成 `ON CONFLICT` 之后：1 个 201，19 个 409。

#### 追问

##### 追问 1：如果短码要求不区分大小写呢？

> 产品说 `abc` 和 `ABC` 算同一个短码。你的唯一约束还能兜底吗？

**我的原话：**

> 不能，因为唯一约束是区分大小写的，可以在插入前统一转小写，或者查的时候用lower

**纠错：**

| 原话 | 问题 | 正确说法 |
|---|---|---|
| "插入前统一转小写" | 对，最简单 | 写入前规范化，约束自然生效 |
| "或者查的时候用 lower" | 又回到了"靠查询保证正确"，并发下照样有竞态 | 要让**约束本身**不区分大小写：建表达式唯一索引 `CREATE UNIQUE INDEX ON links (lower(code))`，或者列类型用 `citext`。另外，查询条件写成 `lower(code) = ...` 才能用上这个表达式索引 |

**口述版：**

> 普通唯一约束区分大小写，挡不住 `abc` 和 `ABC`。两种做法：写入前统一转小写，让原来的约束生效；或者建 `lower(code)` 上的唯一表达式索引，让数据库来保证。关键是正确性要落在约束上，不能落在查询上。（→ 这里埋了 `PG-索引-03`：表达式索引和查询条件要一致才用得上。）

**本题掌握度**：★★☆。主干和改法都对了，但"默认隔离级别"和"`FOR UPDATE` 能锁不存在的行"是两个硬伤，而且都是把 MySQL 的知识套到了 PG 上。复习时能闭卷讲清时间线表、说出 `FOR UPDATE` 为什么无效，就升 ★★★。

#### 复习记录

| 日期 | 第几次 | 结果 | 卡在哪 |
|---|---|---|---|
