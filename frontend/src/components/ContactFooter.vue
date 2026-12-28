<script setup lang="ts">
import { SITE_PROFILE } from '../data/portfolio'

const props = defineProps<{
  wechatModalOpen: boolean
}>()

const emit = defineEmits<{
  (e: 'copy-email'): void
  (e: 'open-wechat'): void
  (e: 'close-wechat'): void
  (e: 'replay-intro'): void
}>()
</script>

<template>
  <footer id="about" class="about-footer">
    <div class="container">
      <div class="section-header">
        <span class="section-icon" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none">
            <circle cx="12" cy="10" r="6" fill="#FBF1D6" stroke="#5C7A52" stroke-width="1.6" />
            <circle cx="12" cy="10" r="2.2" fill="#F29F3D" />
            <path d="M12 16V21" stroke="#5C7A52" stroke-width="1.6" stroke-linecap="round" />
          </svg>
        </span>
        <h2>关于我</h2>
        <span class="section-en">ABOUT ME</span>
      </div>

      <!-- Editorial About & Contact Card -->
      <div id="contact" class="about-card">
        <div class="about-avatar">
          <img src="/assets/figure-hero.jpg" alt="Kira 手办头像" />
        </div>

        <div class="about-body">
          <p class="about-bio">{{ SITE_PROFILE.aboutBio }}</p>

          <div class="about-hobbies">
            <span class="hobbies-label">日常爱好：</span>
            <span
              v-for="hobby in SITE_PROFILE.hobbies"
              :key="hobby"
              class="tag-pill tag-pill--sage"
            >
              {{ hobby }}
            </span>
          </div>

          <div class="contact-links">
            <button
              id="contact-copy-email"
              type="button"
              class="contact-action"
              @click="emit('copy-email')"
            >
              <svg viewBox="0 0 24 24" fill="none" aria-hidden="true">
                <rect x="3" y="5" width="18" height="14" rx="2" stroke="currentColor" stroke-width="1.8" />
                <path d="M4 7L12 13L20 7" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" />
              </svg>
              <span>{{ SITE_PROFILE.email }}</span>
              <span class="copy-hint">复制</span>
            </button>

            <button
              id="contact-wechat-btn"
              type="button"
              class="contact-action"
              @click="emit('open-wechat')"
            >
              <svg viewBox="0 0 24 24" fill="none" aria-hidden="true">
                <path
                  d="M9.5 16.5C5.9 16.5 3 14.1 3 11.1C3 8.1 5.9 5.7 9.5 5.7C13.1 5.7 16 8.1 16 11.1C16 14.1 13.1 16.5 9.5 16.5Z"
                  stroke="currentColor"
                  stroke-width="1.7"
                />
                <path
                  d="M15.8 10.6C18.7 10.9 21 12.8 21 15.1C21 16.5 20.1 17.8 18.7 18.6L19.3 20.5L17.1 19.4C16.3 19.6 15.5 19.7 14.7 19.7C12.3 19.7 10.2 18.5 9.3 16.8"
                  stroke="currentColor"
                  stroke-width="1.7"
                  stroke-linecap="round"
                />
              </svg>
              <span>WeChat</span>
            </button>

            <a
              id="contact-github-link"
              :href="SITE_PROFILE.githubUrl"
              target="_blank"
              rel="noopener noreferrer"
              class="contact-action"
            >
              <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
                <path
                  d="M12 2C6.477 2 2 6.484 2 12.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.53 1.032 1.53 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0112 6.844c.85.004 1.705.115 2.504.337 1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.202 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.943.359.309.678.92.678 1.855 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.019 10.019 0 0022 12.017C22 6.484 17.522 2 12 2z"
                />
              </svg>
              <span>GitHub</span>
            </a>

            <a
              id="contact-resume-download"
              :href="SITE_PROFILE.resumeUrl"
              download="Farm-Resume-全栈开发.pdf"
              class="contact-action contact-action--primary"
            >
              <svg viewBox="0 0 24 24" fill="none" aria-hidden="true">
                <path d="M12 4V15M12 15L8 11M12 15L16 11" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" />
                <path d="M4 18.5H20" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" />
              </svg>
              <span>下载简历 PDF</span>
            </a>
          </div>
        </div>
      </div>

      <!-- Subtle Editorial Colophon -->
      <div class="footer-colophon">
        <span>© 2026 {{ SITE_PROFILE.siteName }} · Vintage Organic Editorial Portfolio</span>
        <button id="replay-intro-btn" type="button" class="replay-link" @click="emit('replay-intro')">
          🥕 重播开场动画
        </button>
      </div>
    </div>

    <!-- WeChat QR Modal -->
    <Teleport to="body">
      <Transition name="qr-fade">
        <div
          v-if="props.wechatModalOpen"
          id="wechat-qr-modal"
          class="qr-backdrop"
          role="dialog"
          aria-modal="true"
          aria-label="微信联系二维码"
          @click.self="emit('close-wechat')"
        >
          <div class="qr-card">
            <button type="button" class="qr-close" aria-label="关闭" @click="emit('close-wechat')">
              ✕
            </button>
            <div class="qr-eyebrow">WECHAT CONTACT</div>
            <h3>扫码加我微信直接聊</h3>
            <div class="qr-box" aria-label="Kira 微信二维码">
              <img :src="SITE_PROFILE.wechatQrUrl" alt="Kira 微信二维码" class="qr-img" />
            </div>
            <p class="qr-tip">备注“技术交流 / 招聘合作”，回复会更直接～</p>
          </div>
        </div>
      </Transition>
    </Teleport>
  </footer>
