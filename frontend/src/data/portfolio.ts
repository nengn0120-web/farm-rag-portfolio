export interface PresetPrompt {
  key: string
  emoji: string
  label: string
  variant: 'sage' | 'mustard'
}

export interface ExperienceItem {
  id: string
  period: string
  title: string
  organization: string
  tags: Array<{ label: string; variant: 'sage' | 'mustard' }>
  summary: string
  highlights: string[]
  detailText: string
  askPrompt: string
}

export interface ProjectItem {
  id: string
  title: string
  badge: string
  tags: Array<{ label: string; variant: 'sage' | 'mustard' }>
  summary: string
  thumbnailType: 'yixiao' | 'agent' | 'shortverse'
  githubUrl?: string
  demoUrl?: string
  architecture: string[]
  challenges: string
  outcomes: string
  askPrompt: string
}

export interface WorkGalleryImage {
  src: string
  caption: string
}

export interface WorkItem {
  id: string
  title: string
  category: string
  summary: string
  coverImage: string
  gallery: WorkGalleryImage[]
  detailText: string
  specs: string[]
  askPrompt: string
}

export const SITE_PROFILE = {
  siteName: 'Kira 的数字农场',
  siteSub: "KIRA'S FARM",
  ownerName: '梁如洁 · Kira',
  signpostTitle: '数字分身 ·',
  signpostName: '梁如洁 · Kira',
  heroTitle: '你好，我是 Kira（梁如洁）',
  heroSubtitle: '写后端与 AI 应用的全栈工程师，也热爱策划写真、运动与一切有美感的东西。',
  welcomeBubble:
    '嗨！我是 Kira 的数字分身。想在 1 分钟内了解我的全栈/AI 项目、跨界经历，或者聊聊健身和摄影审美？直接点下方问题，或随便问我～',
  aboutBio:
    '我是梁如洁（Kira），杭州人，2004 年生，水瓶座 ESTJ。高中读的是数字媒体（熟练使用 PS/PR/AE），本科进入宁波工程学院学习网络工程，如今在杭州易孵科技担任全栈开发工程师，重心放在后端架构与 AI 应用的工程化落地。工程世界之外，我保持着每周 4–5 练的健身习惯，也喜欢打羽毛球、骑行，以及结合季节与场景策划个人写真、用 AI 延展视觉表达。',
  hobbies: [
    '健身（一周4-5练）',
    '羽毛球（校赛女双冠军）',
    '骑行',
    '写真选题策划与模特',
    'AI 视觉二创（Gemini 生图/视频）',
  ],
  email: '2786457090@qq.com',
  wechatQrUrl: '/assets/wechat-qr.jpg',
  githubUrl: 'https://github.com/nengn0120-web',
  resumeUrl: '/assets/Farm-Resume-全栈开发.pdf',
}

export const PRESET_PROMPTS: PresetPrompt[] = [
  {
    key: 'intro',
    emoji: '👋',
    label: '1分钟快速了解我',
    variant: 'sage',
  },
  {
    key: 'hardest_project',
    emoji: '🛠️',
    label: '我做过最硬核的项目',
    variant: 'mustard',
  },
  {
    key: 'edu_stack',
    emoji: '🎓',
    label: '教育背景 & 技术栈',
    variant: 'sage',
  },
  {
    key: 'works_taste',
    emoji: '🎨',
    label: '个人作品 & 审美偏好',
    variant: 'mustard',
  },
  {
    key: 'hobbies',
    emoji: '🥕',
    label: '代码以外，我平时做什么？',
    variant: 'sage',
  },
]

