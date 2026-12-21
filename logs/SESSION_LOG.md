# SESSION_LOG — 팀장 장기 기억 및 세션 이어하기 요약

- **마지막 업데이트:** 2026-12-21
- **저장소:** `https://github.com/jsim-jack/dc-review` (Public + GitHub Pages)
- **현재 단계:** Phase 1 v1.1.0 운영 중; GitHub Pages 및 Muse 리뷰 장단점 기능 Push 완료, 팀장 단일 명령 라우터 반영 대기

---

## 1. 확정된 핵심 의사결정
- **리셀러 중복 병합:** A안 (7일 이내 동일 판매자·모델 병합)
- **중고 시세 산출:** A안 (6개월 3건 이상 필터, 최근 1개월 중앙값 + 신품/중고 최저·최고가 + 플랫폼별 가격대)
- **해외직구 범위:** A안 (아마존 US/JP, 이베이, 맵카메라)
- **사기피해 수집:** A안 (중고나라·SLR클럽·번개장터 사기신고 게시판 모델명 언급 건수)
- **GitHub 운영:** B안 (Public 저장소 + GitHub Pages)
- **구독 비용 최적화 (REQ-006):**
  - 닷츠 유료 결제 대신 **GitHub Actions + Python (`scripts/build_rankings.py`)**로 집계·랭킹 완전 무료 자동화
  - **메타 뮤즈**를 1단계 시장조사(페북/인스타 트렌드·리뷰)에 즉시 합류
  - 현재 보유 중인 **제미나이 유료(웹 Gem)**를 1단계 총괄 팀장 및 메인 소통 창구로 확정 (클로드 Pro는 실데이터 안정화 후 검토)
- **GitHub Pages 정적 경로 (REQ-007):** `/docs`만 배포해도 UI 설정과 최신 랭킹이 같은 사이트에서 제공되도록 빌드 시 `docs/config/ui_fields.json`, `docs/data/rankings/latest.json`으로 복사하고 workflow 자동 커밋 대상에 포함
- **Muse 리뷰 품질 (REQ-008):** 게시물별 `summary`, `pros`, `cons` 필드를 기록하고 대시보드에 노출. 지침 파일 변경 시 workflow가 Muse webhook을 호출하도록 구성 예정; webhook secret이 없으면 GitHub Issue 알림으로 대체되며 자동 재수집은 보장되지 않음
- **팀장 단일 지휘 (REQ-009):** Pickle/Muse 수집은 팀장 요청 JSON으로 라우팅하고 개별 cron은 제거. 명시적인 수집 요청은 별도 실행 승인 없이 Push하며, webhook 수신 서비스가 명령 payload를 처리해야 실제 수집까지 자동화됨

## 2. 다음 액션 아이템
1. `dc-review-phase1-update-v1.1.zip` 파일을 `D:\github\dc-review`에 덮어쓰기 후 Push
2. 제미나이 웹에서 `dc-review 팀장` Gem 생성 (`agents/GEMINI_GEM_PROMPT.md` 지침 붙여넣기)
3. 피클과 뮤즈로 첫 테스트 데이터(`data/raw/2026-12-21/pickle.json`, `muse.json`)를 올려 Python 자동 집계 및 대시보드 반영 확인
4. 팀장 명령 라우터 변경을 확인받고 승인 후 `main`에 커밋·Push, Pickle/Muse webhook 처리 여부 검증
