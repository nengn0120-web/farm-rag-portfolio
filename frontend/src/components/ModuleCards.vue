<script setup lang="ts">
import { onBeforeUnmount, onMounted, ref } from 'vue'
import {
  EXPERIENCES,
  PROJECTS,
  WORKS,
  type ExperienceItem,
  type ProjectItem,
  type WorkItem,
} from '../data/portfolio'

type ModalSelection =
  | { kind: 'experience'; item: ExperienceItem }
  | { kind: 'project'; item: ProjectItem }
  | { kind: 'work'; item: WorkItem }

const emit = defineEmits<{
  (e: 'ask-detail', prompt: string): void
}>()

const activeModal = ref<ModalSelection | null>(null)

function openModal(selection: ModalSelection) {
  activeModal.value = selection
  document.body.style.overflow = 'hidden'
}

function closeModal() {
  activeModal.value = null
  document.body.style.overflow = ''
}

function handleAskAvatar(prompt: string) {
  closeModal()
  emit('ask-detail', prompt)
}

function handleKeydown(e: KeyboardEvent) {
  if (e.key === 'Escape' && activeModal.value) {
    closeModal()
  }
}

onMounted(() => {
  window.addEventListener('keydown', handleKeydown)
})

onBeforeUnmount(() => {
  window.removeEventListener('keydown', handleKeydown)
  document.body.style.overflow = ''
})
</script>

