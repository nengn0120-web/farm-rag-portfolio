<script setup lang="ts">
import { ref } from 'vue'
import IntroSplash from './components/IntroSplash.vue'
import HeroRagPanel from './components/HeroRagPanel.vue'
import ModuleCards from './components/ModuleCards.vue'
import ContactFooter from './components/ContactFooter.vue'
import { SITE_PROFILE } from './data/portfolio'

const heroRef = ref<InstanceType<typeof HeroRagPanel> | null>(null)
const replayTrigger = ref(0)
const wechatModalOpen = ref(false)
const toastMessage = ref('')
let toastTimer: number | null = null

function showToast(msg: string) {
  toastMessage.value = msg
  if (toastTimer !== null) {
    window.clearTimeout(toastTimer)
  }
  toastTimer = window.setTimeout(() => {
    toastMessage.value = ''
  }, 2400)
}

function scrollToSection(id: string) {
  const el = document.getElementById(id)
  if (el) {
    el.scrollIntoView({ behavior: 'smooth', block: 'start' })
  }
}

function handleStartChat() {
  scrollToSection('rag-chat')
  heroRef.value?.focusInput()
}

function handleAskDetail(prompt: string) {
  scrollToSection('rag-chat')
  window.setTimeout(() => {
    heroRef.value?.askQuestion(prompt)
  }, 320)
}

async function handleCopyEmail() {
  try {
    await navigator.clipboard.writeText(SITE_PROFILE.email)
    showToast(`已复制邮箱：${SITE_PROFILE.email}`)
  } catch {
    showToast(`邮箱地址：${SITE_PROFILE.email}`)
  }
}

function handleReplayIntro() {
  window.scrollTo({ top: 0, behavior: 'smooth' })
  replayTrigger.value += 1
}
</script>

<template>
  <IntroSplash :replay-trigger="replayTrigger" @finish="heroRef?.focusInput()" />

  <div class="page-shell">
    <!-- Top Editorial Navigation Bar -->
    <header class="site-header">
      <div class="container header-inner">
        <a href="#rag-chat" class="brand-lockup" @click.prevent="scrollToSection('rag-chat')">
          <span class="brand-sprout" aria-hidden="true">
            <svg viewBox="0 0 36 36" fill="none">
              <!-- Soil mound -->
              <path d="M5 29 C10 24, 26 24, 31 29 Z" fill="#9C734B" />
              <!-- Stem -->
              <path d="M18 26 V14" stroke="#2E422B" stroke-width="2" stroke-linecap="round" />
              <!-- Left Leaf -->
              <path d="M18 18 C11 16 8 10 13 8 C17 10 18 14 18 18Z" fill="#5C7A52" />
              <!-- Right Leaf -->
              <path d="M18 15 C25 13 28 7 23 5 C19 7 18 11 18 15Z" fill="#2E422B" />
            </svg>
          </span>
          <span class="brand-text">
            <span class="brand-name">{{ SITE_PROFILE.siteName }}</span>
            <span class="brand-sub">{{ SITE_PROFILE.siteSub }}</span>
          </span>
        </a>

        <nav class="main-nav" aria-label="主导航">
          <a href="#about" @click.prevent="scrollToSection('about')">关于我</a>
          <a href="#rag-chat" @click.prevent="scrollToSection('rag-chat')">RAG问答</a>
          <a href="#projects" @click.prevent="scrollToSection('projects')">项目经验</a>
          <a href="#works" @click.prevent="scrollToSection('works')">个人作品</a>
          <a href="#contact" @click.prevent="scrollToSection('contact')">联系我</a>
        </nav>

        <button id="nav-start-chat-btn" type="button" class="nav-cta" @click="handleStartChat">
          开启对话
        </button>
      </div>
    </header>

    <main>
      <HeroRagPanel
        ref="heroRef"
        @copy-email="handleCopyEmail"
        @open-wechat="wechatModalOpen = true"
        @scroll-to="scrollToSection"
      />

      <ModuleCards @ask-detail="handleAskDetail" />
    </main>

    <ContactFooter
      :wechat-modal-open="wechatModalOpen"
      @copy-email="handleCopyEmail"
      @open-wechat="wechatModalOpen = true"
      @close-wechat="wechatModalOpen = false"
      @replay-intro="handleReplayIntro"
    />

    <!-- Editorial Toast Notification -->
    <Transition name="toast-pop">
      <div v-if="toastMessage" class="toast-banner" role="status" aria-live="polite">
        ✓ {{ toastMessage }}
      </div>
    </Transition>
  </div>
</template>

<style scoped>
.page-shell {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.site-header {
  position: sticky;
  top: 0;
  z-index: 200;
  background: rgba(250, 248, 243, 0.92);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--border-soft);
}

.header-inner {
  height: 70px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
}

.brand-lockup {
  display: inline-flex;
  align-items: center;
  gap: 10px;
}

.brand-sprout {
  width: 34px;
  height: 34px;
  display: inline-flex;
}

.brand-text {
  display: flex;
  flex-direction: column;
  line-height: 1.18;
}

.brand-name {
  font-family: var(--font-serif);
  font-size: 1.12rem;
  font-weight: 700;
  color: var(--text-forest);
}

.brand-sub {
  font-size: 0.66rem;
  letter-spacing: 0.13em;
  color: var(--text-sage);
  font-weight: 600;
}

.main-nav {
  display: flex;
  align-items: center;
  gap: 26px;
}

.main-nav a {
  font-size: 0.9rem;
  font-weight: 500;
  color: var(--text-forest);
  position: relative;
  padding: 4px 0;
  transition: color 0.2s ease;
}

.main-nav a::after {
  content: '';
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  height: 1.5px;
  background: var(--accent-orange);
  transform: scaleX(0);
  transform-origin: center;
  transition: transform 0.2s ease;
}

.main-nav a:hover {
  color: var(--text-sage);
}

.main-nav a:hover::after {
  transform: scaleX(1);
}

.nav-cta {
  padding: 8px 18px;
  border-radius: 10px;
  border: 1.5px solid var(--accent-orange);
  background: #FFF9EF;
  color: #B96914;
  font-size: 0.88rem;
  font-weight: 600;
  transition: all 0.2s ease;
}

.nav-cta:hover {
  background: var(--accent-orange);
  color: #FFFFFF;
  box-shadow: 0 5px 14px rgba(242, 159, 61, 0.28);
}

/* Toast */
.toast-banner {
  position: fixed;
  left: 50%;
  bottom: 28px;
  transform: translateX(-50%);
  z-index: 1100;
  background: var(--text-forest);
  color: var(--bg-cream);
  padding: 10px 20px;
  border-radius: var(--radius-pill);
  font-size: 0.86rem;
  box-shadow: 0 10px 26px rgba(20, 32, 18, 0.26);
}

.toast-pop-enter-active,
.toast-pop-leave-active {
  transition: opacity 0.22s ease, transform 0.22s ease;
}

.toast-pop-enter-from,
.toast-pop-leave-to {
  opacity: 0;
  transform: translate(-50%, 10px);
}

@media (max-width: 820px) {
  .main-nav {
    display: none;
  }

  .header-inner {
    height: 62px;
  }
}
</style>
