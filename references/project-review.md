# 项目审查：方法和信号清单

目标：把用户的项目从"简历上的几句话"变成一份**有代码依据的项目画像**，用来做简历体检、定优先级、出讲解题和深挖题、找 STAR 故事的素材。

画像里的文件和行号是给 AI 出题和纠错用的依据，**不是要用户背的内容**。

## 审查顺序

1. **先看全貌**：README、`pyproject.toml` / `requirements.txt`（依赖就是技术栈清单）、配置（`config.py`、`.env.example`、`settings`）、入口（`main.py` / `app.py`）、数据库模型和迁移脚本（`models.py`、`alembic/versions/`，看表、约束、索引）、`Dockerfile` / `docker-compose.yml`、测试目录。
2. **画出请求链路**：挑 2～3 条最核心的请求（登录、写入、列表查询；RAG 项目挑「上传文档」和「提问」），从路由一路跟到数据库 / 外部 API，记下经过的文件和函数。这是 🧭 讲解题的素材。
3. **按简历 bullet 逐句找代码**：每条 bullet 的技术点和数字都要在代码里找到对应实现。找不到记为「简历写了、代码里没找到」，在简历体检里标 ✂️，交给用户决定。数字要找依据：压测脚本、记录、日志。
4. **区分规格要求和自己的选择**：看 README、作业说明、教程来源、提交历史，判断哪些做法是规格或教程定的、哪些是用户自己选的。拿不准就问用户。
5. **技能栏只核对、不展开**：出现在 bullet 或代码里的并入对应条目；没出现的在画像里合成一行备注。
6. **按下面的信号清单扫一遍**：找简历没写、但面试官看代码或追问时会问到的点。
7. **核对文档和代码是否一致**：README 写的技术栈、功能、"未来计划"和代码对不对得上。面试官会打开 GitHub，对不上会被问。
8. 项目较小时（几千行以内）核心文件整篇读完，很多真正的问题只有通读才看得出来。**每条写进画像的结论都要打开代码确认过。**
9. **记下 STAR 素材**：提交历史里的大改动、README 里的"已知问题"、被修过的 bug、性能数字、团队分工。这些是第 5 步挖故事的线索，只记线索，不替用户编故事。

## 验证政策

- 只读代码就能确认的：直接确认，标「已核对」。
- 要运行才能确认的：**默认不跑**，标「推理，待验证」，写出验证方法（命令、脚本思路、`EXPLAIN`）。
- 例外：结论会改变简历写法或回答，且预计一两分钟内能跑完，可以跑，标「已验证」并写出数字。
- **预计超过两分钟的**（完整测试集、压测、要等超时的用例）：先告诉用户要跑多久、能验证什么，用户同意再跑。

## 信号清单（搜什么 → 看什么 → 对应题库）

### Web 框架层

| 搜什么 | 看什么 | 对应题库 |
|---|---|---|
| `async def` 路由里的同步调用：密码哈希（`hash`/`verify`、bcrypt、argon2）、`requests.`、`time.sleep`、PIL、文件读写、大 JSON 处理 | 是否阻塞事件循环；有没有用 `run_in_threadpool` / `asyncio.to_thread`；同一项目里有没有一处用了、另一处没用 | 并发-协程-03、Web-基础-02、安全-密码-01 |
| 普通 `def` 路由 | 跑在线程池里；里面是否又调了异步资源 | Web-基础-02 |
| `Depends(`、`Annotated[...Depends`、`yield` 依赖 | 依赖链；会话在哪创建和关闭；异常时有没有回滚 | Web-依赖-01、02，ORM-会话-02 |
| `response_model`、`model_dump(exclude_unset`、`from_attributes` | 有没有用响应模型过滤敏感字段；部分更新怎么做 | Web-请求-02 |
| `exception_handler`、`HTTPException`、`RequestValidationError` | 自定义处理器是否正确调用默认处理器；API 和页面返回格式是否区分 | Web-错误-01 |
| `BackgroundTasks`、`add_task` | 任务失败或进程退出时会怎样；有没有重试 | Web-后台-01、队列-可靠-01 |
| `lifespan`、`on_event` | 启动 / 关闭时初始化和释放了什么 | Web-生命周期-01 |
| `CORSMiddleware`、`add_middleware` | 允许的源是不是 `*` + 带凭证 | Web-中间件-01、网络-HTTP-07 |
| `UploadFile`、`await file.read()` | 大小限制在读之前还是之后；类型校验；文件存哪；DB 和文件系统的一致性 | 安全-上传-01 |
| `Query(ge=`、`le=`、`skip`、`offset`、`limit` | 分页方式；深分页代价；每次请求是否都 `count(*)` | PG-查询-02 |
| `StaticFiles`、`Jinja2Templates`、`\|safe` | 模板是否自动转义；有没有关掉转义的地方 | 安全-注入-01 |
| `uvicorn.run`、`--workers`、`gunicorn` | 进程数、worker 类型 | Web-部署-01 |

