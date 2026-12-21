# 전체 에이전트 공통 작업 지침서 (INSTRUCTIONS.md)

- **기준 문서:** `PLAN.md` (v1.0.0)
- **저장소:** `https://github.com/jsim-jack/dc-review`
- **관리 주체:** 총괄 팀장 **클로드 듀엣 (Duet)**

---

## 1. 절대 준수 원칙
1. **단일 진실 원천 (SSOT):** 모든 수집·정제·집계 기준은 `PLAN.md` 및 `config/*.json`을 따른다. 임의로 기준을 변경하지 않는다.
2. **이벤트 릴레이 규칙:** 자신의 단계가 끝나면 지정된 경로에 JSON/MD 산출물을 Commit & Push하여 GitHub Actions가 즉시 다음 에이전트를 깨우도록 한다.
3. **팀장 단일 지휘:** Pickle/Muse는 `data/requests/queue.json`에서 자신의 target이 pending인 요청만 수행한다. Pickle은 하루 1회, Muse는 하루 1~2회 또는 수동으로 확인하며 10분 단위 폴링은 하지 않는다. 미처리 요청이 없으면 즉시 종료한다.
4. **상세 작업 로그 의무화:** 모든 에이전트는 작업 종료 시 반드시 당일 일간 로그(`logs/daily/YYYY-MM-DD.md`)에 아래 항목을 추가 기록한다.
   - 에이전트명, 담당 역할, 시작/종료 시각, 실행 상태(`SUCCESS` / `PARTIAL` / `FAILED`)
   - 처리 건수, 제외 건수(고장/리셀러 중복 등 상세 사유), 에러 내역
   - 생성/수정한 파일 경로 및 커밋 해시, 다음 에이전트 핸드오프 내용
5. **약식 링크 원칙:** 모든 상품·게시글·리뷰 URL은 UTM 등 불필요한 파라미터를 제거한 최단 약식 링크로 저장한다.

---

## 2. 표준 데이터 교환 스키마 (`data/rankings/YYYY-MM-DD/top5.json`)
```json
{
  "generated_at": "2026-12-20T07:35:00+09:00",
  "mode": "daily",
  "categories": {
    "mirrorless": {
      "hot": [
        {
          "rank": 1,
          "model_key": "FUJIFILM_X100VI_KR",
          "display_name": "후지필름 X100VI 정품",
          "danawa_specs": {
            "sensor_size": "APS-C",
            "effective_pixels": "4020만화소",
            "ibis": "5축 손떨방",
            "video_resolution": "6.2K 30p",
            "weight_g": "521g"
          },
          "new_price": { "msrp": 2099000, "min": 2380000, "max": 2590000, "status": "ON_SALE" },
          "used_price": {
            "median": 2550000,
            "min": 2420000,
            "max": 2720000,
            "by_platform": {
              "SLR클럽": { "min": 2420000, "median": 2500000 },
              "중고나라": { "min": 2450000, "median": 2550000 },
              "당근": { "min": 2480000, "median": 2590000 }
            }
          },
          "stats": {
            "listed": { "6m": 120, "3m": 65, "1m": 22, "1w": 5 },
            "sold": { "6m": 98, "3m": 54, "1m": 19, "1w": 4 }
          },
          "condition_dist": { "FULL_BOX": 75, "BOX_NONE": 15, "FILTER_NONE": 10 },
          "fraud_reports": 3,
          "lowest_links": [
            { "site": "SLR클럽", "price": 2420000, "url": "https://slrclub.com/..." }
          ],
          "reviews": {
            "kr": [
              {
                "channel": "유튜브",
                "title": "X100VI 3개월 실사용 리뷰",
                "url": "https://youtu.be/...",
                "summary": "작성자의 사용 경험 핵심 요약",
                "pros": ["휴대성이 좋다고 평가"],
                "cons": ["배터리가 빨리 소모된다고 언급"]
              }
            ],
            "global": [
              {
                "channel": "YouTube",
                "title": "Fujifilm X100VI In-Depth Review",
                "url": "https://youtu.be/...",
                "summary": "작성자의 사용 경험 핵심 요약",
                "pros": ["Autofocus is responsive"],
                "cons": ["Battery life is limited"]
              }
            ]
          }
        }
      ]
    }
  }
}
```
