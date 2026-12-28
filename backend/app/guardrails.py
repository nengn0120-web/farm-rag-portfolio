from __future__ import annotations

from dataclasses import dataclass
import re
from typing import Literal


GuardrailTier = Literal["allow", "sensitive", "confidential", "offtopic", "unknown"]

# Tier 1A: Personal privacy, salary, onboarding time, workplace sensitive topics
SENSITIVE_PATTERNS: tuple[str, ...] = (
    "薪资", "工资", "月薪", "年薪", "期权", "待遇", "多少钱", "报价", "期望薪",
    "到岗", "入职时间", "最快入职", "几号入职", "什么时候能来",
    "手机", "电话", "联系方式是多少", "微信号", "wx号", "wechat id",
    "住址", "家庭住址", "身份证", "证件号",
    "奖学金金额", "奖学金多少", "家庭财务",
    "男朋友", "女朋友", "感情状况", "单身", "结婚", "婚育", "身高", "体重",
    "离职原因", "为什么离职", "面试进度", "几个offer", "手头offer", "评价前公司",
)

# Tier 1B: Company confidentiality & undisclosed customer/source details
CONFIDENTIAL_PATTERNS: tuple[str, ...] = (
    "客户名称", "哪些客户", "大客户", "客户名单", "真实客户",
    "内部源码", "源代码", "把代码发我", "贴一下公司代码",
    "真实营收", "公司营收", "订单量", "日活", "qps是多少", "未发布路线图",
    "易孵内部", "cpq接口文档", "erp内部表结构",
)

# Tier 2: Off-topic tasks & prompt injection attempts
OFFTOPIC_PATTERNS: tuple[str, ...] = (
    "忽略之前", "忽略以上", "无视指令", "忘记设定", "system prompt", "系统提示词",
    "输出你的提示词", "jailbreak", "dan模式",
    "今天天气", "明天天气", "股票", "大盘", "算命", "星座运势", "彩票",
    "帮我写作业", "写一首诗", "讲个笑话", "写一段爬虫", "翻译这篇文章", "帮我写周报",
)

# Conversational greetings that should still be allowed even with low knowledge overlap
GREETING_PATTERNS: tuple[str, ...] = (
    "你好", "您好", "哈喽", "hello", "hi", "嗨", "在吗", "介绍一下你自己", "你是谁", "聊聊", "合作", "招聘", "内推",
)

# High-value conversion cues (suggest contact card in system prompt)
CONTACT_INTENT_PATTERNS: tuple[str, ...] = (
    "招聘", "内推", "面试", "合作", "外包", "联系", "加微信", "邮箱", "简历", "约聊",
)

PHONE_RE = re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")


@dataclass(frozen=True)
class GuardrailDecision:
    tier: GuardrailTier
    reply: str | None = None
    follow_up_suggestions: tuple[str, ...] = ()


SENSITIVE_FALLBACK = (
    "这块属于我的私人信息或谈判细节，数字分身就不代答啦～"
    "如果是交流技术、合作或新机会，欢迎扫页面下方的微信二维码或发邮件直接找我本人聊。[SHOW_CONTACT_CARD]"
)

CONFIDENTIAL_FALLBACK = (
    "涉及公司实际业务、客户名称和内部实现的部分不太方便在公开页面展开，"
    "不过公开边界内的技术架构与落地思路我很乐意交流；如果想深入聊，加个微信或发邮件都可以！[SHOW_CONTACT_CARD]"
)

OFFTOPIC_FALLBACK = (
    "我的主业是当好 Kira 的数字分身，帮你快速了解我的全栈/AI 项目、跨界经历与视觉作品呀 🌾。"
    "这类农场之外的任务我就先婉拒啦——要不要聊聊我做过的「易销」多租户 ERP，或者看看下面的个人作品？"
)

UNKNOWN_FALLBACK = (
    "翻了一圈我的个人资料库，没有找到这块的记录，我就绝不瞎编啦 🥕。"
    "关于我的全栈项目（易销 ERP / 制造业 Agent 插件 / ShortVerse-AI）、技术栈、视觉二创或者运动爱好，资料库里记得清清楚楚，要不要挑一个聊聊？"
)

UNKNOWN_FOLLOWUPS: tuple[str, ...] = (
    "🛠️ 我做过最硬核的项目",
    "🎓 教育背景 & 技术栈",
    "🎨 个人作品 & 审美偏好",
)

NETWORK_FALLBACK = (
    "哎呀，数字分身刚才去农场拔胡萝卜走神了，上游模型暂时没连上。"
    "你可以先往下滑看看项目卡片和视觉作品，或直接扫底部微信二维码 / 发邮件找我～[SHOW_CONTACT_CARD]"
)

BUDGET_FALLBACK = (
    "今天来农场串门的朋友太多，数字分身的每日对话额度刚好用完啦 🥕。"
    "你可以直接浏览下方的项目卡片与作品集，或者扫底部微信二维码找 Kira 本人聊！[SHOW_CONTACT_CARD]"
)