<template>
  <!-- 1. 经历 EXPERIENCE -->
  <section id="experience" class="module-section">
    <div class="container">
      <div class="section-header">
        <span class="section-icon" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none">
            <path d="M12 20V11" stroke="#5C7A52" stroke-width="1.8" stroke-linecap="round" />
            <path d="M12 13C7 11 5.5 6.5 9.5 5C12 6.5 12 10 12 13Z" fill="#A9BE96" stroke="#5C7A52" stroke-width="1.4" />
            <path d="M12 11C17 9 18.5 4.5 14.5 3C12 4.5 12 8 12 11Z" fill="#F5B841" stroke="#5C7A52" stroke-width="1.4" />
          </svg>
        </span>
        <h2>经历</h2>
        <span class="section-en">EXPERIENCE</span>
      </div>

      <div class="cards-grid cards-grid--3">
        <article
          v-for="exp in EXPERIENCES"
          :key="exp.id"
          :id="`card-${exp.id}`"
          class="exp-card"
          tabindex="0"
          role="button"
          @click="openModal({ kind: 'experience', item: exp })"
          @keydown.enter.prevent="openModal({ kind: 'experience', item: exp })"
        >
          <div class="exp-card__period">{{ exp.period }}</div>
          <h3 class="exp-card__title">{{ exp.title }}</h3>
          <div class="exp-card__tags">
            <span
              v-for="tag in exp.tags"
              :key="tag.label"
              class="tag-pill"
              :class="`tag-pill--${tag.variant}`"
            >
              {{ tag.label }}
            </span>
          </div>
          <p class="exp-card__summary">{{ exp.summary }}</p>
          <div class="card-more-cue">点击查看详情 →</div>
        </article>
      </div>
    </div>
  </section>

  <!-- 2. 项目经验 PROJECTS (Deep Forest Green Banner #2E422B) -->
  <section id="projects" class="projects-band">
    <div class="container">
      <div class="section-header section-header--dark">
        <span class="section-icon" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none">
            <rect x="3" y="4" width="18" height="16" rx="3" stroke="#F5B841" stroke-width="1.7" fill="rgba(245,184,65,0.14)" />
            <path d="M7 9H17M7 13H14M7 16.5H11" stroke="#FAF8F3" stroke-width="1.5" stroke-linecap="round" />
          </svg>
        </span>
        <h2>项目经验</h2>
        <span class="section-en">PROJECTS</span>
      </div>

      <div class="cards-grid cards-grid--3">
        <article
          v-for="proj in PROJECTS"
          :key="proj.id"
          :id="`card-${proj.id}`"
          class="project-card"
          tabindex="0"
          role="button"
          @click="openModal({ kind: 'project', item: proj })"
          @keydown.enter.prevent="openModal({ kind: 'project', item: proj })"
        >
          <h3 class="project-card__title">{{ proj.title }}</h3>

          <div class="project-card__tags">
            <span
              v-for="tag in proj.tags"
              :key="tag.label"
              class="tag-pill"
              :class="`tag-pill--${tag.variant}`"
            >
              {{ tag.label }}
            </span>
          </div>

          <div class="project-card__body">
            <!-- Crisp Editorial Thumbnail SVG -->
            <div class="project-thumb" aria-hidden="true">
              <!-- Yixiao Multi-Tenant ERP Architecture -->
              <svg v-if="proj.thumbnailType === 'yixiao'" viewBox="0 0 110 78" fill="none">
                <rect width="110" height="78" rx="7" fill="#F6F3EC" stroke="#E5E0D5" />
                <rect x="8" y="8" width="24" height="62" rx="4" fill="#EBF0E6" />
                <rect x="12" y="14" width="16" height="4" rx="2" fill="#5C7A52" opacity="0.6" />
                <rect x="12" y="23" width="14" height="3" rx="1.5" fill="#5C7A52" opacity="0.35" />
                <rect x="12" y="30" width="16" height="3" rx="1.5" fill="#5C7A52" opacity="0.35" />
                <rect x="38" y="10" width="62" height="16" rx="4" fill="#FFFFFF" stroke="#E5E0D5" />
                <rect x="43" y="15" width="38" height="3.5" rx="1.5" fill="#2E422B" opacity="0.7" />
                <rect x="43" y="21" width="26" height="2.5" rx="1" fill="#5C7A52" opacity="0.45" />
                <rect x="48" y="31" width="52" height="14" rx="4" fill="#2E422B" />
                <rect x="54" y="36" width="34" height="3" rx="1.5" fill="#FAF8F3" opacity="0.85" />
                <rect x="38" y="53" width="48" height="15" rx="7.5" fill="#FFFFFF" stroke="#E5E0D5" />
                <circle cx="94" cy="60.5" r="7.5" fill="#F29F3D" />
              </svg>

              <!-- Manufacturing Enterprise Agent Plugin -->
              <svg v-else-if="proj.thumbnailType === 'agent'" viewBox="0 0 110 78" fill="none">
                <rect width="110" height="78" rx="7" fill="#3B5437" />
                <path d="M32 39 H50 M62 26 L78 26 M62 52 L78 52" stroke="#F5B841" stroke-width="1.6" stroke-dasharray="3 2" />
                <rect x="10" y="24" width="24" height="30" rx="5" fill="#5C7A52" stroke="#FAF8F3" stroke-width="1.2" />
                <circle cx="22" cy="39" r="5" fill="#F5B841" />
                <rect x="46" y="20" width="20" height="38" rx="5" fill="#FAF8F3" />
                <rect x="50" y="27" width="12" height="4" rx="2" fill="#2E422B" />
                <rect x="50" y="36" width="12" height="4" rx="2" fill="#5C7A52" />
                <rect x="50" y="45" width="12" height="4" rx="2" fill="#F29F3D" />
                <rect x="78" y="16" width="22" height="18" rx="4" fill="#4E6D47" stroke="#A9BE96" stroke-width="1.2" />
                <rect x="78" y="44" width="22" height="18" rx="4" fill="#4E6D47" stroke="#A9BE96" stroke-width="1.2" />
              </svg>

              <!-- ShortVerse-AI Stream & Quota Flow -->
              <svg v-else viewBox="0 0 110 78" fill="none">
                <rect width="110" height="78" rx="7" fill="#F6F3EC" stroke="#E5E0D5" />
                <path d="M28 24 H48 M28 54 H48 M62 39 H82" stroke="#5C7A52" stroke-width="1.6" stroke-dasharray="3 2" />
                <path d="M46 24 L52 36 M46 54 L52 42" stroke="#5C7A52" stroke-width="1.5" />
                <rect x="10" y="15" width="20" height="18" rx="4" fill="#EBF0E6" stroke="#5C7A52" stroke-width="1.2" />
                <rect x="10" y="45" width="20" height="18" rx="4" fill="#EBF0E6" stroke="#5C7A52" stroke-width="1.2" />
                <rect x="46" y="29" width="20" height="20" rx="5" fill="#FBF1D6" stroke="#F29F3D" stroke-width="1.4" />
                <rect x="80" y="29" width="20" height="20" rx="5" fill="#2E422B" />
                <circle cx="90" cy="39" r="3.5" fill="#F5B841" />
              </svg>
            </div>

            <p class="project-card__summary">{{ proj.summary }}</p>
          </div>

          <div class="project-card__footer">
            <a
              v-if="proj.githubUrl"
              :href="proj.githubUrl"
              target="_blank"
              rel="noopener noreferrer"
              class="github-pill"
              @click.stop
            >
              <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
                <path
                  d="M12 2C6.477 2 2 6.484 2 12.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.53 1.032 1.53 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0112 6.844c.85.004 1.705.115 2.504.337 1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.202 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.943.359.309.678.92.678 1.855 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.019 10.019 0 0022 12.017C22 6.484 17.522 2 12 2z"
                />
              </svg>
              <span>GitHub</span>
            </a>
            <span v-else class="project-badge-pill">{{ proj.badge }}</span>
            <span class="project-detail-cue">详情与架构 →</span>
          </div>
        </article>
      </div>
    </div>
  </section>

  <!-- 3. 个人作品 WORKS -->
  <section id="works" class="module-section">
    <div class="container">
      <div class="section-header">
        <span class="section-icon" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none">
            <rect x="3" y="4" width="18" height="16" rx="2.5" stroke="#5C7A52" stroke-width="1.6" fill="#FBF1D6" />
            <circle cx="9" cy="10" r="2" fill="#F29F3D" />
            <path d="M5 18L10.5 12.5L14 16L16.5 13.5L20 18H5Z" fill="#5C7A52" opacity="0.85" />
          </svg>
        </span>
        <h2>个人作品</h2>
        <span class="section-en">WORKS</span>
      </div>

      <div class="cards-grid cards-grid--3">
        <article
          v-for="work in WORKS"
          :key="work.id"
          :id="`card-${work.id}`"
          class="work-card"
          tabindex="0"
          role="button"
          @click="openModal({ kind: 'work', item: work })"
          @keydown.enter.prevent="openModal({ kind: 'work', item: work })"
        >
          <div class="work-card__cover">
            <img :src="work.coverImage" :alt="work.title" class="work-card__img" loading="lazy" />
          </div>

          <div class="work-card__content">
            <div class="work-card__category">{{ work.category }}</div>
            <h3 class="work-card__title">{{ work.title }}</h3>
            <p class="work-card__summary">{{ work.summary }}</p>
          </div>
        </article>
      </div>
    </div>
  </section>

  <!-- Editorial Detail Modal -->
  <Teleport to="body">
    <Transition name="modal-fade">
      <div
        v-if="activeModal"
        id="detail-modal"
        class="modal-backdrop"
        role="dialog"
        aria-modal="true"
        @click.self="closeModal"
      >
        <div class="modal-sheet">
          <button
            id="modal-close-btn"
            type="button"
            class="modal-close"
            aria-label="关闭详情"
            @click="closeModal"
          >
            ✕
          </button>

          <!-- Experience Detail -->
          <template v-if="activeModal.kind === 'experience'">
            <div class="modal-eyebrow">{{ activeModal.item.period }} · {{ activeModal.item.organization }}</div>
            <h3 class="modal-title">{{ activeModal.item.title }}</h3>
            <div class="modal-tags">
              <span
                v-for="tag in activeModal.item.tags"
                :key="tag.label"
                class="tag-pill"
                :class="`tag-pill--${tag.variant}`"
              >
                {{ tag.label }}
              </span>
            </div>
            <p class="modal-lead">{{ activeModal.item.detailText }}</p>
            <div class="modal-block">
              <h4>关键成果与职责</h4>
              <ul>
                <li v-for="point in activeModal.item.highlights" :key="point">{{ point }}</li>
              </ul>
            </div>
            <div class="modal-actions">
              <button
                type="button"
                class="ask-avatar-btn"
                @click="handleAskAvatar(activeModal.item.askPrompt)"
              >
                🥕 问问数字形象这个细节
              </button>
            </div>
          </template>

          <!-- Project Detail -->
          <template v-else-if="activeModal.kind === 'project'">
            <div class="modal-eyebrow">PROJECT DEEP DIVE</div>
            <h3 class="modal-title">{{ activeModal.item.title }}</h3>
            <div class="modal-tags">
              <span
                v-for="tag in activeModal.item.tags"
                :key="tag.label"
                class="tag-pill"
                :class="`tag-pill--${tag.variant}`"
              >
                {{ tag.label }}
              </span>
            </div>
            <p class="modal-lead">{{ activeModal.item.summary }}</p>

            <div class="modal-block">
              <h4>核心架构</h4>
              <ul>
                <li v-for="arch in activeModal.item.architecture" :key="arch">{{ arch }}</li>
              </ul>
            </div>
            <div class="modal-two-col">
              <div class="modal-note">
                <h4>核心难点</h4>
                <p>{{ activeModal.item.challenges }}</p>
              </div>
              <div class="modal-note">
                <h4>落地成果</h4>
                <p>{{ activeModal.item.outcomes }}</p>
              </div>
            </div>

            <div class="modal-actions">
              <button
                type="button"
                class="ask-avatar-btn"
                @click="handleAskAvatar(activeModal.item.askPrompt)"
              >
                🥕 问问数字形象这个细节
              </button>
              <a
                v-if="activeModal.item.githubUrl"
                :href="activeModal.item.githubUrl"
                target="_blank"
                rel="noopener noreferrer"
                class="modal-link-btn"
              >
                查看 GitHub 仓库 ↗
              </a>
            </div>
          </template>

          <!-- Work Detail -->
          <template v-else>
            <div class="modal-eyebrow">{{ activeModal.item.category }}</div>
            <h3 class="modal-title">{{ activeModal.item.title }}</h3>
            <p class="modal-lead">{{ activeModal.item.detailText }}</p>
            <div class="modal-gallery" :class="{ 'modal-gallery--single': activeModal.item.gallery.length === 1 }">
              <figure v-for="img in activeModal.item.gallery" :key="img.src" class="gallery-item">
                <img :src="img.src" :alt="img.caption" loading="lazy" />
                <figcaption>{{ img.caption }}</figcaption>
              </figure>
            </div>
            <div class="modal-block">
              <h4>创作标签与要素</h4>
              <div class="modal-tags">
                <span v-for="spec in activeModal.item.specs" :key="spec" class="tag-pill tag-pill--sage">
                  {{ spec }}
                </span>
              </div>
            </div>
            <div class="modal-actions">
              <button
                type="button"
                class="ask-avatar-btn"
                @click="handleAskAvatar(activeModal.item.askPrompt)"
              >
                🥕 问问数字形象这个细节
              </button>
            </div>
          </template>
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<style scoped>
.module-section {
  padding: 40px 0 48px;
}

.cards-grid {
  display: grid;
  gap: 20px;
}

.cards-grid--3 {
  grid-template-columns: repeat(3, minmax(0, 1fr));
}

/* 1. Experience Cards */
.exp-card {
  background: var(--bg-card);
  border: 1px solid var(--border-soft);
  border-radius: 14px;
  padding: 20px 22px 18px;
  display: flex;
  flex-direction: column;
  cursor: pointer;
  transition: transform 0.22s ease, box-shadow 0.22s ease, border-color 0.22s ease;
}

.exp-card:hover {
  transform: translateY(-3px);
  border-color: var(--text-sage);
  box-shadow: var(--shadow-card-hover);
}

.exp-card__period {
  font-size: 0.78rem;
  font-weight: 500;
  color: var(--text-sage);
  margin-bottom: 6px;
}

.exp-card__title {
  font-size: 1.06rem;
  line-height: 1.38;
  margin-bottom: 10px;
}

.exp-card__tags {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 12px;
}

.exp-card__summary {
  font-size: 0.84rem;
  line-height: 1.6;
  color: var(--text-muted);
  flex: 1;
}

.card-more-cue {
  margin-top: 14px;
  font-size: 0.78rem;
  font-weight: 500;
  color: var(--text-sage);
  opacity: 0.85;
}

/* 2. Projects Deep Forest Band (#2E422B) */
.projects-band {
  background-color: var(--bg-forest-band);
  padding: 48px 0 54px;
  position: relative;
}

.section-header--dark h2 {
  color: var(--bg-cream);
}

.section-header--dark .section-en {
  color: #B4C6A9;
}

.project-card {
  background: var(--bg-card);
  border-radius: 14px;
  padding: 20px 20px 16px;
  display: flex;
  flex-direction: column;
  cursor: pointer;
  box-shadow: 0 10px 26px rgba(17, 27, 16, 0.2);
  transition: transform 0.22s ease, box-shadow 0.22s ease;
}

.project-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 18px 34px rgba(17, 27, 16, 0.28);
}

