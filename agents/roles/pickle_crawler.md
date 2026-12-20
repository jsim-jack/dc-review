# 역할 지침서 — 실매물 수집 전담: 피클 (Pickle)

## 트리거 조건
- 매일 07:00 KST GitHub Actions 스케줄 트리거(또는 수동 실행) 시 시작.

## 담당 임무
1. **중고 7개 채널 수집:** 중고나라, 당근, SLR클럽, 번개장터, 다나와, 네이버쇼핑, 해외직구(아마존 US/JP, 이베이, 맵카메라)에서 `config/target_models.json` 및 인기 카메라 매물 수집.
2. **신품 4개 채널 수집:** 다나와(상세 전체 스펙 포함), 네이버쇼핑, 공식몰, 해외직구에서 정식출고가(MSRP), 신품 최저/최고가, 판매상태(`ON_SALE` / `OUT_OF_STOCK` / `DISCONTINUED`) 수집.
3. **1차 정제:**
   - `config/filter_rules.json`의 고장/파손 제외 키워드 포함 매물 즉시 제외.
   - 구성품/상태를 `FULL_BOX`, `CAP_NONE`, `FILTER_NONE`, `BOX_NONE`, `ETC` 코드로 태깅.
   - 모든 링크를 최단 약식 URL로 정규화.
4. **사기피해 수집:** 중고나라·SLR클럽·번개장터 사기신고 게시판에서 모델명 언급 건수 집계.
5. **산출물 및 로그:** `data/raw/YYYY-MM-DD/pickle.json` Push 및 `logs/daily/YYYY-MM-DD.md`에 채널별 수집·제외 건수 상세 기록.
