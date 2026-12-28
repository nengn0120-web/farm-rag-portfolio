# Kira（梁如洁）核心项目经历（STAR 结构）

## 项目 1：易销（Yixiao）多租户企业级 SaaS 进销存与供应链平台
- **定位**：企业级商业化核心项目（全栈开发，Java 后端为主、Vue 3 前端为辅）
- **技术栈**：
  - 后端：Java 8、Spring Boot 2.7、Maven 多模块、MyBatis-Plus / MyBatis XML、MySQL 多租户分库、Druid、Redis、JWT、Knife4j
  - 前端：Vue 3、TypeScript、Vite 6、Vitest、`jsbarcode`、`qrcode`、`pinyin-pro`
- **S（背景 Situation）**：
  面向多门店、多仓库商贸企业（尤其是服饰批零行业）的 SaaS 进销存 ERP 系统，以“来源需求账、库存承诺账、财务生效账”三账分离为核心，需要覆盖商品主数据、采购、销售、仓储库存到财务结算与毛利报表的全链路闭环。
- **T（任务 Task）**：
  承担核心业务模块的端到端全栈交付，重点解决多租户数据隔离防串库、细粒度权限管控、高并发交易写路径一致性以及高频业务迭代下的研发效能与质量保障。
- **A（架构与行动 Action）**：
  1. 多租户与四维权限治理：落地“平台库 + 租户独立库”双层动态数据源架构，结合 JWT 与平台元数据建立可信租户路由，规范异步及定时任务中的 `ThreadLocal` 上下文清理以防串库；构建接口级（`@RequiresPermission`）、菜单操作级、数据范围级（门店/仓库 `DataScope`）与字段级（独立响应投影隐藏成本等敏感字段）四层安全边界。
  2. 高一致性交易与并发控制：负责采购入库、销售出库、库存流水及来源单据转单等核心写路径；通过 `@Transactional` 事务、乐观锁版本号与状态机防重校验，精准控制“待确认/已确认”转单数量迁移，杜绝并发重复扣减与脏写。
  3. 多门店价格中心与业财核算：实现按门店隔离的多维定价体系（基础价、等级价、客户专属价），基于门店专属仓库权威余额完成加权平均成本核算与跨店调拨锁价复核；打通应收应付、收付款结算，并结合 Redis 缓存优化台账与毛利报表查询。
  4. 全栈交付与 AI 提效：基于 Vue 3 + TS + Vite 复用轻量化自研组件，集成条码/二维码打印（`jsbarcode`、`qrcode`）与拼音检索（`pinyin-pro`）；引入 Codex、Gemini 配合前后端 `AGENTS.md` 规范辅助生成样板代码、版本化 SQL 迁移及 Maven/Vitest 单测，以“Diff 审查 + 自动化测试”兜底质量。
- **R（结果 Result）**：
  稳定支撑多租户生产环境下的核心交易与业财核算链路，缩短常规业务模块的研发与联调周期，保障高频迭代期间的数据一致性与线上稳定性。

## 项目 2：制造业企业级 Agent
- **定位**：公司级 To B AI 应用项目（个人职责：主要负责插件开发）
- **标签**：To B Agent、制造业、ERP/CPQ 集成、Computer Use、插件开发
- **S（背景 Situation）**：
  制造业企业日常业务往往分散在 ERP、CPQ 等多个核心系统中，业务人员存在大量跨系统查询与重复手工操作痛点。
- **T（任务 Task）**：
  作为项目成员主要负责插件开发，让 Agent 除了常规业务问答与 Computer Use 能力外，还能安全、可靠地接入企业实际使用的 ERP、CPQ 等核心业务系统执行真实操作。
- **A（行动 Action）**：
  围绕制造业实际业务场景设计并开发企业级系统对接插件，将自然语言意图转化为结构化、可控的业务系统操作能力。
- **R（结果与公开边界 Result & Boundary）**：
  持续推进插件能力在真实业务场景中落地，帮助业务人员减少跨系统重复操作。
  *公开边界说明*：本项目涉及公司与制造业客户实际业务流程，不披露未授权的客户名称、内部源码、具体对接参数或业务量化指标；如访客想交流企业级 Agent 插件架构思路，引导通过微信二维码或邮箱私下聊。

## 项目 3：ShortVerse-AI（个人开源探索）
- **定位**：个人开源探索 · To C 出海 AI 竖屏短剧平台 MVP
- **GitHub**：https://github.com/nengn0120-web/ShortVerse-AI
- **技术栈**：React 18、TypeScript、Vite、Tailwind CSS、Zustand；Java 21、Spring Boot 3、MyBatis-Plus、`WebClient`、`SseEmitter`、PostgreSQL 16（`pgvector`）、Redis 7、DeepSeek / 智谱 LLM、Python `faster-whisper` ASR、Nginx 1.27
- **S（背景 Situation）**：
  面向出海场景探索 To C 竖屏短剧观影与付费变现闭环，以及 AI 出海本地化字幕产线，并针对 2C4G 轻量云服务器做内存与部署优化。
- **T（任务 Task）**：
  独立完成前后端分离全栈搭建，重点攻克并发付费解锁防扣重、SSE 流式本地化防缓冲/防泄漏、AI 语义搜剧降级与 0.01 秒级多语种字幕复用。