.project-card__title {
  font-size: 1.05rem;
  margin-bottom: 10px;
}

.project-card__tags {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 14px;
}

.project-card__body {
  display: grid;
  grid-template-columns: 106px minmax(0, 1fr);
  gap: 12px;
  align-items: start;
  flex: 1;
  margin-bottom: 14px;
}

.project-thumb {
  width: 106px;
  border-radius: 7px;
  overflow: hidden;
  flex-shrink: 0;
}

.project-thumb svg {
  display: block;
  width: 100%;
  height: auto;
}

.project-card__summary {
  font-size: 0.82rem;
  line-height: 1.56;
  color: var(--text-muted);
}

.project-card__footer {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding-top: 10px;
  border-top: 1px solid #F0ECE3;
}

.github-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 5px 12px;
  border-radius: var(--radius-pill);
  border: 1px solid var(--border-soft);
  background: var(--bg-cream);
  color: var(--text-forest);
  font-size: 0.78rem;
  font-weight: 500;
  transition: all 0.2s ease;
}

.github-pill svg {
  width: 14px;
  height: 14px;
}

.github-pill:hover {
  background: var(--text-forest);
  color: var(--bg-cream);
  border-color: var(--text-forest);
}

.project-badge-pill {
  display: inline-flex;
  align-items: center;
  padding: 4px 10px;
  border-radius: var(--radius-pill);
  border: 1px solid var(--border-soft);
  background: var(--bg-cream);
  color: var(--text-sage);
  font-size: 0.74rem;
  font-weight: 500;
}

