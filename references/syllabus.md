# Python 后端 + AI 应用 标准题库

所有用户从这份题库出发：**题号、粒度、要掌握的内容保持一致**。个人差异只体现在三处：
1. **优先级**：按简历、项目、个人侧重点，把题从默认级别升为 P0 或降为 P2。
2. **范围**：核心模块默认全学，可选模块由用户决定。用户可以删掉不要的模块或题。
3. **分叉**：学习中暴露的缺口开成 🩹 补漏题；项目里有、题库里没有的做法追加成 🔧 项目题。

## 用法

- **默认级别**：「高频」默认 P1，「低频」默认 P2。项目经历 bullet 或项目代码里出现的，以及由它们牵出来的题，升为 P0；只在技能栏出现的不升级。规则见 SKILL.md 第 2 步。
- **资料列**：一律是**官方文档或一手来源**（Python / FastAPI / SQLAlchemy 2.0 / PostgreSQL / MDN / RFC / OWASP / Redis / 论文 / 原作者博客）。出题时把链接给用户，**能联网就先打开页面，确认要看的小节标题存在**，再把小节标题一起写给用户。
- 用户另有中文八股资料（如小林coding、自己的笔记）时，可以在配置里登记为「辅助资料」，出题时附在官方链接后面；**纠错以官方文档为准**，两者冲突时提醒用户面试别说绝对。
- 一题 = 一个知识小节，打包 3～5 个相关的点，出题时拆成 2～4 个小问。
- 不要改题号，也不要合并或拆分题目。新增的题用该模块、章节下的下一个序号，来源标 🩹 或 🔧。
- 模块顺序只是参考，实际顺序由 AI 按「简历 → 项目 → 其余」和知识依赖决定。
- 链接于 2026-11 逐条对照各文档的源码仓库核对过存在（见 `scripts/check_links.py`）。文档改版后链接失效时，在对应官方站内搜索页面标题。

---

# 核心模块（默认全学）

## Python 语言

