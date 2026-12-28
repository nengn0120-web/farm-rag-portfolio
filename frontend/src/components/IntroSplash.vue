<script setup lang="ts">
import { onMounted, onBeforeUnmount, ref, watch } from 'vue'

const STORAGE_KEY = 'farm_portfolio_intro_seen_v1'
const DURATION_MS = 2600

const props = defineProps<{
  replayTrigger: number
}>()

const emit = defineEmits<{
  (e: 'finish'): void
}>()

const visible = ref(false)
const leaving = ref(false)
let timer: number | null = null

function clearTimer() {
  if (timer !== null) {
    window.clearTimeout(timer)
    timer = null
  }
}

function startSplash(ignoreStorage = false) {
  clearTimer()
  if (!ignoreStorage) {
    try {
      if (localStorage.getItem(STORAGE_KEY) === '1') {
        visible.value = false
        return
      }
    } catch {
      // Ignore storage restrictions
    }
  }

  leaving.value = false
  visible.value = true
  timer = window.setTimeout(() => {
    closeSplash()
  }, DURATION_MS)
}

function closeSplash() {
  clearTimer()
  try {
    localStorage.setItem(STORAGE_KEY, '1')
  } catch {
    // Ignore storage restrictions
  }
  leaving.value = true
  window.setTimeout(() => {
    visible.value = false
    leaving.value = false
    emit('finish')
  }, 360)
}

onMounted(() => {
  startSplash(false)
})

watch(
  () => props.replayTrigger,
  (val) => {
    if (val > 0) {
      startSplash(true)
    }
  }
)

onBeforeUnmount(() => {
  clearTimer()
})
</script>

<template>
  <Transition name="splash-fade">
    <div
      v-if="visible"
      id="intro-splash"
      class="splash-overlay"
      :class="{ 'is-leaving': leaving }"
      role="dialog"
      aria-label="开场动画：Kira 追胡萝卜"
    >
      <!-- Subtle corner botanical line art -->
      <svg class="corner-sprig corner-sprig--tl" viewBox="0 0 120 120" fill="none" aria-hidden="true">
        <path d="M14 104C22 62 48 30 96 18" stroke="#5C7A52" stroke-width="1.4" stroke-linecap="round" opacity="0.45" />
        <path d="M36 66C24 58 20 46 28 38C36 44 40 54 36 66Z" stroke="#5C7A52" stroke-width="1.3" fill="#EBF0E6" opacity="0.7" />
        <path d="M58 42C52 28 58 18 68 18C70 28 66 38 58 42Z" stroke="#5C7A52" stroke-width="1.3" fill="#EBF0E6" opacity="0.7" />
      </svg>

      <div class="splash-stage">
        <div class="splash-badge">KIRA'S DIGITAL FARM</div>
        <h2 class="splash-title">正在推开 Kira 的数字农场篱笆门…</h2>

        <!-- Chase-the-carrot lightweight CSS/SVG animation track -->
        <div class="chase-track" aria-hidden="true">
          <!-- Dotted meadow path -->
          <svg class="track-ground" viewBox="0 0 520 70" fill="none">
            <path
              d="M16 52 Q 130 40, 260 52 T 504 48"
              stroke="#5C7A52"
              stroke-width="2"
              stroke-dasharray="6 8"
              stroke-linecap="round"
              opacity="0.45"
            />
            <!-- Sprouts along the meadow -->
            <g class="sprout sprout-1" transform="translate(115, 42)">
              <path d="M0 10 L0 0" stroke="#5C7A52" stroke-width="1.6" stroke-linecap="round" />
              <path d="M0 4 C-7 1 -9 -5 -2 -6 C1 -4 1 1 0 4Z" fill="#5C7A52" opacity="0.7" />
              <path d="M0 2 C7 -1 9 -7 2 -8 C-1 -5 -1 0 0 2Z" fill="#5C7A52" opacity="0.85" />
            </g>
            <g class="sprout sprout-2" transform="translate(275, 44)">
              <path d="M0 10 L0 0" stroke="#5C7A52" stroke-width="1.6" stroke-linecap="round" />
              <path d="M0 4 C-7 1 -9 -5 -2 -6 C1 -4 1 1 0 4Z" fill="#5C7A52" opacity="0.7" />
              <path d="M0 2 C7 -1 9 -7 2 -8 C-1 -5 -1 0 0 2Z" fill="#5C7A52" opacity="0.85" />
            </g>
            <g class="sprout sprout-3" transform="translate(415, 42)">
              <path d="M0 10 L0 0" stroke="#5C7A52" stroke-width="1.6" stroke-linecap="round" />
              <path d="M0 3 C-6 0 -8 -5 -2 -6 C1 -3 1 1 0 3Z" fill="#5C7A52" opacity="0.8" />
            </g>
          </svg>

          <!-- Chasing Figure Avatar -->
          <div class="runner-figure">
            <div class="runner-avatar">
              <img src="/assets/figure-hero.jpg" alt="Kira 手办" />
            </div>
            <span class="dust-puff dust-1"></span>
            <span class="dust-puff dust-2"></span>
          </div>

          <!-- Bouncing SVG Carrot -->
          <div class="runner-carrot">
            <svg viewBox="0 0 56 56" fill="none">
              <!-- Leaves -->
              <path d="M35 16 C39 8, 46 8, 45 14 C41 16, 38 17, 35 16Z" fill="#5C7A52" />
              <path d="M34 15 C34 6, 40 3, 42 9 C39 13, 36 15, 34 15Z" fill="#2E422B" />
              <path d="M36 18 C43 14, 49 17, 46 22 C42 22, 38 20, 36 18Z" fill="#5C7A52" />
              <!-- Carrot Body -->
              <path
                d="M33 17 C38 20, 39 26, 34 32 L18 44 C14 47, 10 43, 13 39 L24 22 C27 17, 30 15, 33 17Z"
                fill="#F29F3D"
                stroke="#2E422B"
                stroke-width="1.8"
                stroke-linejoin="round"
              />
              <!-- Subtle Carrot Ridges -->
              <path d="M26 25 L30 28" stroke="#FAF8F3" stroke-width="1.6" stroke-linecap="round" opacity="0.85" />
              <path d="M21 32 L25 35" stroke="#FAF8F3" stroke-width="1.6" stroke-linecap="round" opacity="0.85" />
            </svg>
          </div>
        </div>

        <!-- Progress bar -->
        <div class="splash-progress">
          <div class="splash-progress__fill"></div>
        </div>
        <p class="splash-caption">追上这根胡萝卜，就开启对话 🥕</p>
      </div>

      <!-- Bottom-right Skip Button -->
      <button id="skip-intro-btn" type="button" class="skip-btn" @click="closeSplash">
        跳过动画 / 直接对话
        <span aria-hidden="true">→</span>
      </button>
    </div>
  </Transition>