.project-detail-cue {
  font-size: 0.78rem;
  font-weight: 500;
  color: var(--text-sage);
}

/* 3. Works Cards */
.work-card {
  background: var(--bg-card);
  border: 1px solid var(--border-soft);
  border-radius: 14px;
  overflow: hidden;
  cursor: pointer;
  display: flex;
  flex-direction: column;
  transition: transform 0.22s ease, box-shadow 0.22s ease, border-color 0.22s ease;
}

.work-card:hover {
  transform: translateY(-3px);
  border-color: var(--text-sage);
  box-shadow: var(--shadow-card-hover);
}

.work-card__cover {
  width: 100%;
  aspect-ratio: 16 / 9;
  overflow: hidden;
  border-bottom: 1px solid #EFEAE0;
  background: #F1EAE0;
}

.work-card__img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center 25%;
  display: block;
  transition: transform 0.45s ease;
}

.work-card:hover .work-card__img {
  transform: scale(1.04);
}

.modal-gallery {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
  margin-bottom: 18px;
}

.modal-gallery--single {
  grid-template-columns: 1fr;
}

.gallery-item {
  margin: 0;
  background: var(--bg-card);
  border: 1px solid var(--border-soft);
  border-radius: 12px;
  overflow: hidden;
}

.gallery-item img {
  width: 100%;
  max-height: 280px;
  object-fit: cover;
  display: block;
}