export const EXPERIENCES: ExperienceItem[] = [
  {
    id: 'exp-yifu-fullstack',
    period: '2026.6 — 至今',
    title: '全栈开发工程师',
    organization: '杭州易孵科技有限公司',
    tags: [
      { label: '全栈开发', variant: 'sage' },
      { label: 'SaaS ERP', variant: 'mustard' },
      { label: 'AI 辅助研发', variant: 'mustard' },
      { label: '企业级 Agent', variant: 'sage' },
    ],
    summary:
      '负责核心 SaaS 进销存产品「易销管家」的端到端迭代（Java 后端为主、Vue 3 前端为辅），同步参与公司「制造业企业级 Agent」项目并负责插件开发。',
    highlights: [
      '核心产品全栈研发：围绕服饰批零行业“来源需求账、库存承诺账、财务生效账”三账分离核心，持续重构多租户隔离、四维权限、交易履约与业财核算模块。',
      '研发效能与规范建设：主导引入 Codex、Gemini 等 AI 辅助研发工具，沉淀前后端 AGENTS.md 工程规范与组件复用标准，缩短常规业务模块研发与联调周期。',
      '质量兜底与 AI 拓展：把控版本化 SQL 迁移审查、Maven/Vitest 单测与线上排障，同时参与制造业企业级 Agent 项目的插件开发。',
    ],
    detailText:
      '在杭州易孵科技的工作让我把扎实的企业级后端工程能力与前沿 AI 应用落地真正结合起来：既能稳住多租户 ERP 复杂交易链路的数据一致性，也能用 AI 工具规范研发流程并落地 To B Agent 插件。',
    askPrompt: '可以展开聊聊你在杭州易孵科技做「易销管家」全栈研发和沉淀 AGENTS.md 工程规范的经验吗？',
  },
  {
    id: 'exp-nbut-neteng',
    period: '2022.9 — 2026.6',
    title: '网络工程 · 工学学士',
    organization: '宁波工程学院（本科）',
    tags: [
      { label: 'ACM 一等奖', variant: 'mustard' },
      { label: '挑战杯 / 互联网+', variant: 'sage' },
      { label: '校优秀毕业生', variant: 'sage' },
    ],
    summary:
      '系统修读计算机网络、数据库、数据结构、Java 应用开发、Python 与人工智能等核心课程；兼顾算法竞赛、科研创新与羽毛球校赛女双冠军。',
    highlights: [
      '竞赛与学业荣誉：校 ACM 比赛一等奖、挑战杯校赛二等奖、互联网+ 校赛二等奖。',
      '综合表现：校优秀毕业生、优秀学生干部 × 4、校二等奖学金 × 2、校三等奖学金 × 1。',
      '校园运动：羽毛球校赛女双冠军，在紧张的工程学习之外始终保持高能量的运动节奏。',
    ],
    detailText:
      '大学四年打下了系统的计算机与网络工程底座，从算法竞赛的严谨思维，到数据库、并发与全栈项目的亲手落地，让我具备了快速拆解复杂问题并高质量交付的能力。',
    askPrompt: '可以介绍一下你在宁波工程学院的教育背景，以及核心技术栈是怎么积累起来的吗？',
  },
  {
    id: 'exp-linping-media',
    period: '2019 — 2022',
    title: '数字媒体专业',
    organization: '临平职业高级中学',
    tags: [
      { label: 'PS / PR / AE', variant: 'mustard' },
      { label: '杭州市二等奖', variant: 'sage' },
      { label: '视觉审美底座', variant: 'sage' },
    ],
    summary:
      '系统学习数字媒体与视觉设计，获杭州市数媒技能比赛二等奖、校优秀毕业生，奠定了平面审美、排版构图与后期制作的跨界底色。',
    highlights: [
      '熟练掌握 PS / PR / AE，建立扎实的色彩层级、构图排版与画面节奏感。',
      '获杭州市数媒技能比赛二等奖与校优秀毕业生。',
      '这段数字媒体经历成为我“懂审美的工程师”标签的起点，直接反哺前端交互与个人视觉二创。',
    ],
    detailText:
      '从数字媒体走到网络工程，再到如今的全栈与 AI 应用落地，这段跨界经历让我看产品时不仅关注代码与架构，也天然在意页面的留白、质感与情绪表达。',
    askPrompt: '从高中数字媒体跨界到本科网络工程和全栈开发，这段经历给你带来了哪些独特的优势？',
  },
]

