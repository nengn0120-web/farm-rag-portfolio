<script setup lang="ts">
import { nextTick, ref } from 'vue'
import { PRESET_PROMPTS, SITE_PROFILE, type PresetPrompt } from '../data/portfolio'
import { streamChat, type ChatMessage } from '../api/chat'

const emit = defineEmits<{
  (e: 'copy-email'): void
  (e: 'open-wechat'): void
  (e: 'scroll-to', targetId: string): void
}>()

const inputText = ref('')
const isStreaming = ref(false)
const inputEl = ref<HTMLInputElement | null>(null)
const chatScrollEl = ref<HTMLElement | null>(null)

const messages = ref<ChatMessage[]>([])

async function scrollChatToBottom() {
  await nextTick()
  if (chatScrollEl.value) {
    chatScrollEl.value.scrollTop = chatScrollEl.value.scrollHeight
  }
}

async function sendQuestion(question: string, presetKey?: string) {
  const trimmed = question.trim()
  if (!trimmed || isStreaming.value) return

  inputText.value = ''
  isStreaming.value = true

  const userMsg: ChatMessage = {
    id: `u-${Date.now()}`,
    role: 'user',
    content: trimmed,
  }
  messages.value.push(userMsg)

  const assistantMsg: ChatMessage = {
    id: `a-${Date.now() + 1}`,
    role: 'assistant',
    content: '',
    isStreaming: true,
    showContactCard: false,
  }
  messages.value.push(assistantMsg)
  await scrollChatToBottom()

  const history = messages.value
    .filter((m) => !m.isStreaming && !m.isError && m.content)
    .slice(-6)
    .map((m) => ({ role: m.role, content: m.content }))

  await streamChat({
    message: trimmed,
    presetKey,
    history,
    onChunk(delta) {
      assistantMsg.content += delta
      if (assistantMsg.content.includes('[SHOW_CONTACT_CARD]')) {
        assistantMsg.content = assistantMsg.content.replace(/\[SHOW_CONTACT_CARD\]/g, '').trim()
        assistantMsg.showContactCard = true
      }
      scrollChatToBottom()
    },
    onDone(meta) {
      assistantMsg.isStreaming = false
      if (meta?.followUpSuggestions?.length) {
        assistantMsg.followUpSuggestions = meta.followUpSuggestions
      }
      isStreaming.value = false
      scrollChatToBottom()
    },
    onError(fallbackMessage) {
      assistantMsg.isStreaming = false
      assistantMsg.isError = true
      assistantMsg.content = fallbackMessage
      assistantMsg.retryPayload = { message: trimmed, presetKey }
      isStreaming.value = false
      scrollChatToBottom()
    },
  })
}

function handlePresetClick(preset: PresetPrompt) {
  sendQuestion(`${preset.emoji} ${preset.label}`, preset.key)
}

function handleFollowUpClick(label: string) {
  const matched = PRESET_PROMPTS.find((p) => label.includes(p.label))
  sendQuestion(label, matched?.key)
}

function handleRetry(msg: ChatMessage) {
  if (!msg.retryPayload || isStreaming.value) return
  const payload = msg.retryPayload
  messages.value = messages.value.filter((m) => m.id !== msg.id)
  sendQuestion(payload.message, payload.presetKey)
}

function handleSubmit() {
  sendQuestion(inputText.value)
}

function focusInput() {
  nextTick(() => {
    inputEl.value?.focus()
  })
}

function resetChat() {
  if (isStreaming.value) return
  messages.value = []
  focusInput()
}

defineExpose({
  askQuestion: sendQuestion,
  focusInput,
})
</script>

