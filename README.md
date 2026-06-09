# 🏭 SNS Content Factory

> **임의 자료(MD/PDF) → 카드뉴스·쇼츠·블로그 등 SNS 콘텐츠 자동 생산** 스킬 프로젝트
> 봉의 흩어진 SNS 실작업(부동산 카드뉴스 25장·군체 Kling 쇼츠·블로그)을 하나의 프로세스로 통합.

## 무엇을 하나
자료 파일 하나 던지면 → 사실에 충실한 SNS 콘텐츠 묶음을 뽑아낸다. "부동산"은 첫 적용 사례일 뿐, **도메인 무관**(쇼핑·교육·헬스 등 어떤 자료든).

```
입력: 자료(MD/PDF) + (선택) 톤 레퍼런스·발행채널
  ↓ 추출 → 선별 → 변환(틀 고정·데이터 교체) → 발행
출력: 카드뉴스 5장 · 쇼츠 9:16 · 블로그/쓰레드
```

## 🚀 설치 & 빠른 시작
```bash
git clone https://github.com/ninestonelee/sns-content-factory.git
cd sns-content-factory
./install.sh
```
- Claude Code 스킬로 등록 → 새 세션에서 **`/sns-content-factory`**
- Python(Pillow) 자동 점검 (카드뉴스 렌더러용)

### 🎓 수강생이라면
→ **[`teaching/README.md`](teaching/README.md)** 부터. 두 트랙(노코드 / 스킬) 중 선택해 따라하면 됩니다.

### 한 번 써보기 (렌더러 동작 확인)
```bash
python3 skill/sns-content-factory/scripts/render_cardnews.py \
  teaching/04_완성예시_부동산/after_카드뉴스_카피.json  out/
```

## 폴더 구조
```
sns-content-factory/
├── constitution.md            # 불변 규칙 (팩트 환각 0 등)
├── progress.md
├── docs/process/              # 프로세스 정본 (SOP)
│   └── cardnews-sop.md        # 카드뉴스 정본 (MVP)
├── skill/sns-content-factory/ # 스킬 패키지 (→ ~/.claude/skills 심볼릭)
│   ├── SKILL.md
│   ├── scripts/  templates/  reference/
├── _samples/                  # 입력 자료 예시
└── _inbox/                    # 작업 자료 접수
```

## 현황 (2026-06-05)
- ✅ 프로젝트 골격 + constitution
- ✅ 카드뉴스 정본 SOP (부동산 → 일반화)
- 🔨 SKILL.md 카드뉴스 MVP
- ⬜ 쇼츠·블로그 모듈 (골격만, 후속)

## 출처 (통합된 검증 자산)
| 자산 | 원위치 |
|------|--------|
| 부동산 카드뉴스 프로세스 | `lifeOS_vault/.../Orgo_0525/.../RealEstate/process_document.md` |
| 카드뉴스 25장 | `.../RealEstate/cardnews_ai/` |
| 쇼츠 Kling SOP | `bong/output/agent_swarm_kling/.../kling3_full_motion_sop.md` |
| 발행 | Buffer MCP + Supabase Storage |