export const PROJECTS: ProjectItem[] = [
  {
    id: 'proj-yixiao',
    title: '易销（Yixiao）多租户企业级 SaaS 进销存平台',
    badge: '商业化核心项目',
    tags: [
      { label: 'Java 8', variant: 'sage' },
      { label: 'Spring Boot 2.7', variant: 'mustard' },
      { label: 'Vue 3 / TS', variant: 'sage' },
      { label: 'MySQL 多租户', variant: 'mustard' },
      { label: 'Redis', variant: 'sage' },
    ],
    summary:
      '面向多门店、多仓库商贸企业的 SaaS 进销存 ERP 系统，以“三账分离”为核心，实现商品、采销、仓储到业财毛利核算的全链路闭环与数据库级多租户隔离。',
    thumbnailType: 'yixiao',
    architecture: [
      '双层动态数据源多租户架构：“平台库 + 租户独立库”结合 JWT 与平台元数据路由，严格规范异步与定时任务中的 ThreadLocal 上下文清理以防串库。',
      '四维权限安全边界：接口级（@RequiresPermission）、菜单操作级、数据范围级（门店/仓库 DataScope）与字段级（独立响应投影控制成本等敏感字段）。',
      '高一致性交易写路径：基于 @Transactional 事务、乐观锁版本号与状态机防重校验，精准控制转单数量迁移与加权平均成本核算，并用 Redis 优化台账与毛利查询。',
    ],
    challenges:
      '多租户分库环境下既要杜绝异步线程串库和并发库存脏写，又要兼顾多门店差异化定价、跨店调拨锁价复核以及高频业务需求下的全栈迭代质量。',
    outcomes:
      '稳健落地四维权限治理与核心交易链路，同时基于 Vue 3 + Vite 集成条码打印与拼音检索，并引入 Codex/Gemini + AGENTS.md 规范与 Maven/Vitest 单测保障高频交付质量。',
    askPrompt: '能详细介绍一下「易销」多租户 SaaS 进销存平台里的双层数据源隔离、四维权限和并发乐观锁设计吗？',
  },
  {
    id: 'proj-mfg-agent',
    title: '制造业企业级 Agent',
    badge: '公司级 To B AI 项目',
    tags: [
      { label: 'To B Agent', variant: 'mustard' },
      { label: '制造业', variant: 'sage' },
      { label: 'ERP/CPQ 集成', variant: 'mustard' },
      { label: 'Computer Use', variant: 'sage' },
      { label: '插件开发', variant: 'sage' },
    ],
    summary:
      '面向制造业企业的 To B 智能 Agent 平台。除常规业务问答与 Computer Use 能力外，还能直接接入企业 ERP、CPQ 等核心业务系统执行真实操作，我主要负责插件开发。',
    thumbnailType: 'agent',
    architecture: [
      '企业级系统执行插件：围绕制造业高频业务场景开发可复用插件，让 Agent 能安全调用 ERP / CPQ 等业务系统能力。',
      '多能力协同：结合常规业务问答、Computer Use 与结构化插件执行，减少业务人员跨系统重复手工操作。',
      '权限与执行边界意识：在涉及真实业务系统写入的场景中注重参数校验与操作边界控制。',
    ],
    challenges:
      'To B 制造业系统链路长、规则严谨，核心难点在于将自然语言意图稳定转化为可靠、可控的业务系统插件调用（涉及公司与客户保密边界，公开页不展开具体客户流程与内部细节）。',
    outcomes:
      '持续推进企业级 Agent 插件能力落地，帮助业务团队减少跨系统重复操作；如对企业级 Agent 插件架构思路感兴趣，欢迎私下交流。',
    askPrompt: '关于你参与的「制造业企业级 Agent」项目，可以在公开边界内聊聊插件开发的定位与设计思路吗？',
  },
  {
    id: 'proj-shortverse',
    title: 'ShortVerse-AI（开源探索）',
    badge: '个人开源探索',
    tags: [
      { label: 'React 18', variant: 'sage' },
      { label: 'Spring Boot 3', variant: 'mustard' },
      { label: 'pgvector', variant: 'sage' },
      { label: 'Redis', variant: 'sage' },
      { label: 'DeepSeek API', variant: 'mustard' },
    ],
    summary:
      '面向出海场景的 To C AI 短剧平台 MVP 开源探索项目，覆盖游客鉴权、AI 调用日配额管控、并发解锁防重与 SSE 流式本地化等核心后端能力。',
    thumbnailType: 'shortverse',
    githubUrl: 'https://github.com/nengn0120-web/ShortVerse-AI',
    architecture: [
      '前后端分离：React 18 + TypeScript + Vite + Tailwind + Zustand 前端搭配 Java 21 + Spring Boot 3 + MyBatis-Plus 后端。',
      '四层防并发解锁与配额控制：事务 + 唯一约束 + 乐观锁 + DB CHECK 约束防止重复扣费，Redis 实现热点缓存与日配额管控（dailyLimit: 20）。',
      'SSE 流式本地化与字幕产线：WebClient + SseEmitter（显式 dispose 防泄漏）结合前端 AbortController 断连与 faster-whisper ASR 时间戳复用，已落库字幕 0 Token 消耗。',
    ],
    challenges:
      'C 端 AI 产品在开放游客体验的同时极易面临并发重复触发与 Token 成本失控问题，需要把鉴权、配额与流式输出打通成轻量闭环。',
    outcomes:
      '完整实现并验证了游客鉴权、日配额管控、并发解锁防重与 SSE 流式本地化链路，代码已开源在 GitHub。',
    askPrompt: 'ShortVerse-AI 开源项目里，你是怎么实现 AI 调用日配额管控、并发解锁防重和 SSE 流式响应的？',
  },
]