<template>
  <section id="rag-chat" class="hero-section">
    <div class="container hero-grid">
      <!-- Left Column: Arch Botanical Frame + 3D Figure -->
      <div class="figure-column">
        <div class="arch-stage">
          <!-- Outer Double-Line Botanical Arch SVG Frame (Matching design-ref.jpg) -->
          <svg
            class="botanical-frame-svg"
            viewBox="0 0 380 460"
            fill="none"
            xmlns="http://www.w3.org/2000/svg"
            aria-hidden="true"
          >
            <!-- Subtle outer & inner hairline arch + rectangle frame -->
            <path
              d="M36 436 V186 C36 96 105 26 190 26 C275 26 344 96 344 186 V436 Z"
              stroke="#5C7A52"
              stroke-width="1.2"
              opacity="0.55"
            />
            <path
              d="M44 428 V188 C44 103 109 35 190 35 C271 35 336 103 336 188 V428 Z"
              stroke="#5C7A52"
              stroke-width="0.9"
              opacity="0.35"
            />

            <!-- Top-left leafy vine -->
            <g stroke="#5C7A52" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" opacity="0.82">
              <path d="M52 132 C42 94 64 56 104 38" />
              <path d="M56 104 C40 100 34 86 44 80 C52 86 58 94 56 104Z" fill="#EBF0E6" />
              <path d="M68 78 C54 68 54 54 64 50 C72 58 74 68 68 78Z" fill="#EBF0E6" />
              <path d="M84 56 C78 42 84 30 96 30 C98 40 92 50 84 56Z" fill="#EBF0E6" />
              <path d="M64 114 C78 106 84 116 74 124 C68 122 64 118 64 114Z" fill="#EBF0E6" />
            </g>

            <!-- Top-right leafy vine -->
            <g stroke="#5C7A52" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" opacity="0.82">
              <path d="M328 132 C338 94 316 56 276 38" />
              <path d="M324 104 C340 100 346 86 336 80 C328 86 322 94 324 104Z" fill="#EBF0E6" />
              <path d="M312 78 C326 68 326 54 316 50 C308 58 306 68 312 78Z" fill="#EBF0E6" />
              <path d="M296 56 C302 42 296 30 284 30 C282 40 288 50 296 56Z" fill="#EBF0E6" />
              <path d="M316 114 C302 106 296 116 306 124 C312 122 316 118 316 114Z" fill="#EBF0E6" />
            </g>

            <!-- Floating line-art carrot left -->
            <g transform="translate(52, 232) rotate(-22)" stroke="#5C7A52" stroke-width="1.25" opacity="0.78">
              <path d="M12 12 C16 14 16 18 14 23 L7 38 C5 41 2 39 3 35 L7 18 C8 14 10 11 12 12Z" fill="#FAF8F3" />
              <path d="M11 12 C9 5 5 4 6 9" stroke-linecap="round" />
              <path d="M12 12 C13 4 17 4 15 9" stroke-linecap="round" />
              <path d="M7 22 L11 23" stroke-linecap="round" />
              <path d="M5 29 L9 30" stroke-linecap="round" />
            </g>

            <!-- Floating line-art carrot right -->
            <g transform="translate(310, 212) rotate(24)" stroke="#5C7A52" stroke-width="1.25" opacity="0.78">
              <path d="M12 12 C16 14 16 18 14 23 L7 38 C5 41 2 39 3 35 L7 18 C8 14 10 11 12 12Z" fill="#FAF8F3" />
              <path d="M11 12 C9 5 5 4 6 9" stroke-linecap="round" />
              <path d="M12 12 C13 4 17 4 15 9" stroke-linecap="round" />
              <path d="M7 22 L11 23" stroke-linecap="round" />
              <path d="M5 29 L9 30" stroke-linecap="round" />
            </g>

            <!-- Tiny sprout accent on right -->
            <g transform="translate(274, 152)" stroke="#5C7A52" stroke-width="1.25" opacity="0.72">
              <path d="M12 22 V10" stroke-linecap="round" />
              <path d="M12 13 C4 10 3 2 10 2 C12 5 12 10 12 13Z" fill="#EBF0E6" />
              <path d="M12 11 C20 8 21 0 14 0 C12 3 12 8 12 11Z" fill="#EBF0E6" />
            </g>

            <!-- Bottom-left botanical sprig -->
            <g stroke="#5C7A52" stroke-width="1.25" opacity="0.78">
              <path d="M44 378 C28 360 22 332 24 304" stroke-linecap="round" />
              <path d="M32 348 C18 344 16 332 24 328 C30 334 32 342 32 348Z" fill="#EBF0E6" />
              <path d="M27 322 C15 314 17 302 25 302 C29 308 29 316 27 322Z" fill="#EBF0E6" />
              <path d="M36 364 C48 358 50 368 42 374 C38 372 36 368 36 364Z" fill="#EBF0E6" />
            </g>

            <!-- Bottom-right delicate wheat/sprout -->
            <g stroke="#5C7A52" stroke-width="1.25" opacity="0.72">
              <path d="M336 394 C346 376 352 356 350 334" stroke-linecap="round" />
              <path d="M346 368 C358 364 360 354 352 350 C346 356 345 362 346 368Z" fill="#EBF0E6" />
              <path d="M342 384 C330 380 328 390 336 394" stroke-linecap="round" />
            </g>
          </svg>

          <!-- 3D Figurine Portrait gracefully framed inside the arch -->
          <div class="figure-arch-window">
            <img
              src="/assets/figure-hero.jpg"
              alt="Kira（梁如洁）的个人 3D 农场手办形象"
              class="figure-img"
            />
          </div>

          <!-- Rustic Wooden Garden Signpost -->
          <div class="garden-signpost" aria-label="数字分身：梁如洁 Kira">
            <div class="signpost-board">
              <span class="signpost-sub">{{ SITE_PROFILE.signpostTitle }}</span>
              <span class="signpost-name">{{ SITE_PROFILE.signpostName }}</span>
            </div>
            <div class="signpost-stake"></div>
            <div class="signpost-tuft">
              <svg viewBox="0 0 40 12" fill="none" aria-hidden="true">
                <path d="M4 11 C8 4 14 4 16 11" stroke="#5C7A52" stroke-width="1.4" stroke-linecap="round" />
                <path d="M22 11 C25 3 32 4 36 11" stroke="#5C7A52" stroke-width="1.4" stroke-linecap="round" />
              </svg>
            </div>
          </div>
        </div>
      </div>

      <!-- Right Column: Minimalist Editorial RAG Chat Panel -->
      <div class="rag-column">
        <div class="rag-card">
          <div class="rag-card__header">
            <div class="rag-header-top">
              <h1 class="rag-title">{{ SITE_PROFILE.heroTitle }}</h1>
              <button
                v-if="messages.length > 0"
                id="reset-chat-btn"
                type="button"
                class="reset-chat-btn"
                title="清空当前对话"
                @click="resetChat"
              >
                新对话
              </button>
            </div>
            <p class="rag-subtitle">{{ SITE_PROFILE.heroSubtitle }}</p>
          </div>

          <!-- Chat Stream Viewport -->
          <div ref="chatScrollEl" class="rag-messages" aria-live="polite">
            <!-- Initial Welcome Bubble -->
            <div class="bubble-row bubble-row--assistant">
              <div class="chat-bubble chat-bubble--assistant">
                {{ SITE_PROFILE.welcomeBubble }}
              </div>
            </div>

            <!-- 5 Preset Quick Prompts -->
            <div class="presets-block">
              <div class="presets-label">预设提问提示：</div>
              <div class="presets-grid">
                <button
                  v-for="preset in PRESET_PROMPTS"
                  :key="preset.key"
                  :id="`preset-btn-${preset.key}`"
                  type="button"
                  class="preset-chip"
                  :class="`preset-chip--${preset.variant}`"
                  :disabled="isStreaming"
                  @click="handlePresetClick(preset)"
                >
                  <span class="preset-emoji" aria-hidden="true">{{ preset.emoji }}</span>
                  <span>{{ preset.label }}</span>
                </button>
              </div>
            </div>

            <!-- Dynamic Conversation Turns -->
            <template v-for="msg in messages" :key="msg.id">
              <div
                class="bubble-row"
                :class="msg.role === 'user' ? 'bubble-row--user' : 'bubble-row--assistant'"
              >
                <div
                  class="chat-bubble"
                  :class="[
                    msg.role === 'user' ? 'chat-bubble--user' : 'chat-bubble--assistant',
                    { 'chat-bubble--error': msg.isError },
                  ]"
                >
                  <span>{{ msg.content }}</span>
                  <span v-if="msg.isStreaming" class="typing-cursor" aria-hidden="true"></span>
                </div>

                <!-- Scenario 1: [SHOW_CONTACT_CARD] auto-triggered inline contact card -->
                <div v-if="msg.showContactCard" class="inline-contact-card">
                  <div class="inline-contact-card__title">
                    <span>📬</span> 直接联系 Kira 本人
                  </div>
                  <div class="inline-contact-card__actions">
                    <button type="button" class="inline-action-btn" @click="emit('copy-email')">
                      复制邮箱 ({{ SITE_PROFILE.email }})
                    </button>
                    <button type="button" class="inline-action-btn inline-action-btn--sage" @click="emit('open-wechat')">
                      查看微信二维码
                    </button>
                  </div>
                </div>

                <!-- Scenario 2: Unknown detail follow-up chips -->
                <div v-if="msg.followUpSuggestions?.length" class="followup-row">
                  <button
                    v-for="sug in msg.followUpSuggestions"
                    :key="sug"
                    type="button"
                    class="followup-chip"
                    :disabled="isStreaming"
                    @click="handleFollowUpClick(sug)"
                  >
                    {{ sug }}
                  </button>
                </div>

                <!-- Scenario 4: Network/API fallback retry & jump -->
                <div v-if="msg.isError" class="error-actions">
                  <button type="button" class="retry-btn" @click="handleRetry(msg)">
                    ↻ 重试一次
                  </button>
                  <button
                    type="button"
                    class="jump-btn"
                    @click="emit('scroll-to', 'projects')"
                  >
                    去下方看项目卡片 ↓
                  </button>
                </div>
              </div>
            </template>
          </div>

          <!-- Bottom Input Bar -->
          <form class="rag-input-bar" @submit.prevent="handleSubmit">
            <input
              id="rag-question-input"
              ref="inputEl"
              v-model="inputText"
              type="text"
              class="rag-input"
              placeholder="输入你想问的问题…（如：聊聊易销多租户架构？或者问问摄影和健身）"
              :disabled="isStreaming"
              autocomplete="off"
            />
            <button
              id="rag-send-btn"
              type="submit"
              class="rag-send-btn"
              :disabled="isStreaming || !inputText.trim()"
              aria-label="发送问题"
            >
              <svg viewBox="0 0 24 24" fill="none" aria-hidden="true">
                <path
                  d="M21 3L10 14M21 3L14.5 21L10 14M21 3L3 9.5L10 14"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                  stroke-linejoin="round"
                />
              </svg>
            </button>
          </form>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.hero-section {
  padding: 34px 0 46px;
}

