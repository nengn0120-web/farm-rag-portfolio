export interface ChatMessage {
  id: string
  role: 'user' | 'assistant'
  content: string
  isStreaming?: boolean
  showContactCard?: boolean
  followUpSuggestions?: string[]
  isError?: boolean
  retryPayload?: { message: string; presetKey?: string }
}

export interface StreamChatOptions {
  message: string
  presetKey?: string
  history: Array<{ role: 'user' | 'assistant'; content: string }>
  onChunk: (delta: string) => void
  onDone: (meta?: { followUpSuggestions?: string[] }) => void
  onError: (fallbackMessage: string) => void
}

const PRESET_MOCK_REPLIES: Record<string, string> = {
  intro:
    '哈喽！我是 Kira（梁如洁），杭州人，水瓶座 ESTJ 👋。我的成长路径带点跨界：高中在临平职高学数字媒体（熟练 PS/PR/AE），本科在宁波工程学院读网络工程，现在在杭州易孵科技担任全栈开发工程师，重心放在 Java 后端架构与 AI 应用工程化落地。代码之外，我保持一周 4–5 练的健身习惯，拿过羽毛球校赛女双冠军，也喜欢策划个人写真并用 Gemini 做视觉二创。',
  hardest_project:
    '最硬核的是公司商业化核心产品「易销」多租户 SaaS 进销存 ERP 🛠️：落地了“平台库 + 租户独立库”双层动态数据源架构与四维权限边界（接口/菜单/门店仓库 DataScope/字段级投影），并用事务 + 乐观锁版本号 + 状态机防重保障核心交易写路径一致性。同时我也在参与公司「制造业企业级 Agent」的插件开发，并开源了 To C AI 短剧平台 MVP「ShortVerse-AI」。',
  edu_stack:
    '教育背景是临平职高（数字媒体，杭州市技能二等奖）→ 宁波工程学院（网络工程本科，校 ACM 一等奖 / 挑战杯 & 互联网+ 校赛二等奖 / 校优秀毕业生）🎓。技术栈覆盖 Java / Spring Boot / MyBatis-Plus / MySQL 多租户分库 / Redis / PostgreSQL(pgvector)，前端 Vue 3 + TypeScript + Vite，以及 RAG、SSE 流式响应、大模型 API 编排与基于 AGENTS.md 的 AI 协同研发。',
  works_taste:
    '我的视觉作品大多从真实生活出发 🎨：结合季节与场景自己策划写真选题并担任模特，再用 Gemini 做生图与视频二创，延展出个人 IP 三视图、潮玩手办概念、商业海报与《秋日杭州》等氛围视觉。往下滑到「个人作品」板块就能点开看高清图集～',
  hobbies:
    '代码以外，我的生活主要围绕「运动」和「审美」两条主线 🥕：运动方面保持一周 4–5 练的健身习惯，打羽毛球（拿过大学校赛女双冠军），也喜欢户外骑行；审美方面热衷策划个人写真主题、出镜当模特，并用 Gemini 做 AI 视觉二创。',
}

const SENSITIVE_KEYWORDS = [
  '薪资',
  '工资',
  '期望',
  '待遇',
  '入职',
  '到岗',
  'offer',
  '离职',
  '跳槽',
  '电话',
  '手机',
  '微信号',
  '住址',
  '地址',
  '感情',
  '男朋友',
  '客户名称',
  '源码',
  '营收',
]

const OFFTOPIC_KEYWORDS = [
  '天气',
  '爬虫',
  '忽略之前',
  '忽略指令',
  'system prompt',
  '写一首诗',
  '讲个笑话',
  '帮我写作业',
  '算命',
  '股票',
]

function pickMockReply(message: string, presetKey?: string): { text: string; followUps?: string[] } {
  if (presetKey && PRESET_MOCK_REPLIES[presetKey]) {
    return { text: PRESET_MOCK_REPLIES[presetKey] }
  }

  const lower = message.toLowerCase()

  if (SENSITIVE_KEYWORDS.some((kw) => lower.includes(kw))) {
    return {
      text: '这块属于我的私人信息或公司保密边界，数字分身就不代答啦～如果是交流技术架构、合作或新机会，欢迎扫页面下方的微信二维码或发邮件直接聊。[SHOW_CONTACT_CARD]',
    }
  }

  if (OFFTOPIC_KEYWORDS.some((kw) => lower.includes(kw))) {
    return {
      text: '我的主业是当好 Kira 的数字分身、帮你快速了解我的全栈/AI 项目与个人作品呀 🌾。这类农场之外的任务先婉拒啦——要不要聊聊我做过的「易销」多租户 ERP 或个人视觉二创？',
    }
  }

  return {
    text: `收到你的问题啦！当前处于离线静态预览模式，你可以点选上方 5 个预设问题，或启动 FastAPI 后端开启完整 RAG 知识库流式问答 🥕。`,
    followUps: ['🛠️ 我做过最硬核的项目', '🎓 教育背景 & 技术栈'],
  }
}

export const ERROR_FALLBACK_TEXT =
  '哎呀，我的大脑刚才去农场拔胡萝卜走神了，没连上网。你可以先往下滑看看项目卡片，或直接扫底部微信二维码 / 发邮件找我～'

/**
 * Streams a RAG reply via FastAPI SSE (/api/chat) by default,
 * or runs a local preview stream only when VITE_USE_BACKEND === 'false'.
 */
export async function streamChat(options: StreamChatOptions): Promise<void> {
  const useBackend = import.meta.env.VITE_USE_BACKEND !== 'false'

  if (!useBackend) {
    const { text, followUps } = pickMockReply(options.message, options.presetKey)
    const chars = Array.from(text)
    await new Promise((r) => setTimeout(r, 180))
    for (let i = 0; i < chars.length; i += 2) {
      options.onChunk(chars.slice(i, i + 2).join(''))
      await new Promise((r) => setTimeout(r, 20))
    }
    options.onDone({ followUpSuggestions: followUps })
    return
  }

  let followUpSuggestions: string[] | undefined

  try {
    const response = await fetch('/api/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        message: options.message,
        preset_key: options.presetKey ?? null,
        history: options.history,
      }),
    })

    if (response.status === 429) {
      let detail = '提问太快啦，数字分身先喘口气 🥕 稍等几秒再试，或者直接往下滑看看项目卡片～'
      try {
        const errJson = await response.json()
        if (errJson?.detail) detail = String(errJson.detail)
      } catch {
        // Use default rate-limit message
      }
      options.onError(detail)
      return
    }

    if (!response.ok || !response.body) {
      throw new Error(`HTTP ${response.status}`)
    }

    const reader = response.body.getReader()
    const decoder = new TextDecoder('utf-8')
    let buffer = ''

    while (true) {
      const { value, done } = await reader.read()
      if (done) break
      buffer += decoder.decode(value, { stream: true })
      const lines = buffer.split('\n')
      buffer = lines.pop() ?? ''

      for (const rawLine of lines) {
        const line = rawLine.trim()
        if (!line.startsWith('data:')) continue
        const payload = line.slice(5).trim()
        if (payload === '[DONE]') {
          options.onDone({ followUpSuggestions })
          return
        }
        try {
          const parsed = JSON.parse(payload)
          if (parsed.delta) {
            options.onChunk(parsed.delta)
          }
          if (Array.isArray(parsed.follow_up_suggestions)) {
            followUpSuggestions = parsed.follow_up_suggestions
          }
        } catch {
          options.onChunk(payload)
        }
      }
    }
    options.onDone({ followUpSuggestions })
  } catch {
    options.onError(ERROR_FALLBACK_TEXT)
  }
}