.gallery-item figcaption {
  padding: 8px 10px;
  font-size: 0.76rem;
  color: var(--text-muted);
  text-align: center;
}

.work-card__content {
  padding: 16px 18px 18px;
}

.work-card__category {
  font-size: 0.74rem;
  color: var(--text-sage);
  margin-bottom: 4px;
}

.work-card__title {
  font-size: 1.04rem;
  margin-bottom: 6px;
}

.work-card__summary {
  font-size: 0.82rem;
  line-height: 1.56;
  color: var(--text-muted);
}

/* Detail Modal */
.modal-backdrop {
  position: fixed;
  inset: 0;
  z-index: 900;
  background: rgba(31, 45, 29, 0.52);
  backdrop-filter: blur(4px);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
}

.modal-sheet {
  position: relative;
  width: 100%;
  max-width: 600px;
  max-height: 86vh;
  overflow-y: auto;
  background: var(--bg-cream);
  border: 1px solid var(--border-soft);
  border-radius: 20px;
  padding: 30px 30px 26px;
  box-shadow: 0 24px 60px rgba(20, 32, 18, 0.28);
}

.modal-close {
  position: absolute;
  top: 18px;
  right: 18px;
  width: 34px;
  height: 34px;
  border-radius: 50%;
  border: 1px solid var(--border-soft);
  background: var(--bg-card);
  color: var(--text-forest);
  font-size: 0.9rem;
  transition: all 0.2s ease;
}