.hero-grid {
  display: grid;
  grid-template-columns: minmax(290px, 0.92fr) minmax(0, 1.18fr);
  gap: 36px;
  align-items: center;
}

/* Left Arch Portrait */
.figure-column {
  display: flex;
  justify-content: center;
}

.arch-stage {
  position: relative;
  width: 100%;
  max-width: 390px;
  aspect-ratio: 380 / 460;
  display: flex;
  align-items: center;
  justify-content: center;
}

.botanical-frame-svg {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  z-index: 2;
}

.figure-arch-window {
  position: relative;
  width: 72%;
  height: 82%;
  margin-top: 12px;
  border-radius: 200px 200px 18px 18px;
  overflow: hidden;
  background: radial-gradient(circle at 50% 42%, #EAE3D5 0%, #DFD6C7 62%, #F3EFE5 100%);
  box-shadow: inset 0 0 28px rgba(250, 248, 243, 0.85);
  z-index: 1;
}

.figure-arch-window::after {
  content: '';
  position: absolute;
  inset: 0;
  border-radius: inherit;
  box-shadow: inset 0 0 22px 10px var(--bg-cream);
  pointer-events: none;
}

.figure-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center 46%;
  transform: scale(1.03);
  transition: transform 0.6s ease;
}

.arch-stage:hover .figure-img {
  transform: scale(1.06);
}

