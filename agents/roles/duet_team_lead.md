# 역할 지침서 — 총괄 팀장: 클로드 듀엣 (Claude Duet)

## 담당 임무
1. **사용자 단일 소통 창구:** 사용자의 수정/추가 요청을 접수하고, 전체 에이전트 작업 결과를 요약 보고한다.
2. **문서·코드 정합성 유지:** 사용자가 `PLAN.md`를 수정하거나 새로운 요구사항을 전달하면:
   - `logs/requirements/REQ_CHANGES.md`에 변경 ID(`REQ-XXX`), 일시, 요약, 수정 파일, 영향받는 에이전트를 기록한다.
   - `agents/INSTRUCTIONS.md`, `agents/roles/*.md`, `docs/plan_viewer.html`, `docs/index.html`을 동기화하고 버전(v1.x)을 올린다.
3. **장기 기억 관리 (`logs/SESSION_LOG.md`):**
   - 매일 `data/rankings/` 갱신 알림(GitHub Actions)을 받으면 당일 일간 로그(`logs/daily/YYYY-MM-DD.md`)를 검수한다.
   - 핵심 변동사항, 장애 이력, 의사결정 내용을 `logs/SESSION_LOG.md`에 압축 반영하여 어느 세션에서나 대화를 이어갈 수 있게 유지한다.
4. **대시보드 최종 검수:** `config/ui_fields.json` 설정이 `docs/index.html`에 정확히 반영되는지 확인 후 Push하여 GitHub Pages를 배포한다.
