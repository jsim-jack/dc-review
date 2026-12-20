# 사용자 요구사항 변경 이력 (REQ_CHANGES.md)

사용자가 기획 및 운영 도중 추가·수정한 모든 요구사항을 별도로 추적 관리한다.

| 변경 ID | 일시 | 사용자 요청 요약 | 처리 주체 | 반영 파일 | 영향받는 에이전트 |
| :---: | :---: | :--- | :---: | :--- | :--- |
| `REQ-001` | 2026-12-20 | 리셀러 상위노출 동일 반복 게시물 제외(7일), 6/3/1M·주간 등록/완료수, 사기피해 접수건 추가 | 초기 기획 | `PLAN.md`, `config/filter_rules.json` | Pickle, Dots, Gemini |
| `REQ-002` | 2026-12-20 | 신품/중고품 모두 최저·최고가 병기 및 플랫폼별 가격대(`SLR클럽<중고나라<당근`) 반영 | 초기 기획 | `PLAN.md`, `INSTRUCTIONS.md`, `docs/index.html` | Pickle, Dots, Duet |
| `REQ-003` | 2026-12-20 | 다나와 전체 스펙 수집 후 기기별 UI 노출 항목은 GitHub(`config/ui_fields.json`)에서 별도 관리 | 초기 기획 | `config/ui_fields.json`, `docs/index.html` | Pickle, Duet |
| `REQ-004` | 2026-12-20 | 제품별 인기 리뷰 및 약식 링크 추가 (유튜브·페북·인스타·블로그 / 국내·해외 구분) | 초기 기획 | `PLAN.md`, `INSTRUCTIONS.md`, `docs/index.html` | Bird, Muse, Gemini, Duet |
| `REQ-005` | 2026-12-20 | 일간 신규 로그 파일에 에이전트별 상세 작업·핸드오프 이력 기록 및 GitHub Actions 이벤트 기반 릴레이 채택 | 초기 기획 | `PLAN.md`, `.github/workflows/relay_pipeline.yml`, `logs/daily/` | 전체 에이전트 |