export const WORKS: WorkItem[] = [
  {
    id: 'work-ip-figure',
    title: '个人 IP 与手办设定',
    category: '写真策划 × Gemini 视觉二创',
    summary:
      '以自己策划拍摄的个人写真为起点，用 Gemini 延展出个人 IP 主形象、角色三视图设定与潮玩实体感手办概念，也是本站手办视觉的来源。',
    coverImage: '/assets/视觉作品/个人ip手办.jpg',
    gallery: [
      { src: '/assets/视觉作品/个人ip.jpg', caption: '个人 IP 主形象' },
      { src: '/assets/视觉作品/个人ip三视图_1.jpg', caption: '个人 IP 三视图 · 设定稿 1' },
      { src: '/assets/视觉作品/个人ip三视图_2.jpg', caption: '个人 IP 三视图 · 设定稿 2' },
      { src: '/assets/视觉作品/个人ip手办.jpg', caption: '个人 IP 实体感手办概念' },
    ],
    detailText:
      '结合季节与具体场景自己策划写真选题并出镜担任模特，再利用 Gemini 进行生图与视频二创，逐步打磨出统一风格的个人 IP、三视图设定与潮玩手办概念，让工程师理性世界之外多一份鲜活的个人表达。',
    specs: ['个人写真策划与模特', 'Gemini 生图/视频二创', '三视图与潮玩手办设定'],
    askPrompt: '你的「个人 IP 与手办设定」视觉作品很有个人风格！能聊聊写真策划和 Gemini 二创的过程吗？',
  },
  {
    id: 'work-posters',
    title: '主题海报与商业视觉',
    category: '数字媒体排版 × 场景化海报',
    summary:
      '融合高中数字媒体打下的构图排版功底与 AI 视觉延展，探索商业产品海报与服装穿搭海报的文字层级与画面张力。',
    coverImage: '/assets/视觉作品/服装海报.png',
    gallery: [
      { src: '/assets/视觉作品/服装海报.png', caption: '服装海报视觉 · 穿搭与场景化设计' },
      { src: '/assets/视觉作品/产品海报.png', caption: '产品海报视觉 · 排版与商业审美' },
    ],
    detailText:
      '从数字媒体专业延续下来的平面排版习惯，让我在做海报和网页设计时都会特别关注主体留白、色彩呼应与信息层级。这组作品尝试了产品与服装两类主题海报的视觉表达。',
    specs: ['PS / PR / AE 视觉底色', '产品海报视觉', '服装穿搭场景海报'],
    askPrompt: '能分享一下你在「主题海报与商业视觉」里的审美偏好，以及数媒背景对做前端的影响吗？',
  },
  {
    id: 'work-autumn-hangzhou',
    title: '秋日杭州 · 季节氛围视觉',
    category: '城市与季节 × 氛围海报',
    summary:
      '以家乡杭州的秋日氛围为灵感，捕捉暖调光影与松弛感，记录工程代码之外对季节、城市与生活美感的偏爱。',
    coverImage: '/assets/视觉作品/秋日杭州.png',
    gallery: [{ src: '/assets/视觉作品/秋日杭州.png', caption: '秋日杭州 · 季节与城市氛围主题视觉' }],
    detailText:
      '杭州的秋天自带温和的滤镜。我喜欢结合季节变化和城市具体场景构思视觉主题，把真实的拍摄灵感与 AI 视觉二创结合起来，沉淀成有温度的氛围画面。',
    specs: ['季节 + 城市主题策划', '暖调光影氛围', 'AI 视觉氛围延展'],
    askPrompt: '《秋日杭州》这组氛围视觉很有温度，平时代码以外你还有哪些爱好和审美灵感来源？',
  },
]