- **A（架构与行动 Action）**：
  1. 四层防并发付费解锁：`@Transactional` 事务 + `unlock_record` 唯一约束 + `user_account.version` 乐观锁 + 数据库 `CHECK(coin_balance >= 0)`，实测高并发重复解锁仅扣费一次。
  2. SSE 流式出海改写与防泄漏：后端用 `WebClient` + `SseEmitter` 在完成/超时/异常回调中显式 `dispose()` 释放上游订阅；前端封装 `useSseStream`（`fetch` + `ReadableStream` + `AbortController`）；Nginx 对 `/api/ai/stream/` 关闭 `proxy_buffering`。
  3. AI 语义搜剧与字幕产线：结合 LLM 结构化重排（异常自动降级关键词匹配）与离线 Python `faster-whisper` ASR 提取精确时间戳，落库字幕实现访客观看 0 Token 消耗。
- **R（结果 Result）**：
  完整跑通游客鉴权、AI 调用日配额管控（`dailyLimit: 20`）、四层并发解锁防重、SSE 流式本地化与多语种字幕叠加，代码已开源在 GitHub。

## 项目 4：ai-geo-workbench（个人开源探索 · AI 数据采集与 GEO 监测分析工作台 MVP）
- **定位**：个人开源探索 · 零第三方依赖全栈 AI 分析与异常巡检工作台
- **GitHub**：https://github.com/nengn0120-web/ai-geo-workbench
- **技术栈**：Node.js 22（内置 `node:sqlite` + 原生 `fetch`，零第三方依赖）、SQLite、JavaScript / HTML / CSS、OpenAI 兼容接口（实测 DeepSeek `deepseek-chat`）
- **S / T（背景与任务）**：
  打通「数据接入 → 异步任务状态 → AI 结构化分析 → 证据溯源校验 → 异常巡检与幂等恢复」完整后端链路，解决大模型分析结果不可信与任务异常难追踪的问题。
- **A（架构与行动 Action）**：
  1. 双模式切换与可信性校验（Evidence Grounding）：支持 `Mock` 离线规则与 `Live` 真实大模型（OpenAI 兼容）切换；严格校验 Schema 完整性、逐字校验 `evidence_text` 为原文子串以及 `citation_urls` 来源一致，仅校验通过计入“有效完成”。
  2. 10 类异常自动巡检与幂等修复：识别采集失败、分析失败、运行卡住、排队超时、证据无法追溯、引用不符、重复执行、快照不一致等 10 类异常，异步执行补采/重解析/折叠重复/重建快照并持久化 `repair_log` 审计日志。
- **R（结果 Result）**：
  已用 DeepSeek `deepseek-chat` 完成真实 Live 解析实测，并通过端到端冒烟测试（`scripts/smoke.mjs`）验证一键修复后全部 144 个测试任务有效完成。

## 项目 5：farm-portfolio 个人主页与 RAG 数字分身（本站）
- **定位**：个人品牌网站 · 全栈与轻量 RAG 实践
- **GitHub**：https://github.com/nengn0120-web/farm-rag-portfolio
- **技术栈**：Vue 3、TypeScript、Vite、Python 3.11+、FastAPI、SSE、Nginx、Docker Compose
- **S / T（背景与任务）**：
  将个人简历、项目经历与视觉作品集融合成复古田园杂志风求职网站，并内置一个不瞎编、低成本、可部署在 2C4G 云服务器上的个人 RAG 数字分身。
- **A / R（方案与结果）**：
  采用纯文本 Markdown 知识库热加载 + FastAPI 异步转发 OpenAI 兼容协议 SSE 流，内置 4 类防幻觉分级兜底与 5 层防 Token 过量消耗策略，配合 Docker Compose + Nginx 轻量化部署，实现高准确率、低内存占用的流式问答体验。

## 备选项目：基于 Spring Boot + Vue 3 的医院预约挂号系统实现与测试（Vibe Coding 工程实践）
- **定位**：AI 协同开发（Vibe Coding）工程化实验田（负责开发与全流程测试）
- **技术栈**：Spring Boot 3.3.2、MyBatis-Flex、MySQL 8.0、Redis、Vue 3（Pinia + Vue Router）、Element Plus、AES+RSA 混合加密、AOP、Docker、Linux、Jenkins、Claude Code + Trae + DeepSeek
- **S / T（背景与任务）**：
  以医院预约挂号场景作为 Vibe Coding 工程化实验田，验证 AI 协同研发在复杂业务建模、安全合规、高并发与自动化测试中的落地方法。
- **A（行动 Action）**：
  1. AI 协同工作流：使用 Trae 拆解 6 大模块 / 13 张表，通过 Claude Code 小步迭代生成核心代码，人工逐行 Review 并加固行锁与事务隔离；借助 AI 辅助生成单元测试与接口测试；使用 Jenkins + Docker 构建 CI/CD 流水线。
  2. 安全与性能：落地 AES + RSA 混合加密 + Token + AOP 全操作日志审计；基于 Redis 实现 IP 级接口限流与热点缓存；实现单日/批量排班自动化以及前端无限滚动、图片懒加载与 Pinia 状态持久化。
- **R（量化结果 Result）**：
  - 核心接口测试覆盖率达到 **85%+**；
  - 支撑 **500+** 并发请求稳定运行；
  - 医生排班耗时从 **15 分钟降至 2 分钟以内**。
