from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re


KNOWLEDGE_FILES = ("profile.md", "projects.md", "works.md", "qa_style.md")

PRESET_DOC_ROUTING: dict[str, tuple[str, ...]] = {
    "intro": ("profile.md",),
    "hardest_project": ("projects.md",),
    "edu_stack": ("profile.md",),
    "works_taste": ("works.md", "profile.md"),
    "hobbies": ("profile.md", "works.md"),
}

# Domain synonyms help lightweight Chinese/English matching without heavy ML models.
SYNONYM_GROUPS: tuple[tuple[str, ...], ...] = (
    ("易销", "yixiao", "进销存", "erp", "saas", "多租户", "三账分离", "易孵"),
    ("agent", "制造业", "cpq", "插件", "computer use", "智能体"),
    ("shortverse", "短剧", "出海", "pgvector", "配额", "开源", "whisper", "字幕", "webclient", "sseemitter"),
    ("geo", "ai-geo-workbench", "工作台", "sqlite", "node", "nodejs", "evidence", "证据", "巡检", "幂等"),
    ("医院", "挂号", "vibe coding", "trae", "claude code", "aes", "rsa", "排班"),
    ("教育", "学历", "学校", "大学", "本科", "宁波工程", "临平", "职高", "奖项", "acm", "挑战杯"),
    ("技术栈", "技能", "java", "spring", "vue", "mysql", "redis", "docker", "rag", "sse", "fastapi"),
    ("作品", "视觉", "写真", "手办", "ip", "海报", "秋日杭州", "gemini", "审美", "数媒", "ps", "pr", "ae"),
    ("爱好", "健身", "羽毛球", "骑行", "生活", "运动", "星座", "水瓶", "estj", "mbti", "杭州"),
)


@dataclass(frozen=True)
class KnowledgeChunk:
    source: str
    heading: str
    content: str
    tokens: frozenset[str]


def _tokenize(text: str) -> frozenset[str]:
    """Tokenizes mixed Chinese + English text into word tokens and Chinese bigrams."""
    lowered = text.lower()
    words = re.findall(r"[a-z0-9_+#.-]{2,}", lowered)
    zh_runs = re.findall(r"[\u4e00-\u9fff]+", lowered)
    bigrams: list[str] = []
    for run in zh_runs:
        if len(run) == 1:
            bigrams.append(run)
        else:
            bigrams.append(run)
            for i in range(len(run) - 1):
                bigrams.append(run[i : i + 2])
    return frozenset(words + bigrams)


def _expand_query_terms(query: str) -> set[str]:
    lowered = query.lower()
    terms = set(_tokenize(lowered))
    for group in SYNONYM_GROUPS:
        if any(term in lowered for term in group):
            for synonym in group:
                terms.update(_tokenize(synonym))
    return terms


class KnowledgeStore:
    """Lightweight Markdown knowledge loader & retriever optimized for 2C4G servers."""

    def __init__(self, knowledge_dir: str | Path) -> None:
        self.knowledge_dir = Path(knowledge_dir)
        self._mtimes: dict[str, float] = {}
        self._raw_docs: dict[str, str] = {}
        self._chunks: list[KnowledgeChunk] = []
        self.reload(force=True)

    @property
    def file_count(self) -> int:
        return len(self._raw_docs)

    @property
    def chunk_count(self) -> int:
        return len(self._chunks)

    @property
    def qa_style_text(self) -> str:
        return self._raw_docs.get("qa_style.md", "")

    def _needs_reload(self) -> bool:
        for filename in KNOWLEDGE_FILES:
            path = self.knowledge_dir / filename
            if not path.exists():
                continue
            mtime = path.stat().st_mtime
            if self._mtimes.get(filename) != mtime:
                return True
        return False

    def reload(self, force: bool = False) -> None:
        if not force and not self._needs_reload():
            return

        raw_docs: dict[str, str] = {}
        chunks: list[KnowledgeChunk] = []
        mtimes: dict[str, float] = {}

        for filename in KNOWLEDGE_FILES:
            path = self.knowledge_dir / filename
            if not path.exists():
                continue
            mtimes[filename] = path.stat().st_mtime
            text = path.read_text(encoding="utf-8").strip()
            raw_docs[filename] = text
            if filename == "qa_style.md":
                # qa_style.md is injected directly into the system prompt, not content retrieval
                continue
            chunks.extend(self._split_markdown(filename, text))

        self._mtimes = mtimes
        self._raw_docs = raw_docs
        self._chunks = chunks

    @staticmethod
    def _split_markdown(source: str, text: str) -> list[KnowledgeChunk]:
        sections: list[KnowledgeChunk] = []
        current_heading = source
        buffer: list[str] = []

        for line in text.splitlines():
            if line.startswith("## ") or line.startswith("### "):
                if buffer:
                    body = "\n".join(buffer).strip()
                    if body:
                        sections.append(
                            KnowledgeChunk(
                                source=source,
                                heading=current_heading,
                                content=f"【{source} · {current_heading}】\n{body}",
                                tokens=_tokenize(f"{current_heading}\n{body}"),
                            )
                        )
                    buffer = []
                current_heading = line.lstrip("#").strip()
            else:
                buffer.append(line)

        if buffer:
            body = "\n".join(buffer).strip()
            if body:
                sections.append(
                    KnowledgeChunk(
                        source=source,
                        heading=current_heading,
                        content=f"【{source} · {current_heading}】\n{body}",
                        tokens=_tokenize(f"{current_heading}\n{body}"),
                    )
                )
        return sections

    def retrieve(
        self,
        query: str,
        preset_key: str | None = None,
        max_chars: int = 3600,
        top_k: int = 5,
    ) -> tuple[str, float]:
        """Returns (concatenated_context, top_relevance_score)."""
        self.reload(force=False)

        if preset_key and preset_key in PRESET_DOC_ROUTING:
            target_files = PRESET_DOC_ROUTING[preset_key]
            parts = [self._raw_docs[f] for f in target_files if f in self._raw_docs]
            context = "\n\n---\n\n".join(parts)[:max_chars]
            return context, 1.0

        query_terms = _expand_query_terms(query)
        if not query_terms or not self._chunks:
            return "", 0.0

        scored: list[tuple[float, KnowledgeChunk]] = []
        for chunk in self._chunks:
            overlap = query_terms.intersection(chunk.tokens)
            if not overlap:
                continue
            # Boost heading matches and longer exact keyword overlaps
            heading_terms = _tokenize(chunk.heading)
            heading_hits = len(query_terms.intersection(heading_terms))
            score = len(overlap) / max(len(query_terms), 1) + 0.35 * heading_hits
            scored.append((score, chunk))

        if not scored:
            return "", 0.0

        scored.sort(key=lambda item: item[0], reverse=True)
        top_score = scored[0][0]

        selected: list[str] = []
        total_len = 0
        for _, chunk in scored[:top_k]:
            if total_len + len(chunk.content) > max_chars and selected:
                break
            selected.append(chunk.content)
            total_len += len(chunk.content) + 6

        return "\n\n---\n\n".join(selected), top_score