### 认证与安全

| 搜什么 | 看什么 | 对应题库 |
|---|---|---|
| `jwt.encode`、`jwt.decode`、`OAuth2PasswordBearer`、`algorithms=` | 算法、过期时间、`require` 了哪些声明、密钥来源；有没有刷新 / 吊销机制 | 安全-令牌-01、02，Web-安全-01 |
| `PasswordHash`、`bcrypt`、`argon2`、`passlib`、`hashlib` | 密码用的什么算法；`hashlib.sha256` 用在什么数据上（高熵令牌可以，密码不行） | 安全-密码-01 |
| `secrets.token_`、reset / verify token 表 | 令牌熵、是否只存哈希、过期、一次性、改密码后旧令牌是否失效 | 安全-认证-02 |
| `current_user.id !=`、`user_id ==`、`owner` | 每个写操作有没有归属检查；检查在查询之前还是之后 | 安全-授权-01 |
| `text(`、f-string 拼 SQL、`execute(f"` | SQL 注入风险 | 安全-注入-01 |
| 登录、忘记密码、注册接口 | 有没有限流；错误信息和**响应时间**会不会泄露账号是否存在 | 安全-防护-01、安全-认证-02 |
| `SecretStr`、`.env`、硬编码的 key | 密钥管理 | Web-配置-01 |

### ORM 与数据库

| 搜什么 | 看什么 | 对应题库 |
|---|---|---|
| `create_async_engine`、`create_engine` 的参数 | 连接池大小、`pool_pre_ping`；多 worker 时总连接数 | ORM-连接-01、PG-运维-01 |
| `async_sessionmaker`、`expire_on_commit` | 为什么这么配；commit 后访问属性会不会触发 IO | ORM-异步-01 |
| `selectinload`、`joinedload`、`lazy=`、循环里访问关系属性 | 有没有 N+1；有没有漏掉预加载导致 `MissingGreenlet` | ORM-加载-01、ORM-异步-01 |
| `relationship(... cascade=`、`ForeignKey(... ondelete=`、`passive_deletes` | ORM 级联还是数据库级联；删除用户时要加载多少行 | ORM-关系-01、PG-设计-01 |
| 先 `select` 判断存在再 `insert` / `update`（「先查再插」） | 并发下的竞态；数据库唯一约束能不能兜底；`IntegrityError` 有没有处理 | PG-锁-02、PG-事务-02 |
| 读出来改了再写回（`x.count += 1`、`setattr` 后 commit） | 丢失更新；改成 `UPDATE ... SET x = x + 1` 或加行锁 | PG-事务-02、ORM-写入-01 |
| `func.lower(`、`ilike`、`LIKE '%..'` 出现在 `where` 里 | 普通索引用不上；需要表达式索引 / `citext` / 存储时就规范化 | PG-索引-03 |
| `order_by(...)` 的列 | 排序列有没有索引；和过滤列能不能组成联合索引 | PG-索引-02 |
| 迁移脚本里的 `create_index`、`UniqueConstraint`、`server_default` | 索引和约束是否和模型一致；唯一约束是否区分大小写 | PG-索引-01～03、ORM-迁移-01 |
| `with_for_update`、`FOR UPDATE`、`SKIP LOCKED` | 锁定读的范围、为什么需要 | PG-锁-01 |
| `isolation_level` | 隔离级别的选择 | PG-事务-01 |
| `DateTime(timezone=True)`、`datetime.now(UTC)`、`utcnow` | 时区处理是否一致 | PG-设计-02 |
| `tsvector`、`JSONB`、`ARRAY` | 用了哪些 PG 特性、有没有配对应索引 | PG-特性-01 |

### 缓存、队列、外部调用

| 搜什么 | 看什么 | 对应题库 |
|---|---|---|
| `redis`、`aioredis`、`@cache`、`lru_cache` | 缓存什么、过期时间、失效方式、和数据库的一致性 | Redis-缓存-01、02，语言-函数-02 |
| `celery`、`rq`、`arq`、`dramatiq` | 任务是否幂等；重试策略；结果怎么存 | 队列-基础-01、队列-可靠-01 |
| `httpx`、`aiohttp`、`requests` | 超时、重试、连接复用（客户端是否在 lifespan 里创建） | AI-LLM-02、网络-HTTP-03 |
| `aiosmtplib`、`smtplib`、发邮件 / 短信 | 同步还是异步；失败会不会影响主流程 | Web-后台-01 |