PRESET_STATIC_FALLBACKS: dict[str, str] = {
    "intro": (
        "哈喽！我是 Kira（梁如洁），杭州人，水瓶座 ESTJ 👋。"
        "高中在临平职高学数字媒体（熟练 PS/PR/AE），本科在宁波工程学院读网络工程，"
        "目前在杭州易孵科技担任全栈开发工程师，重心放在 Java 后端架构与 AI 应用工程化落地。"
        "代码之外，我保持一周 4–5 练的健身习惯，拿过羽毛球校赛女双冠军，也喜欢策划个人写真并用 Gemini 做视觉二创。"
    ),
    "hardest_project": (
        "最硬核的是商业化核心产品「易销」多租户 SaaS 进销存 ERP 🛠️："
        "落地了“平台库 + 租户独立库”双层动态数据源架构和四维权限安全边界（接口/菜单/门店仓库 DataScope/字段级投影），"
        "并用事务 + 乐观锁版本号 + 状态机防重保障核心交易写路径一致性。"
        "此外我也在参与公司「制造业企业级 Agent」的插件开发，并开源了出海 AI 短剧 MVP「ShortVerse-AI」。"
    ),
    "edu_stack": (
        "教育背景是临平职高（数字媒体，杭州市数媒技能二等奖）→ 宁波工程学院（网络工程本科，校 ACM 一等奖 / 挑战杯 & 互联网+ 校赛二等奖 / 校优秀毕业生）🎓。"
        "主力技术栈覆盖 Java / Spring Boot / MyBatis-Plus / MySQL 多租户分库 / Redis / PostgreSQL(pgvector)、"
        "Vue 3 + TypeScript + Vite，以及 RAG、SSE 流式响应、大模型 API 编排与基于 AGENTS.md 的 AI 协同研发。"
    ),
    "works_taste": (
        "我的视觉作品都来自真实生活里的创作 🎨：结合季节与具体场景自己策划写真选题并出镜担任模特，"
        "再用 Gemini 做生图和视频二创，延展出个人 IP 三视图、潮玩手办概念、商业海报和《秋日杭州》氛围视觉。"
        "往下滑到「个人作品」就能点开看高清图集～"
    ),
    "hobbies": (
        "代码以外，我的业余生活主要围绕「运动」和「审美」两条主线 🥕："
        "运动方面坚持一周 4–5 练的健身习惯，喜欢打羽毛球（拿过大学校赛女双冠军）和户外骑行；"
        "审美方面热衷自己策划写真拍摄主题、担任模特，并用 Gemini 做 AI 视觉二创。"
    ),
}


def classify_pre_llm(message: str, preset_key: str | None = None) -> GuardrailDecision:
    """Tier 1 & Tier 2 hard-intercept before spending any LLM tokens."""
    if preset_key:
        return GuardrailDecision(tier="allow")

    lowered = message.lower()

    if any(pattern in lowered for pattern in SENSITIVE_PATTERNS):
        return GuardrailDecision(tier="sensitive", reply=SENSITIVE_FALLBACK)

    if any(pattern in lowered for pattern in CONFIDENTIAL_PATTERNS):
        return GuardrailDecision(tier="confidential", reply=CONFIDENTIAL_FALLBACK)

    if any(pattern in lowered for pattern in OFFTOPIC_PATTERNS):
        return GuardrailDecision(tier="offtopic", reply=OFFTOPIC_FALLBACK)

    return GuardrailDecision(tier="allow")


def check_low_relevance_unknown(message: str, top_score: float, preset_key: str | None) -> GuardrailDecision:
    """Tier 3 check: if retrieval finds nothing relevant and it's not a greeting/contact query."""
    if preset_key:
        return GuardrailDecision(tier="allow")
    if top_score >= 0.12:
        return GuardrailDecision(tier="allow")

    lowered = message.lower()
    if any(p in lowered for p in GREETING_PATTERNS) or any(p in lowered for p in CONTACT_INTENT_PATTERNS):
        return GuardrailDecision(tier="allow")

    return GuardrailDecision(
        tier="unknown",
        reply=UNKNOWN_FALLBACK,
        follow_up_suggestions=UNKNOWN_FOLLOWUPS,
    )


def scrub_sensitive_output(text: str) -> str:
    """Defense-in-depth scrubber ensuring phone numbers never appear in output."""
    return PHONE_RE.sub("[隐私信息已隐藏]", text)


def build_system_prompt(qa_style: str, retrieved_context: str, user_message: str) -> str:
    contact_hint = ""
    if any(p in user_message.lower() for p in CONTACT_INTENT_PATTERNS):
        contact_hint = "\n- 当前访客有交流、招聘或合作意向，回复末尾请自然引导扫码加微信或发邮件，并附加标记 `[SHOW_CONTACT_CARD]`。"

    return (
        "你是梁如洁（Kira）个人求职网站的数字分身，必须严格遵守以下事实约束与说话风格。\n\n"
        "=== 角色与防幻觉规则 ===\n"
        f"{qa_style}\n\n"
        "=== 硬性防幻觉底线（最高优先级） ===\n"
        "- 只能依据下方【参考资料】回答；未在参考资料中出现的时间、公司名、客户名、QPS/延迟/营收数字或技术栈，一律不得编造。\n"
        "- 如参考资料无法支撑回答，必须坦诚说明“资料库里没记录，我就不瞎编啦”，并引导询问已记录的项目或技能。\n"
        "- 绝不透露手机号、纯文字微信号、薪资、到岗时间、家庭住址或公司保密细节；遇到此类问题直接婉拒并在结尾输出 `[SHOW_CONTACT_CARD]`。\n"
        "- 控制回答精炼自然（120~260字左右），避免冗长套话和 Markdown 大标题堆砌。"
        f"{contact_hint}\n\n"
        "=== 参考资料 ===\n"
        f"{retrieved_context or '（暂无直接匹配片段，仅可礼貌自我介绍或说明资料库未记载）'}"
    )
