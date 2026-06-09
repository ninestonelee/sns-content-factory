#!/usr/bin/env bash
# SNS Content Factory — 설치 스크립트
# 사용: git clone 후 ./install.sh  (Claude Code 스킬로 등록)
set -e

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_SRC="$DIR/skill/sns-content-factory"
SKILL_DST="$HOME/.claude/skills/sns-content-factory"

echo "🏭 SNS Content Factory 설치"
echo "   소스: $SKILL_SRC"

# 1) Claude Code 스킬 등록 (심볼릭 링크)
if [ -d "$SKILL_SRC" ]; then
  mkdir -p "$HOME/.claude/skills"
  ln -sfn "$SKILL_SRC" "$SKILL_DST"
  echo "✅ 스킬 등록: $SKILL_DST"
  echo "   → 새 Claude Code 세션에서 /sns-content-factory 사용 가능"
else
  echo "⚠️  스킬 폴더를 찾지 못했습니다: $SKILL_SRC"
fi

# 2) Python 의존성 (카드뉴스 렌더러)
if command -v python3 >/dev/null 2>&1; then
  python3 -c "import PIL" 2>/dev/null && echo "✅ Pillow 확인" || {
    echo "ℹ️  Pillow 설치 시도..."; pip3 install -q Pillow 2>/dev/null && echo "✅ Pillow 설치" || echo "⚠️  pip3 install Pillow 수동 실행 필요"
  }
else
  echo "⚠️  python3 없음 — 카드뉴스 렌더러(render_cardnews.py) 사용하려면 필요"
fi

echo ""
echo "🎓 수강생은 여기부터: $DIR/teaching/README.md"
echo "📖 노코드 트랙: teaching/00_핸즈온_메인가이드.md + 01_프롬프트_키트.md"
echo "🚀 자동화 트랙: teaching/05_고급_스킬자동화_트랙.md"
echo "설치 완료."