/* Rustic Wooden Signpost */
.garden-signpost {
  position: absolute;
  right: 12px;
  bottom: 24px;
  z-index: 3;
  display: flex;
  flex-direction: column;
  align-items: center;
  transform: rotate(3deg);
  transition: transform 0.25s ease;
}

.arch-stage:hover .garden-signpost {
  transform: rotate(1deg) translateY(-2px);
}

.signpost-board {
  background: linear-gradient(180deg, #C2966D 0%, #A97B53 100%);
  color: #FFFDF8;
  padding: 7px 14px;
  border-radius: 6px;
  border: 1.5px solid #8A613E;
  box-shadow: 0 6px 14px rgba(46, 66, 43, 0.16);
  display: flex;
  flex-direction: column;
  align-items: center;
  line-height: 1.3;
}

.signpost-sub {
  font-size: 0.7rem;
  opacity: 0.92;
  letter-spacing: 0.04em;
}

.signpost-name {
  font-family: var(--font-serif);
  font-size: 0.86rem;
  font-weight: 700;
}

.signpost-stake {
  width: 9px;
  height: 22px;
  background: linear-gradient(90deg, #916744, #AD7F57);
  border-left: 1px solid #785334;
  border-right: 1px solid #785334;
}

.signpost-tuft {
  width: 38px;
  margin-top: -6px;
}

/* Right Column: RAG Card */
.rag-card {
  background: var(--bg-card);
  border: 1px solid var(--border-soft);
  border-radius: 18px;
  box-shadow: var(--shadow-editorial);
  display: flex;
  flex-direction: column;
  overflow: hidden;
  min-height: 458px;
  max-height: 540px;
}

.rag-card__header {
  padding: 24px 26px 16px;
  border-bottom: 1px dashed rgba(229, 224, 213, 0.85);
}

.rag-header-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}

.rag-title {
  font-size: 1.72rem;
  line-height: 1.28;
  color: var(--text-forest);
}

.reset-chat-btn {
  padding: 4px 11px;
  border-radius: var(--radius-pill);
  border: 1px solid var(--border-soft);
  background: var(--bg-cream);
  color: var(--text-sage);
  font-size: 0.76rem;
  transition: all 0.2s ease;
}

.reset-chat-btn:hover {
  border-color: var(--text-sage);
  color: var(--text-forest);
}

.rag-subtitle {
  margin-top: 8px;
  font-size: 0.9rem;
  color: var(--text-sage);
}

.rag-messages {
  flex: 1;
  overflow-y: auto;
  padding: 18px 26px 16px;
  display: flex;
  flex-direction: column;
  gap: 14px;
  scroll-behavior: smooth;
}

.bubble-row {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.bubble-row--user {
  align-items: flex-end;
}

.bubble-row--assistant {
  align-items: flex-start;
}

.chat-bubble {
  max-width: 90%;
  padding: 12px 16px;
  border-radius: 14px;
  font-size: 0.92rem;
  line-height: 1.65;
  white-space: pre-wrap;
}

.chat-bubble--assistant {
  background: var(--bg-parchment);
  color: var(--text-forest);
  border-top-left-radius: 4px;
}

.chat-bubble--user {
  background: var(--text-forest);
  color: var(--bg-cream);
  border-top-right-radius: 4px;
}

.chat-bubble--error {
  background: #FDF3E7;
  border: 1px solid rgba(242, 159, 61, 0.45);
}

.typing-cursor {
  display: inline-block;
  width: 7px;
  height: 15px;
  margin-left: 3px;
  vertical-align: -2px;
  background: var(--accent-orange);
  border-radius: 2px;
  animation: blink 0.8s steps(2) infinite;
}

@keyframes blink {
  0%, 100% { opacity: 1; }
  50% { opacity: 0; }
}

/* Preset Prompts */
.presets-block {
  margin-top: 2px;
}

.presets-label {
  font-size: 0.8rem;
  color: var(--text-muted);
  margin-bottom: 10px;
}

.presets-grid {
  display: flex;
  flex-wrap: wrap;
  gap: 9px;
}

.preset-chip {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 7px 14px;
  border-radius: var(--radius-pill);
  border: 1px solid transparent;
  font-size: 0.84rem;
  font-weight: 500;
  color: var(--text-forest);
  transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
}

.preset-chip--sage {
  background: var(--bg-sage-soft);
}

.preset-chip--mustard {
  background: var(--bg-mustard-soft);
}

.preset-chip:hover:not(:disabled) {
  transform: translateY(-1px);
  border-color: var(--accent-orange);
  box-shadow: 0 4px 12px rgba(46, 66, 43, 0.08);
}

.preset-chip:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

/* Inline Contact Card ([SHOW_CONTACT_CARD]) */
.inline-contact-card {
  width: 100%;
  max-width: 90%;
  background: var(--bg-cream);
  border: 1px solid var(--border-soft);
  border-left: 3px solid var(--accent-orange);
  border-radius: 12px;
  padding: 12px 14px;
}

.inline-contact-card__title {
  font-size: 0.84rem;
  font-weight: 600;
  color: var(--text-forest);
  margin-bottom: 8px;
}

.inline-contact-card__actions {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.inline-action-btn {
  padding: 6px 12px;
  border-radius: var(--radius-pill);
  border: 1px solid var(--accent-orange);
  background: #FFFDF9;
  color: var(--text-forest);
  font-size: 0.78rem;
  font-weight: 500;
  transition: all 0.2s ease;
}

.inline-action-btn:hover {
  background: var(--accent-orange);
  color: #FFFFFF;
}

.inline-action-btn--sage {
  border-color: var(--text-sage);
}

.inline-action-btn--sage:hover {
  background: var(--text-sage);
  color: #FFFFFF;
}

/* Follow-ups & Error Actions */
.followup-row,
.error-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.followup-chip,
.retry-btn,
.jump-btn {
  padding: 5px 12px;
  border-radius: var(--radius-pill);
  border: 1px solid var(--border-soft);
  background: var(--bg-card);
  color: var(--text-forest);
  font-size: 0.8rem;
  transition: all 0.2s ease;
}

.followup-chip:hover,
.retry-btn:hover,
.jump-btn:hover {
  border-color: var(--accent-orange);
  background: var(--bg-orange-soft);
}

/* Input Bar */
.rag-input-bar {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 14px 20px;
  border-top: 1px solid var(--border-soft);
  background: #FFFDF9;
}

.rag-input {
  flex: 1;
  min-width: 0;
  padding: 11px 16px;
  border-radius: var(--radius-pill);
  border: 1px solid var(--border-soft);
  background: var(--bg-cream);
  color: var(--text-forest);
  font-size: 0.9rem;
  font-family: var(--font-sans);
  transition: border-color 0.2s ease, background-color 0.2s ease;
}

.rag-input::placeholder {
  color: #8A9684;
}

.rag-input:focus {
  outline: none;
  border-color: var(--text-sage);
  background: #FFFFFF;
}

.rag-send-btn {
  width: 42px;
  height: 42px;
  flex-shrink: 0;
  border-radius: 50%;
  border: none;
  background: var(--accent-orange);
  color: #FFFFFF;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 5px 14px rgba(242, 159, 61, 0.34);
  transition: transform 0.18s ease, background-color 0.18s ease, opacity 0.18s ease;
}

.rag-send-btn svg {
  width: 19px;
  height: 19px;
  transform: translate(-1px, 1px);
}

.rag-send-btn:hover:not(:disabled) {
  background: #E28B26;
  transform: translateY(-1px) scale(1.03);
}

.rag-send-btn:disabled {
  opacity: 0.45;
  cursor: not-allowed;
  box-shadow: none;
}

@media (max-width: 900px) {
  .hero-section {
    padding: 20px 0 36px;
  }

  .hero-grid {
    grid-template-columns: 1fr;
    gap: 24px;
  }

  .arch-stage {
    max-width: 310px;
  }

  .rag-card {
    min-height: 420px;
    max-height: none;
  }

  .rag-card__header {
    padding: 20px 18px 14px;
  }

  .rag-title {
    font-size: 1.45rem;
  }

  .rag-messages {
    padding: 16px 18px;
    max-height: 360px;
  }

  .rag-input-bar {
    padding: 12px 14px;
  }
}
</style>
