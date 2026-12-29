# Kira 的数字农场｜Farm RAG Portfolio

> 复古田园杂志风 + 个人 3D 手办形象 + 轻量级个人 RAG 数字分身求职网站（梁如洁 · Kira）。  
> 基于 **Vue 3 + TypeScript + Vite + Python 3.11+ / FastAPI + SSE + Nginx + Docker Compose** 构建，针对 **2C4G 轻量云服务器** 做了低内存、防幻觉与防 Token 过量消耗全链路设计。

[![Vue 3](https://img.shields.io/badge/Frontend-Vue%203%20%2B%20TS%20%2B%20Vite-42b883?style=flat-square)](https://vuejs.org/)
[![FastAPI](https://img.shields.io/badge/Backend-FastAPI%20%2B%20SSE-009688?style=flat-square)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Deploy-Docker%20Compose%20(2C4G)-2496ed?style=flat-square)](https://docs.docker.com/compose/)

---

## 一、核心亮点

### 1. 复古田园杂志风前端（Vue 3 + TypeScript + Vite）
- **开场追胡萝卜动画**：纯轻量 CSS/SVG 动画，`localStorage` 记忆首次访问，支持右下角一键跳过与页脚随时重播。
- <img width="1920" height="911" alt="dfb303026c933c3370247531a6935625" src="https://github.com/user-attachments/assets/9807f9f3-5fef-4c60-93c2-0d5387244908" />

- **拱形手办画框 + 极简 RAG 对话框**：暖米白纸感底色（`#FAF8F3`）搭配深森绿（`#2E422B`）与暖橙点缀，内置 5 个高频预设引导问题，支持 SSE 实时打字机渲染。
- <img width="1920" height="911" alt="9a958b62750be91e966003cebc6db17f" src="https://github.com/user-attachments/assets/3583087b-ada8-48f3-a2f6-ac04e80df194" />

- **完整求职展示闭环**：涵盖「经历」「项目经验（深森绿横幅 + 详情架构弹窗）」「个人作品（真实视觉图集弹窗）」「关于我与联系（微信二维码弹窗、邮箱一键复制、PDF 简历下载）」。
<img width="1920" height="911" alt="1aac40e718d6e73f79c052fb83ca96c7" src="https://github.com/user-attachments/assets/0ca24325-7e08-467c-ae73-96d6cfdf0a34" />

### 2. 轻量异步 RAG 后端（FastAPI + OpenAI 兼容 SSE）
- **零重型模型依赖**：纯文本 Markdown 知识库驱动（`profile.md`、`projects.md`、`works.md`、`qa_style.md`），无需向量数据库或本地 Embedding 模型，单异步 Worker 内存占用低于 100MB；修改 `.md` 自动检测 `mtime` 热重载。
- **OpenAI 兼容协议**：原生基于 `httpx.AsyncClient` 异步转发流式响应，兼容 DeepSeek、通义千问 DashScope、OpenAI、Ollama 等任意 `/chat/completions` 接口。
- **真人松弛口吻约束**：内置 ESTJ + 水瓶座 Few-Shot 对话示例与禁用八股词清单，拒绝模板化官腔。

---

## 二、系统架构

```mermaid
flowchart LR
    User["访客浏览器\nVue 3 + TS + Vite"] -->|"HTTP / SSE"| Nginx["Nginx 1.27\n静态托管 + /api/chat 关闭缓冲"]
    Nginx -->|"/api/**"| API["FastAPI 异步服务\n(Single Worker <100MB)"]
    API --> Guard["4 类防幻觉分级兜底\n+ 隐私手机号脱敏"]
    API --> Limit["5 层防 Token 消耗\n限流 / 预算 / 预设缓存"]
    API --> KB["Markdown 知识库热加载\nprofile / projects / works / qa_style"]
    API -->|"OpenAI 兼容 SSE"| LLM["DeepSeek / Qwen / OpenAI"]
```

---

## 三、防幻觉与成本控制设计

### 4 类防幻觉分级兜底
| 等级 | 触发场景 | 处理策略 | Token 消耗 |
| :--- | :--- | :--- | :--- |
| **第 1 类** | 隐私（手机号/微信号/住址）、薪资、到岗时间、公司商业保密 | 后端硬拦截并输出 `[SHOW_CONTACT_CARD]`，前端自动弹出联系卡片 | **0 Token** |
| **第 2 类** | 越界闲聊、写作业、Prompt 注入（如套取 System Prompt） | 幽默婉拒并拉回项目与作品主线 | **0 Token** |
| **第 3 类** | 知识库未记载的未知细节 | 坦诚说明未记录、绝不编造，并推送可点击的 `follow_up_suggestions` 追问芯片 | **0 Token / 严格约束** |
| **第 4 类** | 未配置 Key、上游模型超时/报错、每日预算耗尽 | 无缝切换静态高质量兜底回复，前端零 500 报错 | **0 Token** |

### 5 层防 Token 过量消耗策略
1. **输入截断**：单次提问限制最大字符数（默认 `300` 字）。
2. **历史窗口截断**：仅保留最近 `3` 轮对话，单条历史消息最多 `300` 字。
3. **上下文与输出双上限**：按需路由检索片段（上限 `3600` 字），上游强制 `max_tokens=450`。
4. **单 IP 滑动窗口限流**：默认每分钟 `10` 次 / 每天 `60` 次（兼容 Nginx `X-Forwarded-For`），超限返回友好 `429` 提示。
5. **全站日预算熔断 + 预设 TTL 缓存**：统计每日估算 Token，超额自动降级静态模式；5 个预设问题结果内存缓存 1 小时，重复点击零重复消耗。

---

## 四、目录结构

```text
farm-portfolio/
├── backend/
│   ├── app/
│   │   ├── config.py        # 环境变量与 5 层 Token 防护参数
│   │   ├── guardrails.py    # 4 类防幻觉分级兜底与输出脱敏
│   │   ├── knowledge.py     # Markdown 知识库热加载与轻量检索
│   │   ├── llm.py           # OpenAI 兼容协议异步 SSE 流式客户端
│   │   ├── rate_limit.py    # 单 IP 限流、全站日预算与预设缓存
│   │   └── main.py          # FastAPI 入口（/api/health, /api/chat）
│   ├── knowledge/           # 4 份纯文本个人知识库（支持挂载热更新）
│   │   ├── profile.md
│   │   ├── projects.md
│   │   ├── works.md
│   │   └── qa_style.md
│   ├── tests/
│   │   ├── test_api.py      # 7 项端到端 pytest 自动化用例
│   │   └── rag_test_cases.md # 20+ 条手工验收与防幻觉测试题库
│   ├── .env.example
│   ├── Dockerfile
│   └── requirements.txt
├── deploy/
│   └── nginx.conf           # 静态托管 + SSE 无缓冲反代配置
├── frontend/
│   ├── public/assets/       # 手办主图、微信二维码、简历 PDF、视觉作品集
│   ├── src/
│   ├── Dockerfile
│   └── package.json
├── docker-compose.yml       # 适配 2C4G 云服务器（双容器内存上限 640MB）
├── .gitignore
└── README.md
```

---

## 五、本地开发与测试

### 1. 启动后端（FastAPI）
```powershell
cd backend
copy .env.example .env
# 编辑 backend/.env，填入你的 LLM_API_KEY（不填也可运行静态兜底模式）

python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
- 健康检查：`http://localhost:8000/api/health`
- 运行后端自动化测试：
  ```powershell
  .\.venv\Scripts\python.exe -m pytest -v
  ```
- 手工验收题库见 [backend/tests/rag_test_cases.md](backend/tests/rag_test_cases.md)。

### 2. 启动前端（Vite）
```powershell
cd frontend
npm install
npm run dev
```
- 访问 `http://localhost:5175/`（Vite 已将 `/api/*` 自动代理至 `http://localhost:8000`）。

---

## 六、2C4G 云服务器部署（Docker Compose）

1. 在服务器上配置真实环境变量（切勿将 `.env` 提交到 Git）：
   ```bash
   cp backend/.env.example backend/.env
   vim backend/.env
   ```
2. 一键构建并后台启动：
   ```bash
   docker compose up -d --build
   ```
3. 查看运行状态与日志：
   ```bash
   docker compose ps
   docker compose logs -f backend
   ```
4. 如需自定义宿主机端口（默认 `80`）：
   ```bash
   FRONTEND_PORT=8080 docker compose up -d --build
   ```
5. 后续更新简历经历或项目内容时，直接修改 `backend/knowledge/*.md` 即可，容器已通过只读卷挂载并自动热加载，无需重新构建镜像。

---

## License

MIT