.modal-close:hover {
  background: var(--text-forest);
  color: var(--bg-cream);
}

.modal-eyebrow {
  font-size: 0.78rem;
  letter-spacing: 0.08em;
  color: var(--text-sage);
  font-weight: 500;
  margin-bottom: 6px;
}

.modal-title {
  font-size: 1.48rem;
  margin-bottom: 12px;
  padding-right: 34px;
}

.modal-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 16px;
}

.modal-lead {
  font-size: 0.93rem;
  line-height: 1.72;
  color: var(--text-forest);
  margin-bottom: 18px;
}

.modal-block {
  background: var(--bg-card);
  border: 1px solid var(--border-soft);
  border-radius: 12px;
  padding: 16px 18px;
  margin-bottom: 16px;
}

.modal-block h4,
.modal-note h4 {
  font-size: 0.92rem;
  margin-bottom: 8px;
  color: var(--text-forest);
}

.modal-block ul {
  margin: 0;
  padding-left: 18px;
  display: flex;
  flex-direction: column;
  gap: 7px;
  font-size: 0.86rem;
  color: var(--text-muted);
}

.modal-two-col {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
  margin-bottom: 18px;
}

.modal-note {
  background: var(--bg-card);
  border: 1px solid var(--border-soft);
  border-radius: 12px;
  padding: 14px 16px;
}

.modal-note p {
  font-size: 0.84rem;
  line-height: 1.6;
  color: var(--text-muted);
}

.modal-actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 12px;
  margin-top: 8px;
}

.ask-avatar-btn {
  padding: 10px 18px;
  border-radius: var(--radius-pill);
  border: none;
  background: var(--accent-orange);
  color: #FFFFFF;
  font-size: 0.88rem;
  font-weight: 600;
  box-shadow: 0 6px 16px rgba(242, 159, 61, 0.3);
  transition: transform 0.18s ease, background-color 0.18s ease;
}

.ask-avatar-btn:hover {
  background: #E28B26;
  transform: translateY(-1px);
}

.modal-link-btn {
  padding: 9px 16px;
  border-radius: var(--radius-pill);
  border: 1px solid var(--text-sage);
  color: var(--text-forest);
  font-size: 0.86rem;
  font-weight: 500;
  transition: all 0.2s ease;
}

.modal-link-btn:hover {
  background: var(--text-forest);
  color: var(--bg-cream);
}

.modal-fade-enter-active,
.modal-fade-leave-active {
  transition: opacity 0.22s ease;
}
.modal-fade-enter-from,
.modal-fade-leave-to {
  opacity: 0;
}

@media (max-width: 960px) {
  .cards-grid--3 {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 660px) {
  .cards-grid--3 {
    grid-template-columns: 1fr;
  }

  .modal-two-col {
    grid-template-columns: 1fr;
  }

  .modal-sheet {
    padding: 24px 20px 22px;
  }
}
</style>