### AI 应用（RAG / Agent）

| 搜什么 | 看什么 | 对应题库 |
|---|---|---|
| `openai`、`anthropic`、`deepseek`、`chat.completions`、`messages.create` | 模型、参数、超时和重试、流式输出、token 用量和成本控制 | AI-LLM-01、02 |
| `stream=True`、`StreamingResponse`、`EventSourceResponse` | 流式怎么传到前端；客户端断开时上游请求有没有取消 | AI-LLM-01、网络-实时-01 |
| `embed`、`embedding`、`text-embedding`、`sentence_transformers` | 用什么模型、维度、批量还是逐条、是否缓存 | AI-RAG-02 |
| `chunk`、`split`、`RecursiveCharacterTextSplitter`、`chunk_size`、`overlap` | 切块策略和参数从哪来 | AI-RAG-02 |
| `pgvector`、`Vector(`、`<=>`、`<->`、`hnsw`、`ivfflat`、`faiss`、`chroma`、`qdrant` | 向量存哪、距离函数、有没有建 ANN 索引、带过滤条件时怎么查 | AI-RAG-03 |
| `bm25`、`tsvector`、`rerank`、`cross-encoder` | 有没有混合检索 / 重排 | AI-RAG-04 |
| `top_k`、`k=`、相似度阈值、拼 prompt 的地方 | 检索数量、上下文长度控制、引用来源 | AI-RAG-01、05 |
| `tools=`、`tool_use`、`function_call`、agent 循环（`while` + 调模型） | 循环终止条件、最大步数、工具出错怎么回传 | AI-Agent-01、02 |
| `mcp`、`FastMCP`、`@mcp.tool` | 暴露了哪些工具、传输方式 | AI-Agent-03 |
| `memory`、`history`、`summary`、对话截断 | 上下文怎么管理、会不会无限增长 | AI-Agent-04 |
| 把用户输入 / 检索到的文档直接拼进 system prompt | 提示注入风险 | AI-安全-01 |
| `json.loads(` 解析模型输出、`response_format`、Pydantic 校验 | 解析失败怎么兜底 | AI-LLM-03 |
| eval / 测试集 / 指标 | 有没有任何评估；「效果好」有没有依据 | AI-RAG-05 |

### 工程化

| 搜什么 | 看什么 | 对应题库 |
|---|---|---|
| `tests/`、`pytest`、`conftest.py`、`TestClient` | 有没有测试；测了什么；数据库怎么隔离 | Web-测试-01、工程-测试-01 |
| `logging`、`print(` | 日志怎么打；有没有打出敏感信息 | 工程-日志-01 |
| `Dockerfile`、CI 配置 | 镜像构建、部署方式 | 工程-容器-01、Web-部署-01 |
| `uv.lock`、`poetry.lock`、`requirements.txt` | 依赖是否锁定 | 工程-依赖-01 |

## 项目画像的格式（`01-项目画像.md`）

```markdown
# 项目画像

- 审查日期：
- 简历：（路径；没有就写"未提供，暂按 README 描述"）
- 项目：（每个项目：路径 / 仓库 / commit；没有代码的写"未对照实现"）
- 架构图：（archify 生成的链接；没装就写"未生成"）

## 项目一：{{名称}}

### 一句话概括

（项目是什么、技术栈、规模：多少行、几张表、几个接口）

### 核心请求链路（🧭 讲解题素材）

1. 链路名：组件 → 组件 → …（附文件和函数，方便定位）

### 规格要求 vs 自己的选择

- 规格 / 教程要求：
- 自己的选择：

### 讲解度自评（用户填）

| 模块 | 能讲清 / 说得出大概 / 讲不出 |
|---|---|

### 简历体检

| 简历原话 | 代码里的事实 | 第一档考察结果 | 结论 |
|---|---|---|---|
| | 文件:函数 | 用户的简短回答要点 | ✅ 能讲清 / 📖 需要学习 / ✂️ 建议改写或删除（附建议） |

### 代码里有、简历没写的

| 技术点 | 代码里的事实 | 值不值得写进简历 |
|---|---|---|

### 对质点（第二档深挖素材）

| 类型 | 内容 | 已核对 / 已验证 / 推理 | 用在哪道题 |
|---|---|---|---|

### STAR 素材线索

| 线索 | 可能回答的问题 | 还需要问用户什么 |
|---|---|---|

## 技能栏核对

（技能栏里每项技术：在哪个项目出现过；讲不出使用场景的单独列出）
```

对质点的类型用这几种：**代码 bug**、**并发 / 故障推演**、**与官方文档或常规做法冲突**、**简历有、代码没找到**、**文档与代码不一致**、**旧笔记已过时**。