</template>

<style scoped>
.splash-overlay {
  position: fixed;
  inset: 0;
  z-index: 1000;
  background-color: var(--bg-cream);
  background-image:
    radial-gradient(rgba(92, 122, 82, 0.05) 1px, transparent 0);
  background-size: 28px 28px;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px;
  transition: opacity 0.36s ease, transform 0.36s ease;
}

.splash-overlay.is-leaving {
  opacity: 0;
  transform: scale(1.015);
}

.corner-sprig {
  position: absolute;
  width: 120px;
  height: 120px;
  pointer-events: none;
}

.corner-sprig--tl {
  top: 20px;
  left: 20px;
}

.splash-stage {
  width: 100%;
  max-width: 540px;
  text-align: center;
  padding: 36px 28px 32px;
  background: rgba(255, 255, 255, 0.72);
  border: 1px solid var(--border-soft);
  border-radius: 24px;
  box-shadow: var(--shadow-editorial);
}

.splash-badge {
  display: inline-block;
  font-family: var(--font-serif);
  font-size: 0.75rem;
  letter-spacing: 0.16em;
  color: var(--text-sage);
  margin-bottom: 10px;
}

.splash-title {
  font-size: 1.38rem;
  color: var(--text-forest);
  margin-bottom: 24px;
}

.chase-track {
  position: relative;
  height: 112px;
  width: 100%;
  overflow: hidden;
  margin-bottom: 18px;
}

.track-ground {
  position: absolute;
  bottom: 4px;
  left: 0;
  width: 100%;
  height: 70px;
}

.runner-figure {
  position: absolute;
  bottom: 20px;
  left: 4%;
  display: flex;
  align-items: center;
  animation: chase-figure 2.4s cubic-bezier(0.32, 0.08, 0.24, 1) forwards;
}