| 题号 | 要掌握的内容 | 默认 | 资料 |
|---|---|---|---|
| 语言-对象-01 | 一切皆对象；可变与不可变；`is` 和 `==`；可哈希的条件，为什么 list 不能做 dict 的 key | 高频 | [数据模型](https://docs.python.org/3/reference/datamodel.html)、[术语表 hashable](https://docs.python.org/3/glossary.html) |
| 语言-对象-02 | 参数传递（传对象引用）；可变默认参数的坑；浅拷贝和深拷贝 | 高频 | [copy](https://docs.python.org/3/library/copy.html)、[函数定义](https://docs.python.org/3/reference/compound_stmts.html) |
| 语言-对象-03 | list、tuple、dict、set 的底层结构和常见操作复杂度；dict 为什么有序（3.7+） | 高频 | [内置类型](https://docs.python.org/3/builtins/stdtypes.html)、[内置类型操作的时间复杂度](https://docs.python.org/3/builtins/time-complexity.html) |
| 语言-对象-04 | 魔术方法：`__init__`/`__new__`、`__repr__`/`__str__`、`__eq__`/`__hash__`、`__len__`/`__getitem__`/`__iter__` | 低频 | [数据模型](https://docs.python.org/3/reference/datamodel.html) |
| 语言-函数-01 | 作用域 LEGB；闭包；`nonlocal`/`global`；延迟绑定（循环里的 lambda） | 高频 | [执行模型](https://docs.python.org/3/reference/executionmodel.html) |
| 语言-函数-02 | 装饰器原理；带参数的装饰器；`functools.wraps`；`lru_cache`/`cache` | 高频 | [functools](https://docs.python.org/3/library/functools.html) |
| 语言-函数-03 | 迭代器协议；生成器与 `yield`；`yield from`；生成器表达式和列表推导的内存差异；`itertools` | 高频 | [函数式编程 HOWTO](https://docs.python.org/3/howto/functional.html)、[itertools](https://docs.python.org/3/library/itertools.html) |
| 语言-函数-04 | 上下文管理器：`with` 的协议、`contextlib.contextmanager`、`async with` | 高频 | [contextlib](https://docs.python.org/3/library/contextlib.html)、[with 语句](https://docs.python.org/3/reference/compound_stmts.html) |
| 语言-类-01 | 类属性和实例属性；`@classmethod`/`@staticmethod`/`@property`；描述符的原理 | 高频 | [描述符 HOWTO](https://docs.python.org/3/howto/descriptor.html) |
| 语言-类-02 | 继承与 MRO（C3）；`super()` 的真实含义；多继承和 mixin；`abc` 抽象基类 | 低频 | [MRO HOWTO](https://docs.python.org/3/howto/mro.html)、[abc](https://docs.python.org/3/library/abc.html) |
| 语言-类-03 | `dataclass` 和 Pydantic `BaseModel` 的区别；`__slots__` | 低频 | [dataclasses](https://docs.python.org/3/library/dataclasses.html)、[数据模型 __slots__](https://docs.python.org/3/reference/datamodel.html) |
| 语言-类型-01 | 类型注解只是注解（运行时不检查）；`typing` 常用：`Optional`/`X \| None`、`Annotated`、`TypeAlias`、泛型；FastAPI/Pydantic 怎么利用注解 | 高频 | [typing](https://docs.python.org/3/library/typing.html)、[FastAPI Python 类型](https://fastapi.tiangolo.com/python-types/) |
| 语言-异常-01 | 异常层级；`try/except/else/finally` 执行顺序；`raise ... from`；自定义异常；`ExceptionGroup` 与 `except*` | 高频 | [错误和异常教程](https://docs.python.org/3/tutorial/errors.html)、[内置异常](https://docs.python.org/3/builtins/exceptions.html) |
| 语言-内存-01 | 引用计数 + 分代垃圾回收；循环引用；`weakref`；内存泄漏怎么查（`tracemalloc`） | 高频 | [gc](https://docs.python.org/3/library/gc.html)、[weakref](https://docs.python.org/3/library/weakref.html)、[tracemalloc](https://docs.python.org/3/library/tracemalloc.html) |
| 语言-内存-02 | GIL 是什么、保护什么、不保护什么（`+=` 不是原子的）；free-threaded 构建（3.13+）改变了什么 | 高频 | [术语表 GIL](https://docs.python.org/3/glossary.html)、[内置类型的线程安全保证](https://docs.python.org/3/builtins/threadsafety.html)、[free-threading HOWTO](https://docs.python.org/3/howto/free-threading-python.html)、[PEP 703](https://peps.python.org/pep-0703/) |
| 语言-模块-01 | import 机制、`sys.path`、包和 `__init__.py`；循环导入怎么产生、怎么解 | 低频 | [import 系统](https://docs.python.org/3/reference/import.html) |

## Python 并发

| 题号 | 要掌握的内容 | 默认 | 资料 |
|---|---|---|---|
| 并发-模型-01 | 多线程、多进程、协程三种模型的区别；CPU 密集和 IO 密集分别怎么选；GIL 下多线程为什么还能加速 IO | 高频 | [concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html)、[threading](https://docs.python.org/3/library/threading.html)、[multiprocessing](https://docs.python.org/3/library/multiprocessing.html) |
| 并发-线程-01 | `Lock`/`RLock`/`Condition`/`Semaphore`/`Event`；`queue.Queue` 做生产者消费者；线程池 | 低频 | [threading](https://docs.python.org/3/library/threading.html)、[queue](https://docs.python.org/3/library/queue.html) |
| 并发-进程-01 | 进程间通信；`fork` 和 `spawn` 启动方式；为什么多进程要能 pickle | 低频 | [multiprocessing](https://docs.python.org/3/library/multiprocessing.html) |
| 并发-协程-01 | 事件循环是什么；coroutine / Task / Future；`await` 到底让出了什么；单线程怎么做到并发 | 高频 | [asyncio 概念总览](https://docs.python.org/3/howto/a-conceptual-overview-of-asyncio.html)、[事件循环](https://docs.python.org/3/library/asyncio-eventloop.html) |
| 并发-协程-02 | `gather`、`TaskGroup`、`wait_for`/`timeout`、`as_completed`；任务取消（`CancelledError`）怎么传播 | 高频 | [协程与任务](https://docs.python.org/3/library/asyncio-task.html) |
| 并发-协程-03 | **在 async 函数里调阻塞代码会怎样**；怎么发现（debug 模式）；`asyncio.to_thread` / `run_in_executor` / `run_in_threadpool` | 高频 | [asyncio 开发指南](https://docs.python.org/3/library/asyncio-dev.html)、[协程与任务 to_thread](https://docs.python.org/3/library/asyncio-task.html) |
| 并发-协程-04 | asyncio 的同步原语（`Lock`/`Semaphore`）和队列；协程里还会不会有竞态 | 低频 | [asyncio 同步原语](https://docs.python.org/3/library/asyncio-sync.html)、[asyncio 队列](https://docs.python.org/3/library/asyncio-queue.html) |
| 并发-IO-01 | 阻塞 / 非阻塞 / IO 多路复用（select、epoll）；asyncio 底层靠什么等 IO | 高频 | [selectors](https://docs.python.org/3/library/selectors.html)、[select](https://docs.python.org/3/library/select.html)、[socket 编程 HOWTO](https://docs.python.org/3/howto/sockets.html) |

## FastAPI 与 Web 框架

| 题号 | 要掌握的内容 | 默认 | 资料 |
|---|---|---|---|
| Web-基础-01 | WSGI 和 ASGI 的区别；Uvicorn / Starlette / FastAPI 各自是哪一层；一个请求从进来到返回经过哪些环节 | 高频 | [FastAPI 并发与 async](https://fastapi.tiangolo.com/async/)、[FastAPI 特性](https://fastapi.tiangolo.com/features/) |
| Web-基础-02 | 路径操作 `async def` 和普通 `def` 的区别：普通 `def` 跑在线程池里；什么时候该用哪个 | 高频 | [FastAPI 并发与 async](https://fastapi.tiangolo.com/async/) |
| Web-请求-01 | 路径参数、查询参数、请求体、表单、文件上传；参数校验（`Query(ge=..)`） | 高频 | [查询参数校验](https://fastapi.tiangolo.com/tutorial/query-params-str-validations/)、[请求文件](https://fastapi.tiangolo.com/tutorial/request-files/) |
| Web-请求-02 | Pydantic 校验与序列化；`response_model` 怎么过滤字段（防止泄露）；`from_attributes`；`exclude_unset` 做部分更新 | 高频 | [响应模型](https://fastapi.tiangolo.com/tutorial/response-model/)、[Body 更新](https://fastapi.tiangolo.com/tutorial/body-updates/) |
| Web-依赖-01 | 依赖注入 `Depends`：解决什么问题、子依赖、同一请求内的缓存；`Annotated` 写法 | 高频 | [依赖](https://fastapi.tiangolo.com/tutorial/dependencies/)、[子依赖](https://fastapi.tiangolo.com/tutorial/dependencies/sub-dependencies/) |
| Web-依赖-02 | `yield` 依赖：清理代码什么时候执行；数据库会话为什么这么写；异常时会发生什么 | 高频 | [yield 依赖](https://fastapi.tiangolo.com/tutorial/dependencies/dependencies-with-yield/) |
| Web-错误-01 | `HTTPException`；自定义异常处理器；`RequestValidationError` 和 422；API 与页面返回不同错误格式 | 高频 | [错误处理](https://fastapi.tiangolo.com/tutorial/handling-errors/) |
| Web-中间件-01 | 中间件的执行顺序；CORS 中间件和它解决的问题 | 低频 | [中间件](https://fastapi.tiangolo.com/tutorial/middleware/)、[CORS](https://fastapi.tiangolo.com/tutorial/cors/) |
| Web-生命周期-01 | `lifespan`：启动时建什么、关闭时释放什么（连接池、客户端） | 低频 | [生命周期事件](https://fastapi.tiangolo.com/advanced/events/) |
| Web-后台-01 | `BackgroundTasks` 什么时候执行、跑在哪个进程；进程挂了任务会丢吗；和 Celery 这类任务队列的区别 | 高频 | [后台任务](https://fastapi.tiangolo.com/tutorial/background-tasks/) |
| Web-安全-01 | FastAPI 里 OAuth2 password flow + JWT 的实现；`OAuth2PasswordBearer` 做了什么、没做什么 | 高频 | [OAuth2 与 JWT](https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/)、[获取当前用户](https://fastapi.tiangolo.com/tutorial/security/get-current-user/) |
| Web-配置-01 | 配置管理：环境变量、`.env`、pydantic-settings；密钥为什么不能写进代码 | 低频 | [设置与环境变量](https://fastapi.tiangolo.com/advanced/settings/) |
| Web-测试-01 | `TestClient`；依赖覆盖（换测试数据库、假用户）；异步测试 | 高频 | [测试](https://fastapi.tiangolo.com/tutorial/testing/)、[依赖覆盖测试](https://fastapi.tiangolo.com/advanced/testing-dependencies/)、[异步测试](https://fastapi.tiangolo.com/advanced/async-tests/) |
| Web-部署-01 | 进程数 / worker 数怎么定；单进程 async 和多 worker 的关系；反向代理；Docker 部署要点 | 高频 | [部署概念](https://fastapi.tiangolo.com/deployment/concepts/)、[Server Workers](https://fastapi.tiangolo.com/deployment/server-workers/)、[Docker](https://fastapi.tiangolo.com/deployment/docker/)、[代理之后](https://fastapi.tiangolo.com/advanced/behind-a-proxy/) |

## ORM（SQLAlchemy 2.0）与迁移

| 题号 | 要掌握的内容 | 默认 | 资料 |
|---|---|---|---|
| ORM-会话-01 | Session 是什么：unit of work、identity map；对象的几种状态；`flush` 和 `commit` 的区别 | 高频 | [Session 基础](https://docs.sqlalchemy.org/en/20/orm/session_basics.html)、[状态管理](https://docs.sqlalchemy.org/en/20/orm/session_state_management.html) |
| ORM-会话-02 | 事务边界：`commit`/`rollback`、出错后 Session 的状态；`begin()` 块；一个请求一个 Session 的原因 | 高频 | [事务与连接管理](https://docs.sqlalchemy.org/en/20/orm/session_transaction.html) |
| ORM-加载-01 | 懒加载、`selectinload`、`joinedload` 的区别；N+1 问题怎么出现、怎么发现、怎么修 | 高频 | [关系加载技术](https://docs.sqlalchemy.org/en/20/orm/queryguide/relationships.html) |
| ORM-异步-01 | AsyncSession 的限制：为什么异步下不能隐式懒加载（`MissingGreenlet`）；`expire_on_commit=False` 的作用和代价；`refresh` | 高频 | [asyncio 扩展](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html) |
| ORM-关系-01 | 一对多关系；`cascade="all, delete-orphan"` 是 ORM 层级联；和数据库 `ON DELETE CASCADE`、`passive_deletes` 的区别 | 高频 | [级联](https://docs.sqlalchemy.org/en/20/orm/cascades.html)、[基本关系模式](https://docs.sqlalchemy.org/en/20/orm/basic_relationships.html) |
| ORM-连接-01 | 连接池：默认大小、`pool_size`/`max_overflow`/`pool_pre_ping`；多 worker 时连接数怎么算 | 高频 | [连接池](https://docs.sqlalchemy.org/en/20/core/pooling.html)、[引擎配置](https://docs.sqlalchemy.org/en/20/core/engines.html) |
| ORM-写入-01 | `default` 和 `server_default` 的区别；批量写入；`UPDATE ... SET x = x + 1` 这种表达式更新 | 低频 | [列默认值](https://docs.sqlalchemy.org/en/20/core/defaults.html)、[ORM 增删改](https://docs.sqlalchemy.org/en/20/orm/queryguide/dml.html) |
| ORM-迁移-01 | Alembic：版本链、autogenerate 能识别什么、识别不了什么；线上加列 / 加索引的风险 | 低频 | [Alembic autogenerate](https://alembic.sqlalchemy.org/en/latest/autogenerate.html) |

## PostgreSQL

| 题号 | 要掌握的内容 | 默认 | 资料 |
|---|---|---|---|
| PG-索引-01 | B-tree 的结构和适用查询；还有哪些索引类型（Hash、GIN、GiST、BRIN）各适合什么 | 高频 | [索引类型](https://www.postgresql.org/docs/current/indexes-types.html) |
| PG-索引-02 | 多列索引的列顺序；索引和 `ORDER BY`；什么时候索引用不上 | 高频 | [多列索引](https://www.postgresql.org/docs/current/indexes-multicolumn.html)、[索引与 ORDER BY](https://www.postgresql.org/docs/current/indexes-ordering.html) |
| PG-索引-03 | 表达式索引（如 `lower(email)`）；部分索引；唯一索引做业务约束 | 高频 | [表达式索引](https://www.postgresql.org/docs/current/indexes-expressional.html)、[部分索引](https://www.postgresql.org/docs/current/indexes-partial.html)、[唯一索引](https://www.postgresql.org/docs/current/indexes-unique.html) |
| PG-索引-04 | 仅索引扫描和覆盖索引（`INCLUDE`）；位图扫描；索引的写入代价 | 低频 | [仅索引扫描](https://www.postgresql.org/docs/current/indexes-index-only-scans.html)、[位图扫描](https://www.postgresql.org/docs/current/indexes-bitmap-scans.html) |
| PG-查询-01 | 读 `EXPLAIN` / `EXPLAIN ANALYZE`：Seq Scan、Index Scan、成本和实际行数；统计信息 | 高频 | [使用 EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html)、[统计信息](https://www.postgresql.org/docs/current/planner-stats.html) |
| PG-查询-02 | 分页：`OFFSET` 越翻越慢的原因；键集（keyset / seek）分页；`COUNT(*)` 的代价 | 高频 | [LIMIT 和 OFFSET](https://www.postgresql.org/docs/current/queries-limit.html) |
| PG-事务-01 | ACID；PostgreSQL 默认隔离级别；四个隔离级别在 PG 里的真实表现（RR 是快照隔离，Serializable 是 SSI） | 高频 | [事务隔离](https://www.postgresql.org/docs/current/transaction-iso.html)、[事务教程](https://www.postgresql.org/docs/current/tutorial-transactions.html) |
| PG-事务-02 | 脏读、不可重复读、幻读、**丢失更新**、写偏斜；序列化失败要重试 | 高频 | [事务隔离](https://www.postgresql.org/docs/current/transaction-iso.html)、[序列化失败处理](https://www.postgresql.org/docs/current/mvcc-serialization-failure-handling.html) |
| PG-MVCC-01 | MVCC 原理：多版本、快照、为什么读不阻塞写；死元组和 VACUUM / autovacuum | 高频 | [MVCC 简介](https://www.postgresql.org/docs/current/mvcc-intro.html)、[日常 VACUUM](https://www.postgresql.org/docs/current/routine-vacuuming.html) |
| PG-锁-01 | 行锁：`SELECT ... FOR UPDATE` / `SKIP LOCKED` / `NOWAIT`；表锁级别；死锁怎么产生、PG 怎么处理 | 高频 | [显式锁](https://www.postgresql.org/docs/current/explicit-locking.html)、[应用层一致性](https://www.postgresql.org/docs/current/applevel-consistency.html) |
| PG-锁-02 | 「先查再插」的竞态：两个请求同时注册同一用户名会怎样；用唯一约束 + `INSERT ... ON CONFLICT` 兜底 | 高频 | [INSERT / ON CONFLICT](https://www.postgresql.org/docs/current/sql-insert.html)、[约束](https://www.postgresql.org/docs/current/ddl-constraints.html) |
| PG-设计-01 | 约束：主键、外键（`ON DELETE` 各选项）、唯一、检查约束；范式和适度反范式（如计数冗余） | 高频 | [约束](https://www.postgresql.org/docs/current/ddl-constraints.html) |
| PG-设计-02 | 主键怎么选：自增 / identity 列 / UUID；时间类型 `timestamptz` 和时区 | 低频 | [标识列](https://www.postgresql.org/docs/current/ddl-identity-columns.html)、[日期时间类型](https://www.postgresql.org/docs/current/datatype-datetime.html) |
| PG-日志-01 | WAL 是什么、怎么保证持久性和崩溃恢复；同步提交和异步提交 | 低频 | [WAL 简介](https://www.postgresql.org/docs/current/wal-intro.html)、[异步提交](https://www.postgresql.org/docs/current/wal-async-commit.html) |
| PG-运维-01 | 连接是进程模型：为什么连接数不能开太大；连接池（应用侧池 vs PgBouncer） | 低频 | [连接设置](https://www.postgresql.org/docs/current/runtime-config-connection.html) |
| PG-特性-01 | JSONB 和它的索引；全文检索（`tsvector` + GIN）——博客搜索怎么做 | 低频 | [JSON 类型](https://www.postgresql.org/docs/current/datatype-json.html)、[全文检索简介](https://www.postgresql.org/docs/current/textsearch-intro.html)、[全文检索索引](https://www.postgresql.org/docs/current/textsearch-indexes.html) |
| PG-高可用-01 | 主从复制（流复制）与读写分离；复制延迟带来的问题；分区表 | 低频 | [高可用与复制](https://www.postgresql.org/docs/current/high-availability.html)、[分区](https://www.postgresql.org/docs/current/ddl-partitioning.html) |

## 计算机网络与 HTTP

| 题号 | 要掌握的内容 | 默认 | 资料 |
|---|---|---|---|
| 网络-TCP-01 | 三次握手、四次挥手；为什么是三次；`TIME_WAIT` 的作用和过多的后果 | 高频 | [MDN TCP 握手](https://developer.mozilla.org/en-US/docs/Glossary/TCP_handshake)、[RFC 9293](https://www.rfc-editor.org/rfc/rfc9293) |
| 网络-TCP-02 | TCP 和 UDP 的区别；可靠传输靠什么（序号、确认、重传）；流量控制和拥塞控制的区别 | 高频 | [MDN TCP](https://developer.mozilla.org/en-US/docs/Glossary/TCP)、[RFC 9293](https://www.rfc-editor.org/rfc/rfc9293) |
| 网络-HTTP-01 | HTTP 报文结构；方法的语义；**安全和幂等**；PUT 和 PATCH 的区别 | 高频 | [MDN HTTP 消息](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Messages)、[MDN 方法](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods)、[MDN 幂等](https://developer.mozilla.org/en-US/docs/Glossary/Idempotent) |
| 网络-HTTP-02 | 常见状态码：200/201/202/204、301/302/304、400/401/403/404/409/422/429、500/502/503/504 | 高频 | [MDN 状态码](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status) |
| 网络-HTTP-03 | HTTP/1.1 长连接和队头阻塞；HTTP/2 多路复用；HTTP/3 与 QUIC | 高频 | [MDN HTTP 演进](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Evolution_of_HTTP)、[MDN HTTP/1.x 连接管理](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Connection_management_in_HTTP_1.x) |
| 网络-HTTP-04 | HTTPS / TLS 握手过程；证书链怎么验证；对称和非对称加密各用在哪 | 高频 | [MDN TLS](https://developer.mozilla.org/en-US/docs/Glossary/TLS)、[RFC 8446](https://www.rfc-editor.org/rfc/rfc8446) |
| 网络-HTTP-05 | Cookie、Session 和 Token；`HttpOnly`/`Secure`/`SameSite` | 高频 | [MDN Cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies)、[MDN Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie) |
| 网络-HTTP-06 | HTTP 缓存：`Cache-Control`、`ETag`、条件请求和 304 | 低频 | [MDN HTTP 缓存](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching)、[MDN 条件请求](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Conditional_requests) |
| 网络-HTTP-07 | 同源策略和 CORS；预检请求什么时候发 | 高频 | [MDN CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS) |
| 网络-综合-01 | 从输入 URL 到页面显示发生了什么（DNS、TCP、TLS、HTTP、渲染） | 高频 | [MDN DNS](https://developer.mozilla.org/en-US/docs/Glossary/DNS)、[MDN HTTP 概览](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) |
| 网络-实时-01 | 轮询、长轮询、SSE、WebSocket 的区别；LLM 流式输出为什么常用 SSE | 低频 | [MDN 协议升级](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Protocol_upgrade_mechanism)、[FastAPI SSE](https://fastapi.tiangolo.com/tutorial/server-sent-events/)、[FastAPI WebSockets](https://fastapi.tiangolo.com/advanced/websockets/) |

## 操作系统

| 题号 | 要掌握的内容 | 默认 | 资料 |
|---|---|---|---|
| OS-进程-01 | 进程和线程的区别；上下文切换的开销；协程为什么更轻 | 高频 | [OSTEP 进程](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf)、[OSTEP 线程](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf) |
| OS-进程-02 | 进程间通信方式（管道、共享内存、消息队列、socket、信号） | 低频 | [multiprocessing](https://docs.python.org/3/library/multiprocessing.html)、[OSTEP 进程 API](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-api.pdf) |
| OS-同步-01 | 竞态条件、临界区；锁、信号量、条件变量；死锁四个必要条件和预防 | 高频 | [OSTEP 锁](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks.pdf)、[OSTEP 并发 bug](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf) |
| OS-内存-01 | 虚拟内存、分页、缺页中断；为什么进程之间内存隔离 | 高频 | [OSTEP 地址空间](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-intro.pdf)、[OSTEP 分页](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-paging.pdf) |
| OS-IO-01 | 文件描述符；五种 IO 模型；select / poll / epoll 的区别 | 高频 | [OSTEP 事件并发](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-events.pdf)、[selectors](https://docs.python.org/3/library/selectors.html) |
| OS-调度-01 | CPU 调度的基本思路；CPU 密集任务为什么会拖慢同一事件循环里的其他请求 | 低频 | [OSTEP 调度](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched.pdf) |

## 认证与 Web 安全

| 题号 | 要掌握的内容 | 默认 | 资料 |
|---|---|---|---|
| 安全-密码-01 | 密码为什么要用慢哈希（Argon2/bcrypt）而不是 SHA-256；盐的作用；哈希的 CPU 开销对服务的影响 | 高频 | [OWASP 密码存储](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) |
| 安全-令牌-01 | JWT 结构（header.payload.signature）；签名不等于加密；`exp`/`sub`；HS256 和 RS256 | 高频 | [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519)、[OWASP JWT](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html) |
| 安全-令牌-02 | JWT 无状态带来的问题：改密码 / 登出后旧 token 还能用；刷新令牌、黑名单、`token_version` 各自的取舍 | 高频 | [OWASP JWT](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html)、[OWASP 会话管理](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) |
| 安全-认证-01 | Session 认证 vs Token 认证；OAuth2 是授权协议不是认证协议；几种授权流程 | 低频 | [RFC 6749](https://www.rfc-editor.org/rfc/rfc6749)、[OWASP 认证](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) |
| 安全-认证-02 | 忘记密码流程怎么设计：一次性令牌、过期、只存哈希、防用户枚举（响应内容和**响应时间**） | 高频 | [OWASP 忘记密码](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html) |
| 安全-授权-01 | 越权（IDOR）：只校验登录不校验归属会怎样；在哪一层做归属检查 | 高频 | [OWASP IDOR](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html)、[OWASP 授权](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) |
| 安全-注入-01 | SQL 注入原理；ORM / 参数化为什么能防；XSS（存储型）与模板自动转义；CSRF 与 Bearer token 的关系 | 高频 | [OWASP SQL 注入](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)、[OWASP XSS](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)、[OWASP CSRF](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) |
| 安全-上传-01 | 文件上传：大小限制在哪一层做、为什么不能先整个读进内存；校验文件类型；重新编码图片的意义 | 低频 | [OWASP 文件上传](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)、[FastAPI 请求体大小限制](https://fastapi.tiangolo.com/advanced/request-body-limits/) |
| 安全-防护-01 | 限流和防暴力破解（登录、忘记密码接口）；常见限流算法（固定窗口、滑动窗口、令牌桶） | 高频 | [OWASP 拒绝服务](https://cheatsheetseries.owasp.org/cheatsheets/Denial_of_Service_Cheat_Sheet.html)、[OWASP 认证](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) |

## 工程实践

| 题号 | 要掌握的内容 | 默认 | 资料 |
|---|---|---|---|
| 工程-测试-01 | pytest：fixture、参数化、mock；单元测试和集成测试分别测什么；测数据库代码怎么隔离 | 高频 | [pytest 文档](https://docs.pytest.org/en/stable/)、[FastAPI 测试数据库](https://fastapi.tiangolo.com/how-to/testing-database/) |
| 工程-日志-01 | logging 的层级结构；结构化日志；日志里不能出现什么（密码、token） | 低频 | [logging HOWTO](https://docs.python.org/3/howto/logging.html)、[OWASP 日志](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) |
| 工程-可观测-01 | 指标、日志、链路追踪；线上接口变慢怎么排查 | 低频 | [FastAPI OpenTelemetry](https://fastapi.tiangolo.com/advanced/opentelemetry/) |
| 工程-容器-01 | Docker 镜像分层、多阶段构建；容器里跑 Uvicorn 的注意事项 | 低频 | [FastAPI Docker](https://fastapi.tiangolo.com/deployment/docker/)、[OWASP Docker 安全](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html) |
| 工程-依赖-01 | 虚拟环境、锁文件（`uv.lock`）的作用；可复现构建 | 低频 | [FastAPI 虚拟环境](https://fastapi.tiangolo.com/virtual-environments/) |

---

# 可选模块（用户选了才学）

## Redis

| 题号 | 要掌握的内容 | 默认 | 资料 |
|---|---|---|---|
| Redis-基础-01 | 为什么快；单线程模型和 IO 线程；常用数据结构及典型用途 | 高频 | [Redis 数据类型](https://redis.io/docs/latest/develop/data-types/) |
| Redis-缓存-01 | Cache-Aside 读写流程；先更新库还是先删缓存；缓存和数据库的一致性 | 高频 | [Redis 客户端缓存](https://redis.io/docs/latest/develop/reference/client-side-caching/) |
| Redis-缓存-02 | 缓存穿透、击穿、雪崩各自的原因和解法 | 高频 | （官方无专页，按通用知识出题，纠错时要求用户说清楚机制） |
| Redis-内存-01 | 过期删除策略；内存淘汰策略（LRU / LFU） | 高频 | [Redis 键空间与过期](https://redis.io/docs/latest/develop/using-commands/keyspace/)、[Redis 淘汰策略](https://redis.io/docs/latest/develop/reference/eviction/) |
| Redis-持久化-01 | RDB 和 AOF 的区别与取舍 | 低频 | [Redis 持久化](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/) |
| Redis-应用-01 | 分布式锁：`SET NX PX`、释放锁为什么要校验 value、锁过期了业务还没完怎么办 | 高频 | [Redis 分布式锁](https://redis.io/docs/latest/develop/clients/patterns/distributed-locks/) |
| Redis-应用-02 | 限流（计数器 / 滑动窗口用 ZSET）；排行榜；事务 `MULTI` 和 pipeline 的区别 | 低频 | [Redis 事务](https://redis.io/docs/latest/develop/using-commands/transactions/)、[Redis pipeline](https://redis.io/docs/latest/develop/using-commands/pipelining/) |
| Redis-高可用-01 | 主从复制、哨兵、集群的区别 | 低频 | [Redis 复制](https://redis.io/docs/latest/operate/oss_and_stack/management/replication/)、[Redis 哨兵](https://redis.io/docs/latest/operate/oss_and_stack/management/sentinel/) |

## 异步任务与消息队列

| 题号 | 要掌握的内容 | 默认 | 资料 |
|---|---|---|---|
| 队列-基础-01 | 为什么要用任务队列（解耦、削峰、重试）；Celery / RQ / arq 的基本架构（broker、worker、结果后端） | 高频 | [Celery 入门](https://docs.celeryq.dev/en/stable/getting-started/introduction.html) |
| 队列-可靠-01 | 至少一次、至多一次；消费幂等怎么做；重试和死信 | 高频 | [Celery 任务](https://docs.celeryq.dev/en/stable/userguide/tasks.html) |
| 队列-一致-01 | 「写库 + 发消息」的双写问题；事务发件箱（Outbox）模式 | 低频 | [system-design-primer 异步](https://github.com/donnemartin/system-design-primer#asynchronism) |

## AI 应用工程（LLM / RAG / Agent）

| 题号 | 要掌握的内容 | 默认 | 资料 |
|---|---|---|---|
| AI-LLM-01 | token、上下文窗口、temperature；按 token 计费；流式输出怎么实现 | 高频 | [Claude 工具使用概览](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)、[FastAPI SSE](https://fastapi.tiangolo.com/tutorial/server-sent-events/) |
| AI-LLM-02 | 调用 LLM API 的工程问题：超时、重试与退避、限流、并发上限、成本控制、结果缓存 | 高频 | [Claude 工具使用概览](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) |
| AI-LLM-03 | 结构化输出：让模型返回 JSON、用 Pydantic 校验、失败怎么兜底 | 低频 | [Claude 工具使用概览](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) |
| AI-RAG-01 | RAG 解决什么问题；完整链路：切块 → 向量化 → 存储 → 检索 → 拼 prompt → 生成 | 高频 | [RAG 原论文](https://arxiv.org/abs/2005.11401)、[Anthropic Contextual Retrieval](https://www.anthropic.com/engineering/contextual-retrieval) |
| AI-RAG-02 | embedding 与相似度（余弦、内积、L2）；切块大小和重叠怎么选；切块丢上下文的问题 | 高频 | [Anthropic Contextual Retrieval](https://www.anthropic.com/engineering/contextual-retrieval)、[pgvector 查询](https://github.com/pgvector/pgvector#querying) |
| AI-RAG-03 | 向量索引：精确检索 vs 近似检索；HNSW 和 IVFFlat 的原理和参数；带过滤条件的向量检索 | 高频 | [pgvector HNSW](https://github.com/pgvector/pgvector#hnsw)、[pgvector IVFFlat](https://github.com/pgvector/pgvector#ivfflat)、[pgvector 过滤](https://github.com/pgvector/pgvector#filtering)、[HNSW 论文](https://arxiv.org/abs/1603.09320) |
| AI-RAG-04 | 混合检索（BM25 + 向量）；重排（rerank）；为什么纯向量检索会漏关键词 | 高频 | [Anthropic Contextual Retrieval](https://www.anthropic.com/engineering/contextual-retrieval)、[pgvector 混合检索](https://github.com/pgvector/pgvector#hybrid-search) |
| AI-RAG-05 | RAG 怎么评估（检索召回、答案忠实度）；幻觉从哪来、怎么降 | 高频 | [Anthropic Contextual Retrieval](https://www.anthropic.com/engineering/contextual-retrieval) |
| AI-Agent-01 | workflow 和 agent 的区别；agent 循环（模型 → 工具调用 → 结果 → 再推理）；几种常见编排模式 | 高频 | [Anthropic Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) |
| AI-Agent-02 | 工具调用（function calling）的协议；工具描述怎么写；工具出错怎么回传 | 高频 | [Claude 工具使用概览](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) |
| AI-Agent-03 | MCP 是什么、解决什么问题；host / client / server；tools、resources、prompts；传输方式 | 高频 | [MCP 规范](https://modelcontextprotocol.io/specification/2025-11-25)、[MCP 工具](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) |
| AI-Agent-04 | 上下文工程与记忆：上下文为什么会「腐烂」；短期记忆、长期记忆、摘要压缩、外部笔记 | 高频 | [Anthropic 上下文工程](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) |
| AI-安全-01 | 提示注入（直接 / 间接）；RAG 文档里的恶意指令；工具权限最小化 | 高频 | [OWASP LLM 提示注入](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) |

## Transformer 原理

| 题号 | 要掌握的内容 | 默认 | 资料 |
|---|---|---|---|
| 模型-结构-01 | 自注意力的计算（Q、K、V，缩放点积，softmax）；为什么要除以 √d | 高频 | [Attention Is All You Need](https://arxiv.org/abs/1706.03762)、[图解 Transformer](https://jalammar.github.io/illustrated-transformer/) |
| 模型-结构-02 | 多头注意力；位置编码；残差和 LayerNorm；encoder-only / decoder-only 的区别 | 高频 | [Attention Is All You Need](https://arxiv.org/abs/1706.03762)、[图解 Transformer](https://jalammar.github.io/illustrated-transformer/) |
| 模型-推理-01 | 自回归生成；KV cache 为什么能加速；注意力的平方复杂度和长上下文的代价 | 高频 | [Anthropic 上下文工程](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)、[Attention Is All You Need](https://arxiv.org/abs/1706.03762) |
| 模型-推理-02 | 分词（BPE）；temperature / top-p 采样 | 低频 | [BPE 分词论文](https://arxiv.org/abs/1508.07909) |

## 系统设计

| 题号 | 要掌握的内容 | 默认 | 资料 |
|---|---|---|---|
| 设计-基础-01 | 性能 vs 可扩展性；延迟 vs 吞吐；CAP 与一致性模式 | 高频 | [system-design-primer](https://github.com/donnemartin/system-design-primer#performance-vs-scalability) |
| 设计-扩展-01 | 负载均衡、反向代理、无状态服务；水平扩展时 JWT / Session 怎么办 | 高频 | [system-design-primer 负载均衡](https://github.com/donnemartin/system-design-primer#load-balancer) |
| 设计-扩展-02 | 数据库扩展：读写分离、分库分表、反范式；缓存放在哪几层 | 高频 | [system-design-primer 数据库](https://github.com/donnemartin/system-design-primer#database)、[system-design-primer 缓存](https://github.com/donnemartin/system-design-primer#cache) |
| 设计-业务-01 | 设计一个博客 / 信息流：分页、计数（点赞数）、热点内容、搜索 | 高频 | [system-design-primer](https://github.com/donnemartin/system-design-primer#system-design-interview-questions-with-solutions) |
| 设计-业务-02 | 幂等设计：重复提交、重试、幂等键 | 高频 | [MDN 幂等](https://developer.mozilla.org/en-US/docs/Glossary/Idempotent) |