</template>

<style scoped>
.about-footer {
  padding: 20px 0 42px;
}

.about-card {
  background: var(--bg-card);
  border: 1px solid var(--border-soft);
  border-radius: 16px;
  padding: 24px 26px;
  display: grid;
  grid-template-columns: 112px minmax(0, 1fr);
  gap: 24px;
  align-items: center;
  box-shadow: var(--shadow-editorial);
}

.about-avatar {
  width: 112px;
  height: 112px;
  border-radius: 14px;
  overflow: hidden;
  border: 1px solid var(--border-soft);
  background: #E4DCCF;
}

.about-avatar img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center 22%;
}

.about-bio {
  font-size: 0.94rem;
  line-height: 1.72;
  color: var(--text-forest);
  margin-bottom: 12px;
}

.about-hobbies {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 7px;
  margin-bottom: 16px;
}

.hobbies-label {
  font-size: 0.82rem;
  color: var(--text-sage);
  font-weight: 500;
}

.contact-links {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}

.contact-action {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 8px 14px;
  border-radius: var(--radius-pill);
  border: 1px solid var(--border-soft);
  background: var(--bg-cream);
  color: var(--text-forest);
  font-size: 0.83rem;
  font-weight: 500;
  transition: all 0.2s ease;
}

.contact-action svg {
  width: 15px;
  height: 15px;
  color: var(--text-sage);
}

.contact-action:hover {
  border-color: var(--text-sage);
  background: var(--bg-sage-soft);
}

.copy-hint {
  font-size: 0.72rem;
  padding: 1px 6px;
  border-radius: var(--radius-pill);
  background: var(--bg-mustard-soft);
  color: #7D5A12;
}

.contact-action--primary {
  border-color: var(--accent-orange);
  background: var(--accent-orange);
  color: #FFFFFF;
}

.contact-action--primary svg {
  color: #FFFFFF;
}

.contact-action--primary:hover {
  background: #E28B26;
  border-color: #E28B26;
}

.footer-colophon {
  margin-top: 26px;
  padding-top: 18px;
  border-top: 1px solid var(--border-soft);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  font-size: 0.8rem;
  color: var(--text-muted);
}

.replay-link {
  border: none;
  background: transparent;
  color: var(--text-sage);
  font-size: 0.8rem;
  padding: 4px 8px;
  border-radius: var(--radius-pill);
  transition: background-color 0.2s ease, color 0.2s ease;
}

.replay-link:hover {
  background: var(--bg-sage-soft);
  color: var(--text-forest);
}

/* WeChat QR Modal */
.qr-backdrop {
  position: fixed;
  inset: 0;
  z-index: 950;
  background: rgba(31, 45, 29, 0.5);
  backdrop-filter: blur(4px);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
}

.qr-card {
  position: relative;
  width: 100%;
  max-width: 340px;
  background: var(--bg-cream);
  border: 1px solid var(--border-soft);
  border-radius: 20px;
  padding: 28px 24px 24px;
  text-align: center;
  box-shadow: 0 20px 50px rgba(20, 32, 18, 0.28);
}

.qr-close {
  position: absolute;
  top: 14px;
  right: 14px;
  width: 32px;
  height: 32px;
  border-radius: 50%;
  border: 1px solid var(--border-soft);
  background: var(--bg-card);
  color: var(--text-forest);
}

.qr-eyebrow {
  font-size: 0.72rem;
  letter-spacing: 0.14em;
  color: var(--text-sage);
  margin-bottom: 4px;
}

.qr-card h3 {
  font-size: 1.18rem;
  margin-bottom: 16px;
}

.qr-box {
  width: 204px;
  height: 204px;
  margin: 0 auto 14px;
  padding: 10px;
  background: #FFFFFF;
  border: 1px solid var(--border-soft);
  border-radius: 14px;
}

.qr-img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  border-radius: 8px;
}

.qr-id {
  font-size: 0.88rem;
  color: var(--text-forest);
  margin-bottom: 4px;
}

.qr-tip {
  font-size: 0.78rem;
  color: var(--text-muted);
}

.qr-fade-enter-active,
.qr-fade-leave-active {
  transition: opacity 0.2s ease;
}
.qr-fade-enter-from,
.qr-fade-leave-to {
  opacity: 0;
}

@media (max-width: 680px) {
  .about-card {
    grid-template-columns: 1fr;
    text-align: left;
    padding: 20px;
  }

  .about-avatar {
    width: 84px;
    height: 84px;
  }

  .footer-colophon {
    flex-direction: column;
    align-items: flex-start;
  }
}
</style>