.runner-avatar {
  width: 68px;
  height: 68px;
  border-radius: 50%;
  overflow: hidden;
  border: 2.5px solid var(--text-sage);
  background: #E4DCCF;
  box-shadow: 0 8px 18px rgba(46, 66, 43, 0.16);
  animation: hop-figure 0.42s ease-in-out infinite alternate;
}

.runner-avatar img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center 18%;
}

.dust-puff {
  position: absolute;
  left: -14px;
  bottom: 4px;
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: var(--border-soft);
  opacity: 0;
  animation: puff 0.55s ease-out infinite;
}

.dust-2 {
  left: -24px;
  bottom: 10px;
  width: 7px;
  height: 7px;
  animation-delay: 0.22s;
}

.runner-carrot {
  position: absolute;
  bottom: 26px;
  left: 26%;
  width: 48px;
  height: 48px;
  animation: chase-carrot 2.4s cubic-bezier(0.28, 0.12, 0.22, 1) forwards;
}

.runner-carrot svg {
  width: 100%;
  height: 100%;
  animation: bob-carrot 0.36s ease-in-out infinite alternate;
  filter: drop-shadow(0 5px 8px rgba(242, 159, 61, 0.28));
}

.sprout {
  transform-origin: bottom center;
  animation: pop-sprout 0.6s ease-out both;
}

.sprout-1 { animation-delay: 0.3s; }
.sprout-2 { animation-delay: 0.9s; }
.sprout-3 { animation-delay: 1.5s; }

.splash-progress {
  width: 220px;
  height: 5px;
  margin: 0 auto 12px;
  background: var(--bg-parchment);
  border-radius: var(--radius-pill);
  overflow: hidden;
}

.splash-progress__fill {
  height: 100%;
  width: 0;
  background: linear-gradient(90deg, var(--text-sage), var(--accent-orange));
  border-radius: var(--radius-pill);
  animation: fill-progress 2.5s linear forwards;
}

.splash-caption {
  font-size: 0.86rem;
  color: var(--text-sage);
}

.skip-btn {
  position: fixed;
  right: 28px;
  bottom: 28px;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 10px 18px;
  border-radius: var(--radius-pill);
  border: 1.5px solid var(--accent-orange);
  background: var(--bg-card);
  color: var(--text-forest);
  font-size: 0.88rem;
  font-weight: 500;
  box-shadow: 0 6px 18px rgba(242, 159, 61, 0.18);
  transition: background-color 0.2s ease, color 0.2s ease, transform 0.2s ease;
}

.skip-btn:hover {
  background: var(--accent-orange);
  color: #FFFFFF;
  transform: translateY(-1px);
}

@keyframes chase-figure {
  0% { transform: translateX(0); }
  100% { transform: translateX(310px); }
}

@keyframes chase-carrot {
  0% { transform: translateX(0); }
  100% { transform: translateX(285px); }
}

@keyframes hop-figure {
  0% { transform: translateY(0) rotate(-3deg); }
  100% { transform: translateY(-9px) rotate(4deg); }
}

@keyframes bob-carrot {
  0% { transform: translateY(0) rotate(-8deg); }
  100% { transform: translateY(-12px) rotate(10deg); }
}

@keyframes puff {
  0% { transform: translate(0, 0) scale(0.6); opacity: 0.7; }
  100% { transform: translate(-18px, -8px) scale(1.4); opacity: 0; }
}

@keyframes pop-sprout {
  0% { opacity: 0; }
  100% { opacity: 1; }
}

@keyframes fill-progress {
  0% { width: 0%; }
  100% { width: 100%; }
}

.splash-fade-leave-active {
  transition: opacity 0.35s ease;
}
.splash-fade-leave-to {
  opacity: 0;
}

@media (max-width: 600px) {
  .splash-stage {
    padding: 28px 18px 24px;
  }
  .splash-title {
    font-size: 1.15rem;
  }
  .runner-avatar {
    width: 56px;
    height: 56px;
  }
  @keyframes chase-figure {
    0% { transform: translateX(0); }
    100% { transform: translateX(170px); }
  }
  @keyframes chase-carrot {
    0% { transform: translateX(0); }
    100% { transform: translateX(155px); }
  }
  .skip-btn {
    right: 16px;
    bottom: 18px;
    padding: 9px 15px;
    font-size: 0.82rem;
  }
}
</style>
