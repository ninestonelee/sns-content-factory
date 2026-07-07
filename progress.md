# Progress — SNS Content Factory

## 2026-06-09 — 수강생 이식 핸즈온 키트 완성

- 나인스톤 지시: PDF→카드뉴스·쓰레드·쇼츠/틱톡 과정을 수강생에게 이식 가능하게
- 결정: 두 트랙(노코드 가이드 + 스킬 자동화)
- 신규 `teaching/`: README · 메인가이드(5단계) · 프롬프트키트(6종) · 템플릿3종 · 가드레일체크리스트 · 고급스킬트랙 · 완성예시(부동산 before→after)
- 비용 0
- **GitHub 배포**: https://github.com/ninestonelee/sns-content-factory (Public, MIT) — `git clone` + `./install.sh`로 스킬 설치. 시크릿 0 스캔 + 클린 클론 검증 완료
- 다음: 봉 메모리·혼초 등록 / 수강생 파일럿 1회 → 보강

## 2026-06-05 — 프로젝트 생성 + 카드뉴스 MVP 골격

- 나인스톤 지시: 흩어진 SNS 생산 프로세스를 하나로 통합 → 범용 스킬화 (자료 MD/PDF → 카드뉴스·쇼츠·블로그)
- 결정: MVP=카드뉴스부터 / 위치=`01.Project/sns-content-factory` 독립 폴더
- 생성:
  - `constitution.md` — 불변 규칙(팩트 환각 0·비용게이트·source art to motion·사람컨펌·채널정체성)
  - `README.md` — 프로젝트 개요·구조·출처
  - `docs/process/cardnews-sop.md` — 카드뉴스 정본 SOP (부동산 → 도메인 무관 일반화)
  - `skill/sns-content-factory/SKILL.md` — 스킬 본체(카드뉴스 MVP + 쇼츠·블로그 골격)
  - `skill/.../templates/realestate.domain.yaml` — 도메인 설정 예시(부동산 검증 사례)
- 통합 소스: `Orgo_0525/.../process_document.md`(부동산 5단계 정본), 카드뉴스 25장, Kling 쇼츠 SOP

## 2026-06-05 (이어서) — 카드뉴스 MVP end-to-end 완성

- ✅ 스킬 활성화(심볼릭) — `/sns-content-factory`
- ✅ `render_cardnews.py` 렌더러 구현 + 동작 검증 (한글·톤·5장 틀)
- ✅ 쇼츠 SOP(`shorts-sop.md`) + 블로그 SOP(`blog-sop.md`) 정본화
- ✅ **실동작 검증**: `threads_daily_01.md` 게시물1 → 카드뉴스 5장, 팩트 환각 0
- ✅ 원화 봉코덱스 위임 시트(`_samples/re_g1_art_prompts.md`)

## 다음 단계
- [ ] [코덱스 위임] re_g1 배경 원화 5장(1장 테스트→배치) → render 오버레이로 최종본
- [ ] 추출·선별 자동화 스크립트(PDF 파싱 보조)
- [ ] 쇼츠/블로그 실동작 (원화 재활용)
- [ ] 봉 메모리에 `sns-content-factory` 프로젝트 등록
