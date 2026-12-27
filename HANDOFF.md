## 완료: W 칼툴 61~80편 앱 입력·워드프레스 예약 [2026-12-27] [PC: TK-X1e]
- 20편 모두 예약(2027-01-29~02-17, 매일 05:30, 글 ID 681~841). REST 재확인 걸린 것 없음. 표는 docs/업무도구/보고_61-80편.md 맨 아래.
- 되돌리기: *_worktools_wp.backup_before_wt_61_80_20261227.json, 61편 폴더 _백업_요율안내_20261227, 75편 폴더 _백업_온라인확인_20261227. 예약 글은 워드프레스에서 따로 지워야 함.
- 이어갈 것: 구글 드라이브 업무도구_예제 폴더의 확인용 파일 17개(75a~75d·79a~79c_확인용, 00_79a~c)는 사용자가 휴지통으로. 캡처용 크롬 꺼 둠.

## 완료: W 칼툴 61~80편 양식 보완(73·75·79) [2026-12-27] [PC: TK-X1e]
- 73·75·79편 양식에 잘못 넣으면 나오는 안내와 인쇄 범위를 고침(빈 양식·예시·캡처용). 온라인 시험 통과. 61·65편 빈 양식은 고칠 것 없음. 캡처 10장 다시 찍음, 원고 3편 문장 수정, 5편 검사 통과. 보고 docs/업무도구/보고_61-80편.md
- 되돌리기: 각 글 폴더의 _백업_양식보완_20261227/. 양식·원고·캡처·specs 는 git 제외 폴더라 드라이브에만 있음. specs 를 다시 돌리면 capture_job.json 이 덮어써짐.
- 온라인 정리 끝(확인용 사본은 휴지통, 노션 23:26 줄 삭제). 75·79 캡처 문서는 옛 문서와 이름이 같으니 capture_job.json 의 doc_url 로 연다. 캡처용 크롬 꺼 둠.
- 이어갈 것: 앱 입력·예약·발행은 사용자가 "넣어"라고 할 때만. 발행 전에 볼 것은 보고 문서 참고. 바로 아래 기록의 '61·65편 온라인 열기'와 '양식 약점'은 이번에 끝남.

## 완료: W 칼툴 61~80편 예제·캡처·원고·표지 20편 모두 끝 [2026-12-26] [PC: TK-X1e]
- 66·74·76편까지 마쳐 20편 모두 검사 통과·표지 있음. 보고 docs/업무도구/보고_61-80편.md, 표 pipeline/worktools_drafts/61-80_진행.md. 앱에는 안 넣음.
- 고침: 75편 안내문 겹침(C1→A2, 01~05 다시 촬영). 빈 양식 63·71·73·75·77·79 온라인 확인 끝. 고치기 전 파일은 75_gsheet_gantt/_백업_안내문_20261226, 77·79는 _백업_양식고침_20261225.
- 이어갈 것: 앱 입력·예약·발행은 사용자가 "넣어"라고 할 때만. 61·63편은 발행 때 예제 파일 2개씩. 61·65편 빈 양식 온라인 열기, 데스크톱 엑셀·실제 인쇄, 78편 다른 계정 재제출은 확인 안 함. 양식 약점(73·75·79)은 보고 문서 참고, 사용자 결정.
- 커밋 안 한 것: 예전부터 있던 tools/wt_*.py, _helpers, 캡처_진행.md, 기획표_61-80편·기획지침 변경(이번 작업분 아님). 캡처용 크롬은 꺼 둠.

## 완료: W 칼툴 61~80편 기획표 [2026-12-24] [PC: 설성목장]
- docs/업무도구/기획표_61-80편.md. 양식 글 10편(엑셀 6, 구글 시트 4)과 비교 글 10편, 1/29~2/17. 64편만 글 교체. 예제·캡처·원고·앱 입력은 안 함. 이어갈 것: 사용자 승인과 구글 직접 검색 4개, 76편은 노션 무료 계정에서 먼저 확인.

# 12/21 완료: 살림노트 12/28 주 대시보드 순서(떨어진 같은 시드 분리)·대기열 7칸(승인 6, 책상정리 시드) [PC: TK-X1e]
- 보고: pipeline/dashboard_1228_run/report.md. 화면 승인 22/28, 날짜 거꾸로 0, 다른 채널 diff 0. weekly_final 다시 만듦(확정 22·숍글 10).
- 남은 것: 켜져 있는 앱은 껐다 켜야 새 순서가 보임(대기열 값은 새로고침만으로 보임). push 안 함.

# 12/21 완료: 12/28 주 원고 고치기(태그 3개·제목 9·표지 6·22번 순서) + salim_check 표지·태그 규칙 반영 [PC: TK-X1e]
- 보고: pipeline/w1228_fix_run/report.md. 커밋 263f602(salim_check) + 이후 HANDOFF 커밋. push 안 함.
- 남은 것: 앱 최종본 화면에서 01·10·22 눈으로 확인, 대기열 '확정 제목' 칸은 옛 제목 그대로(필요하면 따로 고침).

## 이어갈 것 (2026-12-21, 살림노트 12/28 주 원고 22편 앱 넣기까지 끝)
- 완료: 원고 22편(pipeline/salim_drafts/2026-12-28) 검사·앱 넣기(text·images·final, 22편 모두 오류 0, 새해달력만 --force --only 01). 예약표·이번 주 기록: Claude outputs/살림노트_20261228/. 다른 채널 파일 해시 전후 같음.
- 남은 일: 사용자 확인 — 검사 도구의 표지 2줄 [ ] 요구가 새 규칙(2줄은 [ ] 없음)과 충돌(22편 전부 ✖ 1건), 제품 자료 부족 글의 제품 교체 여부. 네이버 발행은 사람이 함.
- 백업(데이터): content_queue_naver_tips/articles_naver_tips.backup_before_salim_import_{text,images,final}_20261221_*.json
- 실행 명령: python -X utf8 tools/salim_import.py --week 2026-12-28 --stage text|images|final --apply [--allow-rss] (새해달력은 --only 01 --force)

## 완료 (2026-12-21, 살림노트 12/28 주 원고 전체 — 앱 넣기까지 끝)
- 단계: 1·2단계 끝(제품 수 3건 2→1, 확정 목록·보충 파일 만듦). 다음 3단계 준비표 → 4단계 21편 쓰기(발행 순서) → 검사 → 앱 넣기 → 예약표·이번 주 기록.
- 어디까지: 원고 22편 모두 씀(02~22, 16번 분량 보강; 검사 ✖ 는 표지 2줄[ ] 충돌·새해달력/1인용전기요 C링크 예비표 건만 남음). 다음 = 앱 넣기(미리 보기 → text → images → final).
- (이전 기록) 원고 0편. 확정 목록(Claude outputs/weekly_final_2026-12-28.md)에서 대기열 5편(옷장DIY·바르는곰팡이제거제·책상정리·1인용전기요·수도계량기동파)+새해달력 빠짐 → 보충 파일 weekly_final_2026-12-28_보충_대기열5편.md. 원고 폴더 pipeline/salim_drafts/2026-12-28/
- 실행 명령: python -X utf8 -c "import sys; sys.path.insert(0,'.'); import app; print(app.app.test_client().post('/export-weekly-final', data={'week':'2026-12-28'}).status_code)" (flask 때문에 -I 쓰지 말 것) ; python tools/salim_check.py --week 2026-12-28 ; python -X utf8 tools/salim_import.py --week 2026-12-28 --stage final --out <임시폴더> → --stage text --apply → --stage images --apply → --stage final --apply --allow-rss
- 백업: content_queue_naver_tips.json.backup_before_제품수맞추기_20261221.json


## 이어갈 것 (2026-12-21, 살림노트 12/28 주 제품 확정·링크·글 연결 끝, 원고 쓰기 전)
- 완료: 제품 13개 확정(approved.json), 링크 발급 13개(links.json, 계정 997658497773120 확인), 자료 수집(research/<id>.md 에 '제목이 묻는 정보' 단락), 대기열 연결(제품 있는 글 9편: 단열커튼·인덕션냄비·창문단열필름·공기청정기필터·발히터·1인용전기요(이월 글, 수동 연결)·펫매트·카본히터·놀이방매트두께). 제목 2개 바꿈(발히터·카본히터, 본문 개요도 새로 씀). 분말소화기는 유형 A·제품 필요 없음. 놀이방매트는 리포소홈에 두께가 없어 룸인어스 폴더매트 제로(상세 17번 이미지 '4cm')로 정함.
- 다음: 원고 쓰기(전용 writer). 제품 연결 칸 수(product_need.count)가 실제 제품 수와 다른 글(단열커튼·공기청정기필터·놀이방매트두께는 2→제품 1개)은 쓰기 전에 확인.
- 실행 명령: python tools/issue_links.py --run pipeline/candidates_run/20261228_naver_tips --execute ; python tools/collect_research.py --run 20261228_naver_tips --ids <상품id> --no-gif (-I 쓰지 말 것) ; python tools/push_plan.py --init-products pipeline/final/products_20261228.json --plan pipeline/final/plan_20261228.json ; python tools/push_plan.py --products pipeline/final/products_20261228.json --products-txt pipeline/final/products_20261228.txt ; python tools/push_plan.py --products pipeline/final/products_20261228.json --update-products [--apply]
- 백업: content_queue_naver_tips.backup_before_w1228_link_20261221_1309.json, articles_naver_tips.backup_before_w1228_link_20261221_1309.json, backup/content_queue_naver_tips.backup_before_update_products_20261221_132852.json
## 이어갈 것 (2026-12-21, 살림노트 12/28 주 제품 후보 수집 끝, 고르기 전)
- 완료: 검색어 시트 pipeline/final/product_search_20261228.tsv(17줄) → product_candidates.py 실행 → pipeline/candidates_run/20261228_naver_tips/ (summary.md·candidates.json·img). 링크 발급·자료 수집·대기열 수정·앱 넣기는 안 함.
- 다음: 사용자가 앱 /product-check 화면에서 줄마다 고른다. 리뷰 30개 미만인 추천·후보가 있어 확인 필요(분말소화기 3.3kg·놀이방매트 2cm·공기청정기 필터 등).
- 실행 명령: python tools/product_candidates.py --channel naver_tips --sheet pipeline/final/product_search_20261228.tsv --extra 2 --week 2026-12-28

## 이어갈 것 (2026-12-21, 살림노트 12/28 주 22편 앱에 넣음)
- 완료: push_plan --apply 16편 + queue_move_1228 apply 6편(week→2026-12-28, 유형·product_need 반영, 12/28 주 시각 표 추가). 대기열 22편(12/28~1/3), 백업 content_queue/articles_naver_tips.backup_before_w1228_push_20261221_1118.json(넣기 전 원본), push_plan 백업 backup/content_queue_naver_tips.backup_before_push_plan_20261221_111806.json. 되돌리기: python tools/push_plan.py --undo(16편).
- 다음: 원고 쓰기(12/28 주 22편, 새해달력은 원고·최종본 있음 — 시각 07:00 으로 바뀌어 최종본은 앱 넣기 때 다시 만듦, 원고 파일 이름 02_1228_1200_C 는 그대로). 제품 링크는 아직 안 붙임. 원고작업지시 표는 12/28 주 표 추가됨.

## 이어갈 것 (2026-12-21, 12/28 주 보충 2번째 기획 끝, 확정 전)
- 완료: 신호 2차(pipeline/stage_w1228_sig2/signals.md·reserve_table.md, 통과 15: 예비 7 + 새 8, [④] 아이스팩버리기) → weekly_plan 2번째 → pipeline/stage_w1228_run2/report.md (8편). 확정(--finalize)·앱 넣기·코드 수정 안 함. 첫 폴더 stage_w1228_run·stage_w1228_sig 그대로.
- 실행 명령: python pipeline/stage_w1228_sig2/measure.py ; python tools/weekly_plan.py --week 2026-12-28 --seeds pipeline/final/seeds_20261228b.txt --skip pipeline/final/skip_20261228b.txt --must pipeline/final/must_20261228b.txt --theme-cap 2 --out pipeline/stage_w1228_run2
- 결정 필요: 대기열 예비와 같은 7개(수도계량기동파·바르는곰팡이제거제·옷장DIY·책상정리·아로마캔들·대게손질·1인용전기요)는 신호 통과인데 계획표에서 '중복'으로 빠짐(기존 예비 항목을 쓰면 됨). 제목 숫자 확인: 놀이방매트 '4cm·2cm', 창문단열필름 '30분'. 합치기(add_from_plan)는 가능(경고 0), 합치면 29편, 12/28·29일 6편씩 몰림.

## 이어갈 것 (2026-12-21, 주간 기획 12/28 주 N살림노트: 계획 만들기 끝, 확정 전)
- 완료: 신호 재기(pipeline/stage_w1228_sig/signals.md, 통과 4: 수도계량기동파①·카본히터③·발히터②·공기청정기필터③) → weekly_plan 1회 → pipeline/stage_w1228_run/report.md (21편, 통과 17·기준 밖 4). 4·5번 표: pipeline/stage_w1228_sig/tables_4_5.md. 확정(--finalize)·앱 넣기는 안 함.
- 실행 명령: python tools/weekly_plan.py --week 2026-12-28 --seeds pipeline/final/seeds_20261228.txt --skip pipeline/final/skip_20261228.txt --must pipeline/final/must_20261228.txt --theme-cap 2 --out pipeline/stage_w1228_run
- 사용자 결정 필요: ① 새해달력(대기열 2026-12-14_ff9a3fbd, 12/28 예약)·수도계량기동파(11/30 예비)는 '중복'으로 계획표에서 빠짐 ② 기준 밖 4편(발열내의·상주곶감선물세트·전자식계량기·다육이화분) 빼기 여부 ③ 식재료 6편(5편 초과) ④ 니트정전기 경계 탈락.


## 이어갈 것 (2026-12-21 갱신)
- 완료: N살림노트 전체 실적 수집. 12/14주 폴더 perf_inbox/2026-12-14/ + 전체기간 자료 `Claude outputs/살림노트_실적분석_1221/`(summary.md 에 줄 수·기간·한계). 해석은 아직 안 함.
- 애드포스트 시작일 2026-12-02, 누적 6,805원. 쇼핑커넥트 9/22~12/20 주문 9건. 12/14주 조회 592(파일 일치, 화면 일별 합 610), 클릭 18, 주문 0.
- 다음: 다음 주(12/21) 수집은 월요일 이후, 쇼핑커넥트 엑셀은 31일 제한이라 매주 받기.

**그만둠: N살림노트 표지 사진 밝고 따뜻하게 (12/19, PC TK-X1e)** — 시험 표지 3장 보고 사용자 "별로, 원래대로". 표지 코드 브랜치 feat/salim-cover-warm-1219 는 합치지 않음(앱 그대로, 브랜치는 GitHub 에 남겨 둠).
- 원고지침 V5.9(AB·C): 표지 장면 규칙은 옛 판으로, 단 "가장 강렬하게"·"어두운" 예시만 뺌(분위기는 지정 안 함). 태그 3개 규칙은 그대로. 기록: pipeline/cover_warm_1219_run/report.md

**완료: 대시보드 N살림노트 글 순서 = 발행 날짜 → 그날 시각 (12/19, PC TK-X1e)** — 정렬이 카드·최종본 시각과 같은 salim_upload.publish_slot 값을 씀(새 시각 규칙 없음). 다른 채널 화면 diff 0줄, 테스트 54개 통과, reviewer 꼭 고칠 것 없음.
- 결과: pipeline/dashboard_order_1219_run/report.md
- 추가(사용자 결정): 날짜 없는 글은 묶음에서 빼서 맨 뒤(efd6cb1). 같은 묶음 이름이 위·아래 두 곳에 나올 수 있음.
- 이어갈 것: 앱 껐다 켜야 적용. 12/24·12/26 카드 시각이 이월 글(케이크보관·와인보관) 때문에 한 칸씩 밀림.

**완료: N살림노트·N데스크피커 기본 발행 시각 07:00·11:00·15:00·19:00 (12/19, PC TK-X1e)** — 12/21 주부터 평일·주말·공휴일 같음, 화면 표시만. 공용 표 naver_publish_times.py. 살림노트 카드는 원고작업지시 문서 표의 '그날 몇 번째'만 빌리고 시각은 새 표(문서는 안 고침). 대시보드·주간 확정 목록 내보내기 N살림노트 줄(옛 shop_naver 공용)도 12/21 주부터 4칸. 12/20 이전 글은 옛 시각 그대로.
- 먼저 한 시험: 최종본 주소 칸 기본값(끝 /) 그대로 저장 → 두 채널 모두 통과(앱 데이터 사본), 기본값 안 바꿈.
- 결과: pipeline/final_defaults_1219_run/sched/report.md — 다른 채널 7곳 HTML·#copy-source 같음, 데이터 해시 같음, 앱 데이터 글별 시각 0편, 테스트 51개 통과, reviewer 꼭 고칠 것 없음.
- 이어갈 것: 앱 껐다 켜야 적용. 최종본 다시 만들기 필요 없음.

**완료: 최종본 날짜·주소 칸 기본값(naver_tips·radar_naver) (12/19, PC TK-X1e)** — 저장값이 없을 때만 날짜 칸 = 대기열 발행 예정일, 주소 칸 = blog.naver.com/beafather/ · guardradar/ (누르면 커서 맨 끝). 화면 칸에만, 저장은 [저장] 눌렀을 때만. 저장 동작은 그대로(사용자 결정: 5번 안전장치 뺌).
- 결과: pipeline/final_defaults_1219_run/report.md — 다른 채널 7곳 HTML 같음, #copy-source 같음, 데이터 해시 같음, 테스트 42개 통과, reviewer 꼭 고칠 것 없음.
- 이어갈 것: 앱 껐다 켜야 적용. 최종본 다시 만들기 필요 없음.

**완료: local-app 용량 정리 + N경제캐기 12/21 그림 일괄 생성 (12/19, PC TK-X1e, 프로젝트 스레드, TK 승인)** — 약 5.8GB → 3.5GB.
- 지움: 파이썬 캐시, 데스크피커 11/16·11/30기획·12/07·12/14 주 + 살림노트 12/14 주 상품 상세 이미지(shrink_detail --clean, 4,024개·600MB, 글자 자료 남음), 옛 데이터 백업 118개(파일별 최근 2개·최근 3일 치는 남김, 472MB), 감자군 후보 그림(26MB).
- 줄임: 데스크피커 12/21 주 상세 이미지 3,086장 1000px JPG(shrink_detail --go, 약 2GB → 0.3GB).
- 그림: N경제캐기 12/21 주 ③~⑨·저녁 3편 40장 AI 생성(역동 프롬프트). ①·②는 TK가 앞서 만든 정적 그림 그대로.

**완료: N경제캐기 12/21 주 원고 12편 앱 입력 + 크림 배경 + 그림 한 장씩 만들기 (12/19, PC TK-X1e, 프로젝트 스레드)**
- 배경 민트 → 크림(#F8F3ED): static/econ/character 6장은 색만 바꿈(API 안 씀), 프롬프트(econ_screen.COMMON_CHAR·SCENE_PROMPT)·캐릭터 시트 문서도 크림.
- 원고 12편(아침 9 + 저녁 후보 3): pipeline/econ_drafts/1221/*.md → 대기열 주차 2026-12-21 에 '직접추가'로 넣고 붙여넣기만 함. 그림·최종본은 안 만듦. 백업 *.backup_before_econ1221_*.json
- 편집 화면 ② '감자군 그림': 칸마다 프롬프트·복사·'이 그림 만들기(유료 1장)' (route /article/<id>/econ-image/<n>). [편집메모] 표시 추가(최종본에 안 나감).
- 원고 검사 걸린 항목: 12편 모두 본문 1,500자 미만, '와..' 없음(문서 원고 그대로 넣음). ④⑤⑦⑨·저녁 3편은 발표 후 ⟦ ⟧ 숫자 교체 필요.
- 이어갈 것: 앱 껐다 켜기 → TK가 그림 한 장씩 만들어 보고 피드백.

**완료: 감자군 캐릭터 확정(B안) (12/19, PC TK-X1e, 프로젝트 스레드)** — ChatGPT 그림 API(image_gen, 유료, TK 요청)로 후보 8장 → TK가 B안 + 선 더 굵게 확정, 이어서 "삐뚤빼뚤 말고 매끈하게" → 굵고 매끈한 선으로 다시 그림 → 몸 감자 자국만 얇은 선으로(B_얇은자국, 최종). 졸라맨 막대 팔다리. static/econ/character 6장(기본·표정 5종) JPG 로 교체, 썸네일 구석 얼굴·AI 장면 프롬프트도 새 그림 기준. 후보·비교 그림은 static/econ/candidates/(git 밖).

**완료: N경제캐기 홈판 전략 확정 규칙 반영 (12/19, PC TK-X1e, 프로젝트 스레드)** — 규칙 tools/econ_rules.md(원고·제목/썸네일·소재/발행).
- 검사(econ_screen.check_draft, tools/econ_check.py): 제목 앞 10자 안 타깃·돈 키워드·공식 꼬리, 본문 1,500~2,500자, 첫 세 문장 숫자, 출처 2회(2번째 문단 + [출처] 목록), 사투리·맺음 인사 없음, 표정 4장 자리(놀람 와.. 뒤·계산기 흠...·울음 게다가 뒤·흐뭇 개인적으로는 옆), 표 1개, [타깃]·[포맷]·[태그 5~10], 썸네일 8~12자, 폴더 검사 시 같은 타깃 연속.
- 썸네일 틀 바꿈: 검정 테두리·회색 배경·빨간 글자 흰 외곽선·구석 감자군 얼굴. [표] 표시 → 표 그림 1장. 최종본 끝에 출처 목록. 샘플 원고 1,519자로 다시 씀(위반 0). 시험 데이터 지움.
- 이어갈 것: 앱 껐다 켜기. 데이터랩은 2027-06-30 전에 NAVER API HUB 키로.

**완료: 경제 블로그 'N경제캐기'(econ_naver, 감자군의 경제 캐기) 5번째 메뉴 추가 (12/19, PC TK-X1e, 프로젝트 스레드)** — 사이드바 N데스크피커 아래. 네이버·수동 붙여넣기, 같은 네이버 키워드 API·OpenAI 키 그대로(새 키 없음).
- 새 파일: econ_screen.py(원고 표시 읽기·검사·썸네일·캐릭터 그림·최종본 HTML), tools/econ_rules.md(사투리 없음), tools/econ_check.py, tools/econ_sample_draft.md, .claude/agents/econ-writer.md, static/econ/character/(감자군 표정 6장), 빈 데이터 content_queue_econ_naver.json·articles_econ_naver.json
- app.py: CHANNELS·MANUAL_KEYWORD_CHANNELS·ECON_CHANNEL, generate_final 에 econ 새 가지만(다른 채널 분기 그대로). 사이드바·index.html 목록에 추가.
- 샘플 글로 추가→붙여넣기→최종본까지 시험 후 시험 데이터 지움. 캐릭터 그림은 기본 표정 그림을 씀(AI 그림은 use_ai=True, 유료라 안 씀).
- 이어갈 것: 앱 껐다 켜기 → 블로그 주소 정해지면 CLAUDE.md 표에 적기 → 첫 글. 네이버에서 형광펜(background-color)이 붙여넣기 뒤 남는지 확인.

**완료: 데스크피커 12/21 주 9단계 검수 (12/17, PC TK-X1e, 프로젝트 스레드)** — 숫자 대조 `pipeline/stage_desk1221_run/11_검수/숫자대조.md`(자동 42건 → 모두 research 에 있음, 표기 차이)
- 독자에게 보이는 '확인 필요' 칸 3편 고침: 스노우볼(미니 약 7×4.5cm), 모니터받침대(DM-95 높이 약 130mm·내하중 20kg, 일리안 약 95,000원), 원목펜꽂이(무디스워크 통 1개, 무게·표면 마감 행 뺌). 원본 pipeline/radar_drafts/_backup/2026-12-21_before_review_20261217/
- radar_check 위반 0 → radar_import --update --apply 3편(백업 articles_radar_naver.backup_before_radar_import_20261217_084730.json). 12/21 주 28편 최종본·예약 아직 없음.
- 이어갈 것: 앱 ② 사진·표지 → ③ 최종본 → 사용자 예약. GIF 0개(PIL 문제)는 그대로.

**완료: 성과(서치콘솔) 화면 탭 바꿈 (12/15, PC TK-X1e)** — 탭: W 칼툴 · W 집차 · W혜택주머니. W싼세계·워드프레스 SHOP (OLD)는 숨기기만(perf_tracker.HIDDEN_TABS, 지난 기록은 perf_cache 에 그대로 남김). 서치콘솔 속성은 연결된 계정 목록에서 자동으로 찾음(.env GSC_SITE_WORKTOOLS / GSC_SITE_JIPCHA 를 적으면 그 값 먼저). 칼툴 글 목록은 워드프레스 공개 글(status=publish, GET 만, 10분 기억). 집차는 앱 채널 wp_garage 를 그대로 씀.
- 지금 로봇 계정에 kaltool365.com·jipcha.com 속성 권한이 없어 두 탭은 "서치콘솔 권한 없음". 이어갈 것: 서치콘솔 두 사이트 '사용자 및 권한'에 로봇 계정 추가 → 앱 껐다 켜기 → 지금 가져오기 → 색인 상태 확인. 백업: perf_*.backup_before_gsc_tabs_20261215.json

**완료: N살림노트 '같이 보면 좋은 글' 주소만·가운데 (12/15, PC TK-X1e, 커밋 edf448d, main 에 합침·push 안 함)** — 보고 `pipeline/related_links_1215_run/report.md`
- shop_formatter 에 살림 전용 블록(주소 https://blog.naver.com/beafather/숫자 만, 가운데, 사이 빈 줄 1개). 다른 채널 diff 0, 테스트 32개 통과, reviewer 문제 없음
- '네●' 30편 최종본 다시 만듦(백업 articles_naver_tips.backup_before_related_links_20261215.json). 이어갈 것: 앱 껐다 켜기(debug=False) · git push · 12/11·12/13 두 편 주소 칸 확인

**완료: N데스크피커 글 끝 서명 1.5배·가운데 (12/15, PC TK-X1e)** — tools/radar_sign_make.py 로 static/radar/sign_deskpicker.png 다시 만듦(판 1800×135→1800×203, 서명 360×108→540×162, 오른쪽 끝→판 가운데). 앞으로 만드는 ③ 최종본부터 적용. 옛 서명 46개는 모두 12/21 주가 아닌 글 폴더라 그대로 둠(사용자 지시: 12/21 주만). 12/21 주 28편(대기열 승인 28·발행 0)은 원고만 들어가 있고 사진 폴더·③ 최종본이 아직 없어 바꿀 파일 0개 → ③ 최종본을 만들 때 새 서명이 자동으로 들어감. 백업: *.backup_before_signature_20261215 (radar_screen.py·tools/radar_sign_make.py·sign_deskpicker.png).

**중단(사용자 요청): W 칼툴 31~60 시험 흔적 정리 (12/15, PC TK-X1e)** — 한 것: ① 워드프레스 미디어 안 쓰는 사본 12개 영구 삭제(31편 첫 시도 389~393, 55편 실패 600~606). 모든 글·페이지 본문·대표이미지·로고(30)·아이콘(38)에서 안 쓰는 것 확인 뒤 지움. 백업: backup/media_정리_20261215/ (사진 12장·목록.csv·미디어정보.json). ② 노션 시험 표 3개(50_프로젝트.csv·50_할일.csv·35_할일_디데이) 휴지통. ③ 원드라이브 15개 휴지통(36·37·39·42·45·46×4·51×2·52×2·54·56_시험_텍스트숫자). ④ 구글 드라이브 업무도구_예제 11개 휴지통(38·41·44·57·60 시트/문서+xlsx/docx, 59 docx).
- 안 한 것(사용자가 직접 지우기로 함): 33편 시트 '서울만 보기' 필터 보기 삭제.
- 남겨 둔 것: 원드라이브 58_병합_정렬.xlsx(요청은 구글로 적혀 있어 애매), 구글 53_환율_계산표(요청은 원드라이브로 적혀 있어 애매)·49_성적표(목록에 없음)·33편 파일, 워드프레스 12/09(1~30편 때) 안 쓰는 미디어 38개+31 kaltool-icon.png(범위 밖).

**완료: W 칼툴 31~60편 앱 입력·워드프레스 예약 (12/15, PC TK-X1e)** — 30편 모두 '예약됨', 12/30~2027-01-28 매일 05:30(31=12/30 글 402 … 60=1/28 글 638). REST 로 30편 확인: 상태 future·날짜·카테고리(엑셀12·구글 시트13·문서PDF14·노션협업15·AI16)·대표이미지=표지(cover.png)·본문 맨 위 표지·H1 없음·캡처 전부 wp-content 주소·200·alt 있음·예제 파일 링크 wp-content·200(43은 원래 예제 없음, 56은 2개)·내부 링크 모두 link_targets 주소·공식 링크 1개. 슬러그도 link_targets 와 같음.
- 고친 것: ① 원고 메타에 슬러그 줄 없음(27편) → link_targets.json 주소로 추가. ② 31~60 폴더에 표지칸.html 없어 표지가 빠짐 → 30편과 같은 형식으로 30개 만듦. ③ wp_publisher.py 예제 파일 종류에 .ics 추가(55편 캘린더 파일 때문에 멈췄음).
- 31편 첫 예약(글 394)은 표지 없이 올라가 지우고 다시 예약(402). 이 서버는 DELETE 요청을 무시함 → `?_method=DELETE` 로 지워야 함. 첫 시도·55편 실패 때 올라간 사진은 미디어 라이브러리에 안 쓰는 사본으로 남음(안 지움).
- 백업: articles/content_queue_worktools_wp.backup_before_wt_import_20261215.json, articles_worktools_wp.backup_before_wt31_cover_fix_20261215.json
- 이어갈 것: 앱 껐다 켜기(wp_publisher 바뀜). 12/30 05:30 31편 공개 확인.

**완료: W 칼툴 31~60 마무리 고치기 3가지 (12/15, PC TK-X1e)** — ① 31편 03_numbers 노란 형광 덧칠 캡처를 같은 대화·같은 위치에서 덧칠 없이 다시 찍음(wt_capture 프로필 크롬, ego 화면 캡처는 이 PC 에서 멈춰서 안 씀). 원고 3단계 제목·본문·캡처 설명을 '표시/칠' → '하나씩 세기'로 고침, captures.json·capture_job.json·캡처계획.md 설명도 맞춤. 31·40·47·56 다른 캡처 21장은 덧칠 없음 확인. ② 60편 캡처 7→6장: 06_restored(01_before 와 같은 표) 빼고 원고·captures.json 에서도 뺌, 파일 지움. ③ 56편 'SUMIFS는 텍스트 숫자를 더하지 않는다' 웹 엑셀로 확인(SUMIFS 200, B2+B3 300) → 대조.md 에 기록, 본문 그대로. 시험 파일 56_시험_텍스트숫자.xlsx 가 원드라이브 업무도구_예제 폴더에 남음(올리지 않는 파일). 시험 중 56_수식_대조.xlsx(웹) F1:Z30 에 잠깐 입력했다가 지움. wt_draft_check 31·56·60 걸린 항목 0. 이어갈 것: 사용자 원고 검토 → "넣어" 하면 앱 입력·예약.

**완료: W 칼툴 31~60 마무리 (12/15, PC TK-X1e)** — 30편 전부 원고 ✔+표지. 이번에 31·40·47·56(클로드 화면 캡처, claude.ai Fable 5.2 '중간', 12/15)·57(비교형으로 방향 바꿈) 새 원고+표지, 55 한국어 화면 재캡처·원고 수정(삭제 창 2개/3개 선택지), 58 03a 등록, 60 시계 아이콘 직접 확인·03b 추가, 59 예시·캡처 일치 재확인. 구글 캘린더 언어는 한국어로 바뀐 상태. 사고 1건: 캡처계획.md 줄 바꾸기가 46개 폴더 전부에 들어가 42개를 specs 의 login 값으로 되돌림(4개만 새 줄). 남은 일: 사용자 원고 검토 → "넣어" 하면 앱 입력(articles_worktools_wp.json)·예약. 56 은 예제 파일 2개(56_남이만든수식.xlsx·56_수식_대조.xlsx) 모두 올릴 것. 계정의 시험 흔적은 지우지 않음(사용자 지시).

**완료: W 칼툴 31~60편 기획표→원고 초안 (12/15, PC TK-X1e)** — 원고 ✔+표지(static/generated/worktools/폴더/cover.png) 25편: 32~39·41~46·48~55·58~60 (글 폴더 pipeline/worktools_drafts/승인전/). 46은 예비4(웹 워드 표 머리글 반복)로 교체. ✖ 5편: 31·40·47·56(claude.ai 캡차 → 사람이 클로드 화면 캡처 필요), 57(줄바꿈 오류 재현 안 됨 → 주제 바꿔야). 앱 입력·예약 안 함("넣어" 할 때). 이어갈 것: 사용자 검토 → 31·40·47·56 사람 캡처 → 57 교체 결정 → 58 03a 캡처 captures.json 등록 여부. 계정에 남은 시험 사본(원드라이브·구글·노션) 정리 필요.

**완료: N데스크피커 대가성 표기 그림·대시보드 정렬·상세 사진 조각 (12/14, PC TK-X1e, 커밋 6b2fed3)**
- 대가성 표기: config RADAR_NOTICE_IMAGE → static/radar/notice_deskpicker_20261214.png(사용자 첨부 00_대가성표기.png, 338×56 투명) 그대로(줄임 끔). 옛 jpg 는 남김. 다음 '③ 최종본 만들기'부터 반영.
- 대시보드(radar_naver): 발행 날짜(저장 > 계획) → 발행 시각(저장 > 기본 시간표, ③ 화면과 같음) 순. 승인 묶음 앞으로 올리기 없음.
- 사진: tools/radar_detail_pieces.py(메인 사진 5장 미만 상품 → 상세 s*.jpg 에서 글자 적은 사진 조각 → _detail/<id>/pieces/). 자동 채우기는 메인 사진 다 쓴 뒤 조각 사용. 12/21 주 미리보기 9개 상품 해당, --go 는 아직 안 함. 데스크주간.md 4단계에 적음.
- 이어갈 것: 앱 껐다 켜기 → `python tools/radar_detail_pieces.py 20261221_radar_naver --go` (사용자 확인 뒤) → 앱 ② 에서 빈 사진 칸 확인.

**완료: N살림노트 대시보드 목표 28·발행일 정렬 (12/14, PC TK-X1e, 커밋 f2fbb33, main 에 합침·push 안 함)** — 보고 `pipeline/dashboard_1214_run/report.md`
- v4_board 목표 표에 12/21 주부터 naver 28 추가, app.py naver_tips 글 목록은 발행일→예약 시각→plan 순서로 정렬. 다른 채널 화면 diff 0, 테스트 28개 통과, reviewer 문제 없음
- 이어갈 것: 앱을 껐다 켜야 반영(debug=False). 발행 시간표·하루 편수 경고는 아직 하루 3칸 → 4칸으로 늘릴지 사용자가 정함

**완료: 데스크피커 12/21 주 원고 28편 앱 넣기 (12/14 23:00, PC TK-X1e, 프로젝트 스레드가 직접 실행)** — 진행 자료 `pipeline/stage_desk1221_run/10_진행/`
- 제목 값 확인(오브보 제목만 '…250ml, 원룸 책상 위 용량·스틱 사용법 정리'로 바꿈, 백업 tools/_backup/) → push_plan --apply 28편 → product_candidates(09_제품후보/검색어28.tsv) → approved.json(사용자 요청으로 Claude 가 고름, 원목펜꽂이에서 MDF 올지 뺌 → 41개) → radar_issue_links 42개 → collect_research → 상세 이미지(ego 스크립트 C:/Users/js625/ego/desk-detail-20261214/, research/_detail/<id>/ 에 s*.jpg·_seg·ocr.txt) → 평가 요약·사양 단락(헤이홈·페블2·페블V2 는 제조사 공식 페이지) → 원고 28편(규칙 10_진행/원고지침_v4.1_20261214.md) → radar_check 위반 0 → radar_import --apply 28편(백업 articles_radar_naver.backup_before_radar_import_20261214_230006.json)
- 안 된 것: radar_gif(이 PC python 에 PIL 이 -I 로는 안 보임 → GIF 0개). 숫자 대조표·9단계 채팅 검수는 안 함.
- 이어갈 것: 앱 껐다 켜기 → ② 사진·표지 → 예약(사용자). 다 올라간 뒤 shrink_detail --clean --go(먼저 묻기).

**완료: N살림노트 규칙 사본 V5.6·V3.1 반영 (12/14 17:00, PC TK-X1e, 프로젝트 스레드가 직접 실행)**
- docs/살림노트/원고지침_네이버_AB.md·원고지침_네이버_C.md V5.5→V5.6, 글뼈대규칙.md V3.0→V3.1(주 28편·하루 4편 숫자, 뉴스 근거 금지, A·B 브랜드 금지, 써 본 척 말, 손만 튀어나오는 표지 금지, PC research 자료 규칙, 검사 도구 3,060자 목표). 줄 끝 CRLF 유지
- 원본: docs/archive/2026-12/N살림노트/글뼈대규칙_V3.0.md·원고지침_네이버_AB_V5.5.md·원고지침_네이버_C_V5.5.md
- tools/salim_check.py: 주 편수·하루 편수를 전제로 한 배정 검사(계열·포맷 수·도입·요약 비율)가 없음 → 고치지 않음. 같은 날짜 검사(소제목·경험 장면 겹침)는 편수와 무관. --week 2026-12-21 ✖ 0
- .claude/agents/salim-writer.md 는 그대로(내용 모순 없음, 'V5.5·V3.0' 판 표기만 옛것)

**멈춤: 데스크피커 12/21 주 기획 — push_plan dry-run 까지 (12/14 16:30, PC TK-X1e, 프로젝트 스레드가 직접 실행)** — 보고 `pipeline/stage_desk1221_run/데스크피커-1221주-기획보고_v1.0_20261214.md`
- 0단계: 블로그 통계 5주·글별 유입 검색어(12/7 주 66편)·쇼핑커넥트(클릭 99·주문 6·예상 수익 6.0만 원) → `pipeline/stage_desk1221_run/01_실적원자료/`, 분석 `02_실적분석.md`. 장부 다시 만듦(156줄, 백업 _backup/).
- 1단계: `tools/assign_cells_20261221.json` → assign_candidates init·akw·search·pick·cat·mvol(실행 폴더 `pipeline/keyword_run/2026-12-21_radar_naver/assign_run_20261214_135507/`) → plan_28.json 직접 작성 → finalize_assign(`tools/assign_confirm_20261221.json`) → plan_28_final.json(검사 위반 0). 충전기는 사용자 결정으로 모란카노.
- 2단계: push_plan --channel radar_naver dry-run 만(28편). 앱 데이터 해시 전후 같음. git 안 건드림.
- 이어갈 것: 제목 궁금증 값 확인(상세 이미지) → 필요한 제목만 고쳐 finalize 다시 → `python tools/push_plan.py --channel radar_naver --plan pipeline/keyword_run/2026-12-21_radar_naver/assign_run_20261214_135507/plan_28_final.json --apply` → 3단계.

**완료: N살림노트 12/21 주 28편 앱 넣기 끝 (12/14 13:30, PC TK-X1e, 프로젝트 채팅이 직접 실행)** — 새 글 26편 + 이월 2편, 하루 4편(평일 07·12·16·20시, 주말 09:30·14:00·17:00·20:30)
- 링크 20개 발급(pipeline/candidates_run/20261221_naver_tips/links.json), 자료 수집(collect_research: 경로는 폴더 이름만, PIL 없어 한 번 멈춤 → --parse-only 로 마무리), 대기열 제품 연결, 확정 목록 Claude outputs/weekly_final_2026-12-21.md
- 원고 pipeline/salim_drafts/2026-12-21/ 26편(22편 Opus·4편 Fable, 검사 ✖ 0). 이월 07·13 예고 문장 고침(원본 12-14/_backup/before_carry_1214/)
- 앱: salim_import text→images→final --apply(26편 오류 0, 그림 130장), 이월 07·13 text·final --force. 백업 *.backup_before_salim_import_{text|images|final}_20261214_13xx.json. 다른 채널 json 해시 같음
- 원고작업지시 3장에 12/21 주 시각 표 추가(백업 docs/살림노트/원고작업지시_Claude-Code.backup_before_1221times_20261214.md)
- 이어갈 것: 사용자가 네이버 예약(예약표 Claude outputs/살림노트_20261221/예약표_1221.md), 이번 주 기록 이번주기록_20261221.md

**멈춤: N살림노트 12/21 주 기획(주 28편 시험) — 확정 파일·앱 넣기 미리 보기까지 (12/14, PC TK-X1e, 프로젝트 채팅이 직접 실행)** — 보고 `Claude outputs/살림노트_20261221/기획보고_1221.md`
- 12/7 주 통계 수집: perf_inbox/2026-12-07/ (조회 612=화면 합계, 클릭 13·주문 2, 글별 99편, 홈판 4.6%). 지표 다운로드는 iframe 주소(blog.stat.naver.com/blog/download?blogId=beafather)를 직접 열어야 받아짐(스크립트 C:/Users/taeky/ego/weekly-collect-20261214/round-07.mjs). 성적표 주간기획/살림_20261221/01_성적표.md
- 계획: 새 글 26 + 이월 2(케이크 12/24·와인 12/26) = 28편(하루 4편), 예비 5, 숍글 11. pipeline/final/plan_20261221.json·edits·categories·must. **대기열에는 안 넣음** — 사용자 "넣어" 뒤 `python tools/push_plan.py --plan pipeline/final/plan_20261221.json --categories pipeline/final/categories_20261221.json --apply`
- 실행: weekly_plan --week 2026-12-21 --seeds/--skip/--must pipeline/final/*_20261221.txt --theme-cap 6 --out pipeline/stage_w1221_run --cache-from pipeline/stage_w1221_sig → --finalize --edits pipeline/final/edits_20261221.json --out pipeline/stage_w1221_run → push_plan 미리 보기(dry-run). 신호 측정 pipeline/stage_w1221_sig·sig2(measure.py). 앱 데이터 해시 전후 같음, git 안 건드림.

**완료: N살림노트 표지 검은 띠 투명도 75% + 예약 안 한 15편 표지·최종본 다시 (12/13, PC TK-X1e)** — 띠 검정 alpha 102→64(불투명도 25%). 선·글씨·배지·크기·위치 그대로, AI 호출 0
- 대상: 발행일 12/14 이후 + platform_published_url 비어 있음 15편(12/17~12/28). 네이버 예약 9편(12/14~16)은 그대로(내용 같음 확인). 최종본은 최신 코드(링크 가운데·▬ 없음·별점 210x61·표기 그림)로 다시 만듦, RSS 주소 채우기는 막음
- 다른 채널 표지 9가지 픽셀 같음, 다른 채널 articles·content_queue 해시 같음. 미리보기 `Claude outputs/살림노트_20261214/표지새틀/미리보기_1213d/`
- 이어갈 것: 앱 껐다 켜기. 백업 `.backup_before_salim_cover_black75_20261213`

**완료: N살림노트 표지 검은 띠 60% + 예약 안 한 15편 표지·최종본 다시 (12/13, PC TK-X1e)** — 띠 검정 alpha 102·위 선 밝은 초록(134,214,160) 6px·1줄 흰색([강조] 밝은 초록)·2줄 (225,225,225)·테두리 (20,20,20) 2px. 배지·폭·두 줄 나누기·크기·위치 그대로, AI 호출 0
- 대상: 발행일 12/14 이후 + 대시보드 '네' 노란색(platform_published_url 비어 있음) 15편(12/17~12/28). 네이버 예약(초록 ✓) 9편(12/14~16)은 그대로, 예비 극세사이불세트(발행일 없음)는 제외
- 다른 채널 표지 9가지 픽셀 같음, 다른 채널 articles·content_queue 해시 같음. 미리보기 `Claude outputs/살림노트_20261214/표지새틀/미리보기_1213c/`
- 이어갈 것: 앱 껐다 켜기. 백업 `.backup_before_salim_cover_black_20261213`

**완료: N살림노트 표지 1줄 가운데 폭 맞추기(v5b) + 미발행 25편 표지·최종본 다시 (12/13, PC TK-X1e)** — 1줄 최대 840px(줄여서 96px까지, 넘치면 두 줄 80px까지), AI 호출 0
- 두 줄 5편(시금치·꼬막해감·뿌리파리·커튼봉설치·딸기보관), 나머지 100~116px 한 줄. 다른 채널 픽셀·해시 같음. 미리보기 `Claude outputs/살림노트_20261214/표지새틀/미리보기_1213b/`
- 이어갈 것: 앱 껐다 켜기. 백업 `.backup_before_salim_cover_v5b_20261213`

**완료: N살림노트 표지 새 틀(v5) 적용 + 미발행 25편 표지·최종본 다시 (12/13, PC TK-X1e)** — image_gen._compose_salim_v5_cover (naver_tips 만), 그림 AI 호출 0
- 다른 채널 표지 9가지 픽셀 같음·다른 채널 json 해시 같음. 리스 배경 coverbg_new2.jpg 로 교체. 미리보기 `Claude outputs/살림노트_20261214/표지새틀/미리보기_1213/`
- 이어갈 것: **앱 껐다 켜기**(새 틀은 앱 재시작 후 '표지 다시 만들기'에도 적용). 1줄이 정사각 썸네일 폭(864)보다 넓어 정사각으로 잘리면 양끝이 잘림 — 확인 필요. 백업 `.backup_before_salim_cover_v5_20261213`

**완료: 주간 승인 다음 주 기본·최종본 🏠 대시보드 버튼(naver_tips·radar_naver) (12/13, PC TK-X1e)** — 결과 pipeline/weekly_default_1213_run/report.md
- 전후 비교 통과(다른 채널 화면 변화 0)·테스트 22개·reviewer 문제 없음. 먼저 커밋한 데스크피커 [내 사진 넣기](0262655)는 검수 전.
- 이어갈 것: **앱 껐다 켜기** 해야 적용. 편집 화면 '대시보드로 돌아가기'도 글 주차로 가게 고침(테스트 24개).

**완료: N살림노트 12/14 주 제철 4편(22~25) 앱 넣기 (12/13 10:59, PC TK-X1e)** — 대기열 4편 추가·글·그림(표지1+본문4)·최종본, 오류 0. 점검: 3,007~3,038자·80자 넘는 문단 0
- 이어갈 것: 앱에서 확인 후 네이버 예약(사람): 12/19 09:30 수도얼었을때·20:30 실내빨래건조, 12/20 09:30 욕실천장곰팡이·20:30 보일러온수안나옴
- 원본: `Claude outputs/살림노트_20261214/제철4편_원고_1213.md`(10:46 판). 백업: `.backup_before_jecheol4_20261213.json`

**완료: N살림노트 12/14 주 재배치 적용 (12/13 10:35, PC TK-X1e)** — 20편 새 날짜·시각 + 최종본 다시, 극세사는 예비(날짜 비움). 이월 7·13·2번(12/24·26·28), 기록 pipeline/final/carryover_20261221.txt
- 그림·살림노트 다른 글 변화 0. 백업: content_queue_naver_tips / articles_naver_tips `.backup_before_salim_move_20261213_1033.json`.
- 이어갈 것: 네이버에 예약을 이미 걸어 둔 글이 있으면 새 시각으로 바꿀 것(네이버는 사람이 함). 새 글 22~25는 위 "멈춤" 참고.

**완료: 소제목 앞 빈 줄 2줄(naver_tips·radar_naver) (12/13, PC TK-X1e)** — 결과 pipeline/heading_gap_1213_run/report.md
- 전후 비교 10편 통과(다른 채널 변화 0)·테스트 13개 통과·reviewer 문제 없음. 앱 데이터 수정 0.
- 이어갈 것: 앱 껐다 켜기 → 다음에 최종본을 만드는 글부터 적용(저장된 최종본은 그대로). 네이버에 한 번 붙여넣어 빈 줄 2개 확인.

**완료(2026-12-13 새벽, PC TK-X1e): 집차 30편 앱 넣기(지시문 09)** — 30/30편·AI 그림 115장, 발행·예약 안 함. 보고 pipeline/garage_drafts/2026-12-14/_보고_09.md
- 이어갈 것: **12/14 07:20 전** 앱 껐다 켜기 → W카앤홈 → 📦 주간 원고 일괄 처리 → "2026-12-14 주"(30편)에서 예약. 예약 전에 보고의 "실제 차처럼 보이는 그림" 목록 확인. 커밋 d093d89(지침 v1.1)는 push 안 함.

**완료(2026-12-13): 집차 30편 고치기·미리보기(지시문 08)** — 보고 pipeline/garage_drafts/2026-12-14/_보고_08.md
- 원고 4곳 고침·30편 위반 0·미리보기 30편 정상. 앱 쓰기 안 함. garage_check.py 만 커밋(push 안 함). garage_rules.md(v1.1) 는 미반영.
- 다음: **12/14 07:20 전** 12-14 주 --apply → 앱 일괄 처리 "2026-12-14 주"에서 예약(명령·순서는 보고 끝).

**완료(2026-12-12): 집차 30편 원고(지시문 07)** — pipeline/garage_drafts/2026-12-14/_보고.md
- 원고 30·도식·_예약표.md 완료. 검사 위반은 4번·20번(제목·키워드 불일치)만 1개씩. 앱 넣기·커밋 안 함.
- 다음: _보고.md '먼저 확인할 것' 확인 → 앱 넣기(V틀 링크 0개가 검사에 걸릴 수 있음).

**완료: 집차 30편 근거(지시문 06) (12/12, PC TK-X1e)** — 지시문 pipeline/garage_inbox/2026-12-14/_지시문-06-30편-근거.md
- 근거 파일 85개(pipeline/garage_inbox/2026-12-14/근거/), 보고: pipeline/garage_inbox/2026-12-14/_보고_06.md. 커밋 안 함.
- 다음: 원고(지시문 07). 빈 곳: 7번 감지기 관리 방법, 10번 ev.or.kr 안내, 24번 온도 숫자.

**완료: 집차 12/13 적용(지시문 05) (12/12, PC TK-X1e)** — 10편 앱 입력·그림 36장·최종본 점검 통과, 발행·예약은 안 함. 보고: pipeline/garage_apply_1213_run/보고_05.md
- 이어갈 것: TK 가 **12/13 05:10 전** 앱(W카앤홈 → 📦 주간 원고 일괄 처리 → 2026-12-13 주)에서 예약. 8번 첫 본문 그림 확인.
- git 주의: 커밋 a053bf9(tools/garage_import.py)는 이 PC 에만 있음(로컬이 GitHub 보다 뒤처진 채 커밋). git reset origin/main 하면 기록이 빠지고 파일은 남으니 다시 커밋·push 할 것.

**완료: 집차 12/13 앱 넣기 미리보기(지시문 04) (12/12, PC TK-X1e)** — 결과 pipeline/garage_apply_1213_run/보고.md
- 남은 것: .env 29~31번 줄을 CARHOME_ 이름으로, 1·3·7번 '함께 보면' 문장 고치기, noindex 결정. 그다음 적용_계획.md 대로(12/13 05:10 전).
- tools/garage_import.py(--sched) 커밋 필요: 이 PC git 기록이 GitHub 보다 3건 뒤처져 못 함.

**완료: 집차 12/13 10편 원고(지시문 02) (12/10)** — 원고 10편·도식 10장·예약표·보고, 검사 위반 0. 보고: pipeline/garage_drafts/2026-12-13/_보고.md (7번 제목 슬래시 표기, 8번 '깜빡임' 문장 누락 등 확인 사항 포함).
- 이어갈 것: 사용자가 보고 확인 → 앱에 넣기(표지는 이때 생성, 예약표 시각 참고). 앱·대기열은 아직 안 건드림.

**완료: 집차 12/13 준비 지시문 01 (12/10)** — 원고지침 v1.0 반영, 작가·검사 도구 맞춤(커밋 d0dbe3e), 공식 근거 18개 저장(pipeline/garage_inbox/2026-12-13/근거/). 보고: pipeline/garage_prep_1213_run/보고.md (못 찾음 목록 포함).
- 이어갈 것: 지시문 02(첫 10편 원고). 도식 png 를 먼저 만들어 photos 폴더에 둔 뒤 검사.

**완료: N살림노트 발행 글 4편 손보기 → 앱에 넣음 (12/10)** — 원고 붙여넣기+최종본 다시 만들기(이미지 생성 아님, 네이버 접속 안 함). 백업: articles_naver_tips.backup_before_refresh_20261210.json, salim_editwatch.backup_before_refresh_20261210.json. /salim-editlist 에 4편 뜸. 자료: pipeline/salim_refresh_1210_run/ (비교.md).
- 이어갈 것: 사용자가 [바뀐 부분 보기]로 네이버 편집기에 바꿔 넣고 [반영 완료]. 내부 링크는 글 제목에 주소를 직접 걸어야 함(비교.md 링크 표).

**완료: N살림노트 '네이버 수정 대기' 화면 2단계 (12/10)** — 코드만 만들고 실제 기준점 파일은 아직 없음(사용자가 버튼으로 만듦). 시험 12개 통과(복사본), 다른 채널 화면 HTML 전후 동일. 자료: pipeline/salim_editlist_run/ (시험결과.md·전후비교.md·캡처 2장).
- 사용법: ① N살림노트 첫 화면 [✏️ 네이버 수정 대기 (기준점 필요)] → [처음 기준점 만들기](발행된 글의 지금 내용을 기준으로 저장, 장부는 안 바뀜) ② 평소처럼 앱에서 글 고치기(붙여넣기·메타 저장) ③ 같은 링크로 목록 보기(수정 대기 N편) ④ [바뀐 부분 보기]에서 바뀐 문단 [복사] → [네이버 글 열기]로 가서 네이버 편집기에서 바꿔 넣기(표는 직접) ⑤ 끝나면 [반영 완료] → 목록에서 빠지고, 다시 고치면 다시 뜸.
- 알아둘 것: 기준 사본은 salim_editwatch.json(git 제외, 드라이브로 공유). 두 PC 동시 사용 주의. 발행일 비었거나 미래인 글은 고쳐도 기록 안 함. 주소가 첫 화면뿐인 글은 [네이버 글 열기] 대신 '주소 없음' 표시.
- 이어갈 것: 사용자가 기준점 버튼을 눌러 실제로 써 보기.

**완료: N살림노트 '네이버 수정 대기' 화면 1단계 조사·설계 (12/10)** — 코드·앱 데이터 수정 0. 결과: pipeline/salim_editlist_run/조사보고.md
- 이어갈 것: 사용자가 설계(해시 비교·옆 파일 salim_editwatch.json·before_request 훅·첫 기준점 버튼) 확인하면 2단계 만들기. 만들기 전에 app.py 등 미커밋 변경 먼저 정리.

**완료: W 칼툴 30번 추가 예약 발행 (12/9, PC TK-X1e)** — 12/29 05:30 예약됨(글 번호 372, 슬러그 ai-meeting-notes-claude-check, 카테고리 AI 업무 활용). 사이트에서 확인: 캡처 3장·표지 맨 위·대표이미지·H1 없음·/static 없음·회의록 양식(docx) 링크 200. 이로써 16~30편 15편 모두 예약(12/15~12/29). 30번은 양식 화면·비교 화면 캡처 없음(글에서 파일·글로 대신 설명). 1~29편은 안 건드림.

**완료: W 칼툴 16~29편 앱 입력·예약 발행 (12/9, PC TK-X1e)** — 14편 모두 워드프레스 '예약됨'(12/15~12/28 매일 05:30, 16=12/15 … 29=12/28), 사이트에서 읽어 확인: 표지가 본문 맨 위·대표이미지, 캡처 수 원고와 같음, H1 없음, /static 없음, 예제 파일 링크 200. 30번은 범위 밖이라 안 넣음(캡처 3장으로 규칙은 통과하지만 양식 화면·비교 화면을 못 찍어 보류). 1~15편·기존 사이트 글은 안 건드림(앱 데이터도 기존 15편 변화 없음).
- 코드: tools/wt_import.py(--only 16-29 --first-date, 표지·예약 시각 자동), wt_batch.py(카테고리 5개 허용), wp_publisher.py(예제 파일 영문 이름으로 업로드·download 속성·표지 아래 최종 업데이트 줄·파일을 이미지보다 먼저 올림). 원고 14편 메타에 슬러그 줄 추가. 백업 articles/content_queue_worktools_wp.backup_before_wt_import_20261209.json.
- 알아둘 것: 첫 시도 4번이 파일 이름 오류로 실패하면서 16번 이미지가 중복 업로드됨(미디어 라이브러리에 안 쓰는 사본 약 5세트, 글에는 영향 없음, 안 지움). 사이트가 엑셀을 text/plain 으로 내보내서 링크에 download 를 붙임(서버에서 xlsx 형식을 고치면 더 좋음). 사용자가 볼 것: 16번 캡처 속 주소(문서 ID), 22·23·26번 시험 자료 지우기, 27번 탭 이름, 28번 notion.site 주소.
- 이어갈 것: 12/15 05:30 첫 글(16번)이 실제로 공개되는지·표지가 두 번 안 보이는지 확인.

**완료: W 칼툴 16편부터 발행 코드 수정 (12/9, PC TK-X1e)** — ① 칼툴 최종본에는 본문 맨 위 H1 제목을 안 넣음(app.py 최종본 만드는 곳, 칼툴·워드프레스 한정). ② 칼툴 발행 때 본문의 예제 파일 링크(/static/generated/...)를 워드프레스 미디어에 올려 그 주소로 바꾸고(wp_publisher.upload_attachment·publish_post upload_files), 저장본에도 반영, /static 링크가 남으면 발행 중단. 1~15편 사이트 글은 안 건드림. 가짜 업로드로만 시험(실제 사이트 업로드·발행은 안 함).
- 이어갈 것: 16~30편 앱 입력 후 예약 발행 때 첫 글 하나로 예제 파일 링크가 사이트 주소로 바뀌는지 확인.

**완료: W 칼툴 16~30편 준비 (12/9, PC TK-X1e)** — 15편 모두 예제 파일·대조·캡처(3~9장)·원고(Opus)·표지 완성, 원고 검사 15편 모두 통과(걸린 항목 0). 앱 입력·예약 발행은 안 함. 글 폴더 pipeline/worktools_drafts/승인전/16~30_*/ (원고.md·표지칸.html), 표지 static/generated/worktools/NN_slug/cover.png. 검사 도구(wt_draft_check.py): 대조.json 새 형식(status ✔/해당 없음), 가리지 않고 찍은 캡처, 노션 한국어 도움말 주소를 인정하게 고침. 캡처 도구(wt_capture.py)에 설문지·캘린더·웹 워드·노션·Claude 주소와 mask:false 옵션 추가.
- 순서: 기획표 순서대로, 단 19번(AI 수식)을 16번 앞으로 당기기 권장(AI 글을 첫날에 넣어 카테고리 5개를 일찍 골고루 노출).
- 사용자가 볼 것: 각 원고 아래 '확인할 거리'(특히 16번 주소 보임, 27번 그림 속 탭 이름 불일치, 28번 notion.site 주소 보임, 23번 '63줄' 표시). 노션·OneDrive·Claude 에 남은 시험 자료 지우기(22·23·26번).
- 이어갈 것: 앱 입력(wt_import.py)은 표지칸.html 을 최종본 맨 앞에 넣는 방식으로(1~15번과 같음), 챗GPT 대신 Claude 로 확인한 글은 제목에 챗GPT 없음. 기획서(칼툴_기획서_발행일정·소재·이미지.md)는 못 찾아 기획표·기획지침만 따름.

**완료: W 칼툴 12/7 주 15편 예약 발행 (12/9, PC TK-X1e)** — 1~10번 12/9 18:00부터 1시간 간격(10번 12/10 03:00), 11~15번 12/10~14 05:30. 워드프레스 글 15편 모두 '예약됨'·표지가 대표이미지+본문 맨 위. 15편 최종본 앞에 표지 칸 추가(백업 articles_worktools_wp.backup_before_cover_in_final_20261209.json), 칼툴 cover_fallback 켬, 슬러그·카테고리 사이트 버그 2건 수정. 중복 사진 지움.
- 이어갈 것: 12/9 18:00 첫 글이 실제로 공개되는지, 테마가 표지를 두 번 보여 주지 않는지 확인.

**완료: W 칼툴 '주간 원고 일괄 처리' 화면 (12/9, PC TK-X1e)** — wt_batch.py + templates/wt_batch*.html, 사이드바 '📦 주간 원고 일괄 처리'(/wt-batch). 혜택주머니 코드는 안 고침(복제). 대표·세부·묶음 칸 없음, 표지 없으면 표시만. 예약 시각은 platform_published_at/scheduled_time 두 칸(저장 시 백업 articles_worktools_wp.backup_before_wt_batch_*.json). 12/7 주 15편 시각 화면과 일치 확인. 실제 예약 발행 버튼은 안 누름·실발행 경로(카테고리 읽기·단건 발행 호출)는 시험 안 함.

**완료: W 칼툴 표지 15편 (12/9, PC TK-X1e)** — tools/wt_cover.py(--go), 로고 assets/kaltool/. 각 글 폴더에 cover.png 저장, articles_worktools_wp.json 의 covers·cover_alts 에 연결(백업 articles_worktools_wp.backup_before_cover_20261209.json). 발행 안 함. 앱 화면에서 표지 보이는지·발행 시 대표이미지로 올라가는지는 아직 안 봄.

**완료: W 칼툴 발행 연결 + 15편 발행 정보 (12/9, PC TK-X1e)** — 예약 전송·발행은 안 함. 검색엔진 차단 설정 안 건드림.
- 코드: config.py·app.py(worktools_wp 사이트 = .env WORKTOOLS_WORDPRESS_URL/USERNAME/APP_PASSWORD), wp_publisher.publish_post(slug), metadata_parser("슬러그:"). 슬러그는 W 칼툴만 전송.
- 데이터: articles_worktools_wp.json 15편에 슬러그·예약일시 입력(백업 articles_worktools_wp.backup_before_wt_publish_info_20261209.json). 1~10번 12/13 05:30부터 2시간 간격, 11~15번 12/14~18 매일 05:30.
- 이어갈 것: 사용자가 WORKTOOLS_WORDPRESS_USERNAME·APP_PASSWORD 를 .env 에 넣어 주면 연결 시험(글 만들기 없이 읽기만) → 앱 발행 버튼은 사용자가.

**완료: 데스크피커 12/14 주 검수 반영·보류 살리기·앱 넣기·이미지 (12/9, PC TK-X1e)** — 원고 27편 앱에 넣음(백업 articles_radar_naver.backup_before_radar_import_20261209_120903.json), 12/18-3 비움.
- 이미지: 표지 27·표·별점·GIF·사진 칸 자동, AI 장면 14칸 생성(research/_ai/, 약 15장 비용). 스크립트 pipeline/stage_desk1214_run/11_이미지/make.py
- 다음(사용자): 앱 ② 화면에서 사진 확인 → 최종본 → 발행. 최종본은 아직 안 만듦.

**완료: 12/14 주 5~8단계 (데스크피커, 12/9)** — 링크 28·research 28·원고 22편(pipeline/radar_drafts/2026-12-14/), radar_check 위반 0. 보류 6칸. radar_import 안 함.
- 보고: pipeline/stage_desk1214_run/10_진행/보고.md · 숫자 대조: 숫자대조.md
- 이어갈 것: 사용자 원고 확인 → 보류 6칸 처리 결정 → radar_import(지시 있을 때만).

**완료: N살림노트 12/14 주 21편 앱에 덮어 넣기 (12/9, PC TK-X1e)** — 02·08 출처 이름 일반화, 07 FAQ 빈 줄 삭제(원본 pipeline/salim_drafts/2026-12-14/_backup/). text → images(표지 21·본문 84) → final(--allow-rss) 오류 0, 다른 글·다른 채널 변화 없음. 데이터 백업 *_naver_tips.backup_before_salim_import_{text_20261209_0805, images_20261209_0806, final_20261209_0822}.json
- 이어갈 것: 발행은 사용자가 직접(12/14~12/20). 상품 상세 이미지는 아직 안 지움. 11/30 주 글 2026-11-30_ef55df08 에 별점 상자 경고(SM:WARN)가 남아 있음(이번에 안 건드림).

**진행 중: N살림노트 12/14 주 21편을 새 포맷(V3.0·V5.5)으로 다시 쓰기 (12/9, PC TK-X1e)** — 1번 규칙 교체부터. 앱 넣기(--apply)·발행 금지, 미리 보기에서 멈춤. 네이버 예약 글 없음(사용자 확인).
- 순서: 규칙 교체 → 에이전트·지시·salim_check → 옛 원고 _backup/v54/ → _준비표 → salim-writer 21편(하루 3편마다 검사) → 이번주기록 → salim_import --week 2026-12-14 --stage final --out <임시>
- 실행한 명령: git log origin/main..HEAD; git fetch; git reset origin/main; python -X utf8 tools/salim_check.py --week 2026-12-14
- 진행: 규칙·검사·에이전트 커밋(43d7359) 끝, 옛 원고 21개 _backup/v54/ 로 옮김, _준비표.md 새로 만듦. 원고 12/14분부터 작성 시작(공통 지시 _다시쓰기_공통.md).
- 12/14분 01~03 완료(salim_check ✖0). 12/15분 04~06 완료(✖0). 12/16분 07~09 완료. 12/17분 10~12 완료. 12/18분 13~15 완료. 12/19분 16~18 완료. 12/20분 19~21 완료.
- 완료(2026-12-09): 21편 새 포맷 다시 쓰기·검사(21번 ✖1은 의도)·이번주기록·앱 넣기 미리 보기(오류 0)까지. 실제 앱 넣기는 안 함 — 사용자 검수 뒤 지시. 12/14 글 3편은 12/13까지 넣어야 함(--force).

**진행 중: N살림노트 글 포맷 22개 규칙 교체 (12/9)** — 1번 조사·5번 FAQ 확인 끝(pipeline/salim_format22_run/report.md). 2·3·4·6번은 첨부 4개(V3.0·V5.5 2개·포맷확장_전후비교_1208.md)가 없어 대기.
- 다음: 사용자가 4개를 `Claude outputs/살림노트_포맷22/` 에 넣으면 2번부터. 규칙·검사 코드는 아직 안 바꿈.
- 실행한 명령: git log origin/main..HEAD; git fetch; git status; python -X utf8 tools/salim_check.py --week 2026-12-14; (임시) faq_test.py 로 shop_formatter.parse_sections 호출
- 12/9 재지시(21편 다시 쓰기): 0번 상태 확인만 함 → 21편 모두 앱에 글·이미지·최종본·발행 날짜까지 들어가 있음(published=False). 첨부 4개 여전히 없어 1번에서 멈춤. 덮어쓰기는 salim_import --force 로 같은 id 가능, 단 발행 날짜가 오늘 이하가 되면 거부(첫 글 12/14).

**완료: N살림노트 12/14 주 21편 앱에 넣기 (12/9, PC TK-X1e)** — 글·이미지(본문 84·표지 21)·최종본·발행일 오류 0, 네이버 발행은 안 함(사람).
- 백업: *_naver_tips.backup_before_salim_import_{text_20261209_0026,images_20261209_0027,final_20261209_0044}.json. RSS 로 지난 글 7편의 발행 주소만 채워짐.
- 이어갈 것: 사용자가 확인 후 네이버 발행. 상품 상세 이미지 비우기는 사용자 확인 후.

**완료(넣기 대기): N살림노트 12/14 주 원고 고치기 + 앱 넣기 미리 보기 (12/9, PC TK-X1e)** — 미리 보기 21편 매칭 1개씩·오류 0. 실제 넣기는 사용자가 "넣어" 한 뒤에만.
- 21번은 솔라스 1제품으로 새로 씀(원본 _backup/). salim_check ✖ 1 = 뺀 한일 링크(확정 목록·대기열에 남아 있음, 의도). 원고작업지시 3장에 12/14 주 시각 표 추가.
- 넣어 뒤: python -X utf8 tools/salim_import.py --week 2026-12-14 --stage text --apply → --stage images --apply → --stage final --apply --allow-rss
- 실행한 명령: git fetch; git reset origin/main; salim_check.py --week 2026-12-14; salim_import.py --week 2026-12-14 --stage final --out <임시 폴더>

**완료: N살림노트 12/14 주 링크·자료·대기열·원고 21편 (12/9, PC TK-X1e)** — 검사 ✖ 0, 이번 주 기록 `Claude outputs/살림노트_20261214/이번주기록_20261214.md`. 앱 넣기·발행 안 함.
- 이어갈 것: 채팅에서 원고 파일 검수 → 앱 넣기는 따로 지시. 상세 이미지 비우기는 사용자 확인 후.
- 12/8 밤: 1~8단계 끝(링크 13개 연결, 대기열 백업 backup/content_queue_naver_tips.backup_before_update_products_20261208_234500.json, 확정 목록 Claude outputs/weekly_final_2026-12-14.md, 준비표 pipeline/salim_drafts/2026-12-14/_준비표.md). 9단계(원고) 시작.
- 원고 12/14분(01~03) 저장 완료. 사실 확인 04~09, 원고 04~06 진행 중.
- 원고 12/15분(04~06) 저장, 검사 ✖ 0.
- 원고 12/16분(07~09) 저장, 검사 ✖ 0 (07은 분량 보완, 원본 _backup/). 10~18 작성 중.
- 원고 12/17분(10~12) 저장, 검사 ✖ 0. 13~21 작성 중.
- 원고 12/18분(13~15) 저장, 검사 ✖ 0. 16~21 작성 중.
- 원고 12/19분(16~18)·12/20분(19~21) 저장, 검사 ✖ 0.
순서: issue_links(2폴더, 미리보기→--execute) → collect_research → products_20261214.txt → push_plan --update-products(--apply) → /export-weekly-final → salim-writer 21편 → salim_check.
명령: python tools/issue_links.py --run pipeline/candidates_run/20261214_naver_tips[_b] --execute ; python -I tools/collect_research.py --run <폴더> ; python tools/push_plan.py --products-txt pipeline/final/products_20261214.txt --update-products [--apply] ; python tools/salim_check.py --week 2026-12-14

**완료: 업무도구 화면 이름 → W 칼툴, 원고 15편 앱에 넣음 (12/8)** — tools/wt_import.py(주 2026-12-07, 캡처는 static/generated/worktools/, 같은 제목은 건너뜀). W 칼툴은 최종본 자동 표 변환 끔.
이어갈 것: 사용자 검토(원고별 확인할 거리), 표지 그림 없음. 발행 기능 만들 때 예제 xlsx 등 내려받기 링크(/static/…)를 워드프레스에 올려 주소 바꾸는 처리가 필요. 켜 둔 앱은 껐다 켜기.

**완료: 앱에 '업무도구' 메뉴 (12/8)** — 맨 위 업무도구(주간 승인·발행 현황·📝 원고 목록·규칙·워드프레스 이력), W혜택주머니·W싼세계는 '올드버전' 묶음으로 위치만 이동. 원고 목록은 읽기 전용(wt_screen.py). 새 빈 데이터 파일 content_queue_worktools_wp.json·articles_worktools_wp.json. 아직 없는 것: 원고를 앱 글로 넣기, 일괄 예약 발행, 사이트 접속 정보(도메인 정한 뒤 app.py worktools_wp 의 wordpress_site). 앱 첫 화면 기본 채널은 그대로 혜택주머니(DEFAULT_CHANNEL). 켜 둔 앱은 껐다 켜야 보임.

**완료: 업무도구 승인 전 1~15번 원고 15편 (12/8 밤, 집 PC TK-X1e, 구글 드라이브 G:)** — 캡처 마무리(글마다 4~16장, 05~15번 UI 샷은 _helpers/ui.py 로 찍어 capture_job.json 에 manual:true → 이 폴더들은 --job 다시 돌리지 말 것), 원고 pipeline/worktools_drafts/승인전/NN_*/원고.md 15편 wt_draft_check 모두 ✔. 검사기 고침(tools/wt_draft_check.py: _xlfn. 접두어 무시, 예제 xlsx 조건부 서식·유효성 규칙과 대조.md·캡처_관찰.md 에 적힌 수식 인정, TRUE/FALSE·백분율·쉼표 소수 표기 인정, 대조.json 없는 수식 없는 글은 대조.md 로 통과; 옛 판 .backup_before_rulefix_20261208).
- 발견: 07 웹 엑셀에서 표 범위를 소스로 고르면 고정 주소가 들어가 새 항목이 안 나옴 → =INDIRECT("표1[...]") 로 해결(원고를 이 결과로 다시 씀). 06 CSV 세 인코딩 모두 구글 시트에서 정상 → 원고 제목을 '세 파일 비교'로 바꿈(깨짐 캡처 없음).
- 온라인 예제 변화: 05 피벗 행 담당자+열 월, 07 엑셀 사본 표1·항목 2개·INDIRECT 유효성, 10 구글 시트 사본 체크박스. 구글 드라이브 루트에 06 CSV 3개·가져온 시트 3개, 15 구글 문서 2개 남음(삭제 안 함).
- 원고마다 '확인할 거리'에 사람이 볼 것 있음(직접 확인 못 한 문장). 다음: 사용자 검토 → 발행 순서(승인 전 하루 1편).

**(지난 기록) 집 PC에서 이어가기 — 업무도구 1~15번 (12/8 회사 PC TK-X1E에서 멈춤, 마지막 커밋 이후)**
1. 앱 폴더로 가서 `git pull` 먼저(구글 드라이브 동기화로 파일이 이미 와 있어도 pull 로 맞춘다). 집 PC는 구글 드라이브 문자가 G: 가 아닐 수 있다 → 경로는 그 PC의 '내 드라이브\DataBase\local-app' 기준.
2. 파이썬: flask 가 있는 버전을 쓴다(회사 PC는 `py -3.14`). 필요한 것: `py -m pip install playwright openpyxl fpdf2 pillow`. 크롬이 설치돼 있어야 함(Playwright 가 channel=chrome 사용, `playwright install` 은 안 해도 됨).
3. 캡처 로그인 다시: 캡처용 크롬 프로필은 PC마다 따로(%LOCALAPPDATA%\local-app-wt-capture). `py tools/wt_capture.py --login` → 구글·마이크로소프트(로그인 상태 유지 '예') 로그인 → 창 모두 닫기 → `py tools/wt_capture.py --check` 둘 다 ✔. (MS는 excel.cloud.microsoft 로 확인함)
4. 예제 파일은 이미 원드라이브·구글 드라이브에 올라가 있고 doc_url 도 저장돼 있음 → 다시 --upload 하지 말 것(원드라이브에 '이름 1' 중복 생김). 엑셀 설치는 예제를 새로 만들 때(wt_make_example 의 PC 엑셀 계산)만 필요.
5. 남은 순서: ① 15번 PDF 캡처 1장 이상 더('Google 문서로 열기' 결과, 스캔 PDF; pipeline/worktools_drafts/승인전/_helpers/p15.py, 15_pdf_text/capture_job_v2.json) ② 05~14번 메뉴·대화상자 캡처(승인전/캡처_진행.md 글별 다음 단계; 05번 피벗은 온라인에 만들어 둠) ③ 사진 설명 고치기(04·08번, 캡처_진행.md) ④ 글마다 worktools-writer(Opus)로 원고 → `py tools/wt_draft_check.py <글 폴더>` ⑤ `git add -f pipeline/worktools_drafts/승인전` 후 커밋·push.
6. 수집·캡처는 Sonnet, 원고는 Opus. 캡처용 크롬은 한 번에 하나만.

**진행 중: 업무도구 승인 전 1~15번 원고 (12/8, PC TK-X1E) — 캡처 도중 멈춤(PC 종료)**
- 기획표: docs/업무도구/기획표_승인전_30편.md (사용자 [확인] 받음: 5가지 모두 제안대로, 우선 1~15번만 원고). 수집·예제·캡처는 Sonnet, 원고는 Opus(worktools-writer).
- 끝난 것: 15편 예제·수식 대조 모두 ✔ (pipeline/worktools_drafts/승인전/NN_*/, 설계 specs/). 캡처 도구 tools/wt_capture.py 확장(--upload, 샷별 actions, gdrive/gdoc, MS 로그인 = excel.cloud.microsoft) 실제 시험 통과. 1~14번 doc_url 채움·셀 화면 캡처 4~6장.
- 남은 것: ① 캡처 마무리(UI 메뉴 화면은 02번만 끝, 05번 피벗은 온라인에 만들어 둠, 15번 2장(Google 문서로 열기 결과·스캔 PDF 남음, _helpers/p15.py); 임시 도우미 스크립트 승인전/_helpers/) — 승인전/캡처_진행.md 참고(needs_ui 메뉴 화면 actions, 15번 PDF는 드라이브→Google 문서로 열기 캡처, 글마다 캡처_관찰.md) ② 글마다 worktools-writer 로 원고 → py -3.14 tools/wt_draft_check.py ③ 커밋·push.
- 주의: 캡처용 크롬 창은 한 번에 하나(프로필 잠김). 엑셀 파일을 다시 --upload 하면 원드라이브에 "이름 1" 중복이 생김(doc_url 있으면 건너뛸 것). 15번 capture_job tool 이름 "gdrive_docs" → 도구가 아는 이름으로.

완료: 업무도구 작가(.claude/agents/worktools-writer.md)에 '승인 기준(애드센스 정책 요약)' 블록 추가 (12/8, PC TK-X1E)

완료: W카앤홈 4단계(처음부터 끝까지 가짜 시험) (12/8, PC TK-X1E) — 가짜 상품·라벨 사진 → 받은편지함 변환 → 작가 원고(2,530자, 위반 0) → 시험용 복사본에 넣기(가짜 그림 표지 1+본문 3+직접 사진 1) → 최종본·일괄 처리 화면 열림. 코드 수정 없음, 실제 데이터 그대로, 시험 파일 삭제. 참고: 이 PC 는 앱 도구를 Python 3.14 로 돌려야 함(3.15 에는 flask 없음).
이어갈 것: 사이트 열 때 .env CARHOME_WORDPRESS_URL/USERNAME/APP_PASSWORD, 카테고리 4개, 배너 주소(tools/garage_banner.json), link_check.py '우리 사이트' 목록에 도메인 추가, 테마에 따라 본문 첫 표지 빼기 확인, CLAUDE.md 표 도메인. 아직 시험 안 한 것: 실제 워드프레스 발행, 실제 AI 그림.


**완료: W카앤홈 2단계 — 새 도구만 만듦 (12/8, PC TK-X1E)** — tools/garage_{rules.md, check.py, banned.json, inbox_build.py, import.py, banner.json, banner_upload.py}, .claude/agents/garage-writer.md, pipeline/garage_inbox·garage_drafts/2026-12-21. 앱 코드·데이터 수정 없음. 임시 복사본에서 가짜 이미지로 1편 통과.
이어갈 것(3단계, 화면 이름은 'W카앤홈'으로 확정): config(CARHOME_WORDPRESS_*), app.py 채널(wordpress_site 필수·SHOP_WP_SITE_CHANNELS 에 넣지 않음·EXTERNAL_IMAGE_CHANNELS 에 추가), **본문 AI 그림 장수 = 원고의 그림 줄 수(0~4)·지정 소제목에 배치**(지금 앱은 새 채널에 자기 방식으로 정함), 빈 content_queue_wp_garage.json([])·articles_wp_garage.json({}), 배너·표지(띠, 색 변경), 사이드바(W싼세계 아래), garage_batch, CLAUDE.md 채널 표, 전후 비교 + reviewer. 본문 AI 그림 최대 4장(표지 제외)은 지침 2장에 한 줄 추가함.

**완료: W카앤홈(wp_garage) 채널 조사 1단계 (12/8, PC TK-X1E, 코드 수정 없음)** — 보고서 pipeline/carhome_setup_run/01_조사_보고.md
이어갈 것: 원고지침 문서(7~10절 포함)를 받고 아래 추천 3가지를 확정하면 2단계(tools/garage_*.py 복제). 받은 값(공백 제외 글자 수·링크 수): H 규격 읽는 법 2,500~4,000·0~1 / V 차종별 규격 3,000~4,500·1~3 / M 셀프 교체 2,500~4,000·0~2 / X 증상 해결 2,000~3,500·0. 직접 사진 있는 소제목엔 AI 그림 없음. 추천(미확정): AI 본문 그림은 사진 없는 소제목에 최대 2장, 메뉴는 W싼세계 바로 아래, 표지는 싼세계 띠 모양에 색만 변경. 주의: 숨김 채널로 도구를 돌리면 혜택주머니에 들어감.

**완료: 업무도구 블로그 1차 준비 (12/8, PC TK-X1E)** — 채널 worktools_wp(숨김), tools/wt_*.py, 작가 worktools-writer, docs/업무도구/(스킬 초안·페이지 5개). 시험 3편은 예제·수식 대조까지 ✔, 캡처는 로그인 전이라 멈춤(원고 없음).
이어갈 것: 사용자가 `python tools/wt_capture.py --login` 으로 로그인 → 예제 올리기·캡처 완성 → 원고·검사. 앱 입력 도구·실적 분석은 도메인 뒤. 혜택주머니 새 주 작업은 더 돌리지 않음.

**완료: 살림노트 12/14 주 제품 후보 2줄 다시 찾기 (12/8)** — 리스 문걸이 행거·꼭꼬핀, 결과 pipeline/candidates_run/20261214_naver_tips_b/ (시트 pipeline/final/product_search_20261214_b.tsv). 링크 발급·앱 넣기 안 함.
다음: 사용자가 고름.

**완료: 살림노트 12/14 주 제품 후보 수집 (12/8)** — 결과 pipeline/candidates_run/20261214_naver_tips/ (13줄 모두 후보 있음, 단 리스걸이는 수건걸이뿐·달력걸이는 자석 고리뿐). 링크 발급·앱 넣기 안 함.
다음: 사용자가 앱 /product-check 에서 고름.

**완료: 살림노트 12/14 주 앱 넣기 (12/8)** — 12편 검색 의도·빠진 내용·세부 항목을 확정 제목에 맞게 고친 뒤 push_plan --apply, 대기열 218→241(+23: 일정 21·예비 2). 백업 backup/content_queue_naver_tips.backup_before_push_plan_20261208_090751.json, 계획 백업 pipeline/final/plan_20261214.backup_before_intent_fix_20261208.json. 되돌리기: python tools/push_plan.py --undo
이어갈 것: 원고 작성(아래 12/8 미리 보기 기록은 지난 것).

**완료: 살림노트 12/14 주 확정·앱 넣기 미리 보기 (12/8)** — 일정 21·예비 2, 숍글 8/21, 제품 링크 없음. --apply 안 함(사용자가 "넣어" 한 뒤에만). 이번 주 기획 호출 5번째까지 씀(더 금지).
실행(순서대로):
1) python tools/weekly_plan.py --week 2026-12-14 --seeds pipeline/final/seeds_20261214d.txt --skip pipeline/final/skip_20261214.txt --must pipeline/final/must_20261214d.txt --theme-cap 2 --out pipeline/stage_w1214_run4 --cache-from pipeline/stage_w1214_run2
2) python tools/weekly_plan.py --finalize --week 2026-12-14 --edits pipeline/final/edits_20261214.json --out pipeline/stage_w1214_run
3) categories_20261214.json 에 13개 카테고리 입력(백업 categories_20261214.backup_before_cat13_20261208.json)
4) python tools/push_plan.py --plan pipeline/final/plan_20261214.json --categories pipeline/final/categories_20261214.json   (넣을 때만 끝에 --apply)
채움 표시(통과 기준 미달, 2주 뒤 따로 비교): 뿌리파리, 벽지보수, 와인보관, 무타공선반, 시금치보관, 커튼봉설치, 꼬막해감, 대기전력, 헌옷버리기
원고 전 확인: 바꾼 소제목은 세부 항목(points)이 비어 있고, 검색 의도·경험 자리 칸은 옛 설계 그대로.

**완료: 12/14 주 3단계 제품 후보 (데스크피커, 12/8, PC 설성목장)** — candidates_run/20261214_radar_naver (28칸), 확인 stage_desk1214_run/09_제품후보/확인.md. 12/7 주 변화 없음.
이어갈 것: 4단계 제품 체크는 사용자가 직접. 표에서 고를 칸: 버즈4 프로·M70F·MX Keys S(대표 상품), 크리스마스리스(후보 2개가 리스 아님).
사용자가 알려 준 시간대(발행 시각 1~4번으로 이해, 확인 필요): 07:00~20 / 11:10~30 / 15:20~40 / 19:00~30. 커밋 안 함(이 PC git 기록이 앞 PC 것보다 뒤).

**완료: 12/14 주 push_plan --apply (데스크피커, 12/8)** — 대기열 +28(143→171), 제목 07_제목확정.md 와 일치, 12/7 주 28개 변화 0. run id: `kw_radar_naver_20261214`
되돌리기: `python tools/push_plan.py --channel radar_naver --undo-run-id kw_radar_naver_20261214` (미리보기, --apply 로 실행). 백업 pipeline/stage_desk1214_run/_backup/content_queue_radar_naver.backup_before_push1214_20261208_001049.json
이어갈 것(다른 PC): 드라이브 동기화 확인 → git fetch → git reset origin/main → git status 확인. 데스크피커 12/14 주 다음 단계(3 제품 후보)는 지시 받은 뒤에.
필립스 휴 플레이 갈래는 `조명`으로 바꿈(대기열·plan_28_final.json, 12/8). git: TK-X1E 의 갈라진 옛 기록은 그 PC 의 backup/local-1208 가지에 보관, main 은 origin 에 맞춰 커밋·push 함.
radar_screen.py(함께 보면 좋은 글 고르는 순서 변경, 12/7)도 이번에 커밋 — 문법만 확인, 검수는 안 함.

**완료: 12/14 주 지시문 ③ (데스크피커, 12/8)** — 06 값확인·07 제목확정(pipeline/stage_desk1214_run/), assign_run_20261207_232832/plan_28_final.json, push_plan 미리보기 28편(겹침 0). --apply 안 함.
이어갈 것: 채팅 확인 뒤 지시가 오면 `python tools/push_plan.py --channel radar_naver --plan pipeline/keyword_run/2026-12-14_radar_naver/assign_run_20261207_232832/plan_28_final.json --apply`. 확인할 것: 필립스 휴 플레이 갈래(방꾸미기/조명).
커밋 안 함(git 갈라짐). 새 파일 tools/assign_confirm_20261214.json. 상세 조각은 stage_desk1214_run/research/_detail/ (원고 끝나면 비울지 묻기).

**완료: 12/14 주 지시문 ② (데스크피커, 12/7 밤)** — 28칸 키워드·제목 후보. pipeline/keyword_run/2026-12-14_radar_naver/report.md, 요약 pipeline/stage_desk1214_run/05_report_요약.md.
이어갈 것: 채팅 검수 + MX Keys S 대표 상품 결정(일반판 단품 없음, for Mac 만) → 그 뒤 지시로 계획 파일 만들고 push_plan(지금은 안 함). 확인 필요 값 4칸(가습기·히터 소비전력, Master 4 배터리, 톨로메오 높이). 커밋 안 함(git 갈라짐), 새 파일 tools/assign_cells_20261214.json.

**완료: 12/14 주 기획 지시문 ① (데스크피커, 12/7 밤)** — 결과 pipeline/stage_desk1214_run/ 00~04.
이어갈 것: 사용자가 04_배정표_제안.md(교체 5칸) 확인 → 지시문 ②(keyword_pipeline). 장부 radar_used_products.json 은 12/7 주 반영해 다시 만듦(백업 _backup/).
주의: 이 PC git 기록이 origin 과 갈라져 있어 커밋·push·reset 안 함. radar_screen.py 에 기록에 없는 변경('함께 보면 좋은 글') 있음 — 확인 필요.

**완료(살림노트 12/14 주 보충2 run3, 12/7, PC: TK-X1E)**: must 9개(pipeline/final/must_20261214c.txt, 씨앗 seeds_20261214c.txt)가 시기 조건에 안 걸리고 모두 계획에 들어감(must 는 풀 필터를 거치지 않음). 결과 pipeline/stage_w1214_run3/ (report.md, plan_20261214.json 9편, reserve_candidates.md). 첫 계획 14 + run2 2 + run3 9 = 25편이라 목표 21 초과(4편 줄여야 함). 날짜가 12/14·12/15·12/16 에 몰림(합치면 12/14 8편). 예비 후보는 기준 통과가 4개뿐. 확정·앱 넣기·코드 수정 안 함. 이번 주 기획 호출 4번째(이상 금지).
실행: python tools/weekly_plan.py --week 2026-12-14 --seeds pipeline/final/seeds_20261214c.txt --skip pipeline/final/skip_20261214.txt --must pipeline/final/must_20261214c.txt --theme-cap 2 --out pipeline/stage_w1214_run3 --cache-from pipeline/stage_w1214_run2

**완료(살림노트 12/14 주 보충 기획 run2, 12/7, PC: TK-X1E)**: 새 영역 후보 30개 신호 측정 → 통과 2개(케이크보관·크리스마스창문장식), 새해달력은 기준은 통과했으나 탁상달력 글과 겹쳐 탈락, 예비 후보 없음. must=pipeline/final/must_20261214b.txt, 씨앗=seeds_20261214b.txt(11/30b 와 같은 더미). 결과 pipeline/stage_w1214_run2/ (signals_newarea.md, report.md, plan_20261214.json 2편, measure.py 임시). 첫 결과 stage_w1214_run 은 안 건드림. 확정·앱 넣기·코드·filter.json 수정 안 함. 합치기: edits 의 add_from_plan(source_plan=run2 계획, publish_date 지정)으로 가능(첫 계획에 같은 키워드 없음, 확인만 함). 이번 주 기획 호출 3번째(이상 금지).
실행: python tools/weekly_plan.py --week 2026-12-14 --seeds pipeline/final/seeds_20261214b.txt --skip pipeline/final/skip_20261214.txt --must pipeline/final/must_20261214b.txt --theme-cap 2 --out pipeline/stage_w1214_run2 (신호 재기: pipeline/stage_w1214_run2/measure.py, 임시 must_all_tmp.txt 로 --until shape 먼저)

**완료(원고지침 카테고리 문구 고치기, 12/7, PC: TK-X1E)**: docs/살림노트/원고지침_네이버_AB.md 의 5번·11~13번(괄호 줄 포함)·'헷갈릴 때' 줄만 사용자 문구로 교체(V5.4 그대로). C.md 는 블록 본문이 없고 AB 를 가리키기만 해서, 살림주간.md 는 이름만 나열이라 바꿀 줄이 없어 그대로. 5번 줄에 '식품 보관' 없음.

**완료(살림노트 카테고리 13개, 12/7, PC: TK-X1E)**: naver_tips 에서만 13개. main.SALIM_CATEGORIES 신설(SHOP_CATEGORIES 10개는 그대로), app._v4_channel_categories()={"naver_tips":13개} 를 v4_board.classify/build_board(channel_categories 인자), target_keyword_finder.annotate(blog_categories={"naver":13개}), 기획 자료 만들기·글 목록 내보내기에 넘김(인자를 안 넘기면 예전과 같음). tools/push_plan.py APP_CATEGORIES 13개(wordpress 는 앞 10개만), weekly_plan 안내·검증, weekly_plan_export 문제 시드 3개 추가·'카테고리 N개'. 원고지침 AB·C V5.4(옛 판 docs/archive/2026-12/N살림노트/_V5.3), 살림주간.md 도 13개. 결과: pipeline/cat13_run/비교표.md(싼세계·옛 숍 before=after 0줄 차이), 5_확인.txt. reviewer: 싼세계 새는 곳 1건 고침.
- 새 3개 설명 문구(원고지침 [블로그 카테고리 13개] 11~13번)는 사용자 메시지에 블록이 없어 이름에서 뽑은 초안 — 사용자가 확인·교체 필요. 시드·달력(shopping_calendar.json)에 새 카테고리 시드는 아직 없음. tools/make_seeds.py 문구('10개 카테고리')·topic.json·filter.json('정리수납')은 싼세계 공유라 안 고침.
실행: PY=C:/Users/taeky/AppData/Local/Python/bin/python (flask 있는 파이썬); $PY -X utf8 pipeline/cat13_run/snap.py before|after ; $PY -X utf8 pipeline/cat13_run/verify5.py

**완료(살림노트 카테고리 3개 추가 사전 조사 2차, 12/7, PC: TK-X1E)**: 조사만, 코드·데이터 수정 없음.
- 10개 이름이 글자로 있는 곳: main.py:48-53(SHOP_CATEGORIES·별칭 — app.py:675·680 이 이걸 읽어 v4 보드·기획표에 넘김, 숍 시드 뽑기 main.py:860·879), tools/push_plan.py:46(APP_CATEGORIES 복사본, weekly_plan.py:1026·1132 와 planned_category 가 씀), weekly_plan_export.py:55-70(카테고리별 문제 시드)·102(차량 관리 상한), v4_board.py:21(차량 관리 10% 경고), target_keyword_finder.py:306, shopping_calendar.json(시드마다 category 25곳+, 10개 이름만 사용), tools/filter.json:73-81·topic.json:5-14(이미 '정리수납'으로 달라 불일치), 문서 docs/살림노트/원고지침_네이버_AB.md(60·202·232·310-330)·C.md(57·106·212·235·281-282)·초안_주간흐름/살림주간.md:31, templates/target_keywords.html 예시 문구. 안 들어 있음: config.py, salim_check.py, salim-writer.md, 표지 색(살림노트 표지는 카테고리 색 안 씀. 롱텀 표지 색은 image_gen.py:2716 별도).
- 목록 밖 이름: v4_board.py:192-196 '⚠ 카테고리 목록 밖' 표시, push_plan.py:89·weekly_plan.py:1132 빈 값(카테고리 미정), main.py:704 category_of 는 시드가 달력에 없으면 None→최소 확보 대상 아님, 오류는 없음. 쓰기 쪽은 원고지침 '10개 밖 주제 안 씀'이 막음.
- 3개 넣을 때 바꿀 곳: main.py:48-51(+별칭 필요 시), push_plan.py:46, 원고지침 AB·C·살림주간 문서, shopping_calendar.json 에 새 카테고리 시드, weekly_plan_export.py 문제 시드·키워드 매핑. 선택: filter.json·topic.json 맞추기.
- 다른 채널 영향: SHOP_CATEGORIES 는 숍 공용이라 W싼세계 보드·숍 대기열에도 새 줄 3개가 생김(대기열은 새 카테고리 시드가 달력에 있어야 뽑힘). W혜택주머니(longterm_wp)는 main.py:44 CATEGORIES 별도라 결과 영향 없음(다만 v4_board.py:358 롱텀 줄도 숍 목록을 넘겨받아 집계만 함).

**완료(살림노트 규칙 문서 3개 V5.3·V2.3 교체 + 검사 도구 요약 배정 인식, 12/7, PC: TK-X1E)**: docs/살림노트 원고지침_네이버_AB·C(V5.3)·글뼈대규칙(V2.3) 교체, 옛 것은 docs/archive/2026-12/N살림노트/ 에 _V5.2·_V2.2 사본. 이름표(salim_check.py·에이전트 2개) 맞춤. salim_check.py: ⓪ '요약: K·다·3' 배정이면 도입 다음 첫 ## 를 요약 블록으로 빼고 '요약: 생략'이면 안 뺌. 11/30 주 19편 소제목 수 전후 동일, 임시 원고 2개 4·5 맞음. 결과 pipeline/salim_rules_1207b_run/report.md.
실행: python -X utf8 tools/salim_check.py --week 2026-11-30 > pipeline/salim_rules_1207b_run/check_raw.txt (임시 원고는 --file 로)

**완료(살림노트 원고 규칙 숫자 바꾸기, 12/7, PC: TK-X1E)**: tools/salim_check.py 기준표(분량 3,000~3,450·홈판 1,900~2,400, FAQ 2~3쌍, 굵게 6~9, 인용구 1~2, 소제목 A·B 4~6·C 4~7·홈판 3)·요약 이름 11개, 에이전트 2개·원고작업지시 문구 바꿈. 11/30 주 19편 검사 시험만(원고 안 고침). 결과 pipeline/salim_rules_1207_run/report.md.
남은 일: 원고지침_네이버_AB·C·글뼈대규칙.md 에 옛 숫자가 남아 있음(사용자 결정 필요). ###·체크리스트·요약 줄 수 검사는 도구에 없음.
실행: python -X utf8 tools/salim_check.py --week 2026-11-30 > pipeline/salim_rules_1207_run/check_raw.txt

**완료(살림노트 12/14 주 주간 기획 계획표, 12/7, PC: TK-X1E)**: 결과 pipeline/stage_w1214_run/report.md. 14편(목표 21, 7편 모자람, 예비 0), must 3개 모두 들어감. 확정·앱 넣기·코드 수정 안 함. 걸린 것: 크리스마스 글 2편이 목·금 발행, 아로마캔들 제목 키워드가 맨 앞 아님, 확인 어려운 숫자 제목 7편. 실행 명령: python tools/weekly_plan.py --week 2026-12-14 --seeds pipeline/final/seeds_20261214.txt --skip pipeline/final/skip_20261214.txt --must pipeline/final/must_20261214.txt --theme-cap 2 --out pipeline/stage_w1214_run

**완료(살림노트 11/30 주 통계 수집+하락 분석표, 12/7, PC: TK-X1E)**: perf_inbox/2026-11-30/ 생성(글 순위 합 762=파일 합계 일치, 조회 1 이상 100편, 글별 자료 95편 읽음·5편은 주소 없어 못 읽음, 11/30 주 발행 글 중 보일러물보충은 실제 발행 시각 못 읽음). 분석표: pipeline/salim_1214_perf_run/분석표.md ①~⑨ (만드는 코드 make_table.py). 일간 화면 합 791은 순위 파일 합 762와 다른 기준. 쇼핑커넥트 살림노트 계정(997658497773120) 확인, 클릭 19·주문 7. 주의: ①salim_learn.py 가 기본 폴더(주간기획/살림_2026-11-23/01_성적표.md)를 덮어씀, 옛 내용은 드라이브 버전 기록에서만 복구 가능, 머리글 '10/12 주~11/16 주'는 코드에 고정된 문구. 순위(API) 단계는 100회 한도로 --no-rank 로 실행. ②perf_inbox/summary_4weeks.md 는 11/30 주 반영 안 함(--all 만 만들어 기존 주 파일을 다시 쓰게 되므로 보류). 앱 데이터·원고 수정 없음.

**완료(데이터 덮어쓰기 방지 3차, 12/6, PC: TK-X1E)**: 남은 곳 마무리. app.py: 네이버·데스크피커 글 주소 자동 채우기 저장 2곳과 salim_urlfill 저장을 _save_data_guarded 로. tools/push_plan.py: 대기열·글 읽기 strict(read_data), 쓰기는 급감 거부(write_data), 되돌리기(--undo)만 force. tools/wp_import.py: 대기열·글 읽기 strict(rj_data), 대기열 쓰기 급감 검사. salim_import 는 저장을 앱 경로로 하므로 이미 보호됨(읽기도 없으면 멈춤). 일부러 안 고침: app._read_channel_data(읽기 전용 표시용, 없으면 빈 값), 데이터 아닌 파일(v4 제외목록·시드 선택·검색어)의 직접 쓰기. 사본 *.backup_before_guard_rest_20261206 (app.py, push_plan, salim_import, wp_import). push 안 함.



**완료(데이터 덮어쓰기 방지 2차, 12/6, PC: TK-X1E)**: 공용 data_guard.py 신설(읽기 재시도·오류, 급감 거부, 사본 `<파일>.prev_날짜` 최근 5개). ①tools/radar_import.py: 대기열·글 파일 없으면 빈 값 대신 멈춤, 저장은 data_guard 경유 ②tools/lt_common.read_json_strict 추가, lt_auto_input·lt_data·lt_schedule_slots 의 대기열·글 읽기를 strict 로, lt_auto_input 글 저장도 급감 검사 ③app.py: _strict_channel_queue 는 파일 없으면 오류, 대기열 직접 쓰기 2곳(주 대기열 만들기·승인 키워드 넣기)을 _save_data_guarded 로. 앞서 만든 .prev 1개 방식은 날짜별 5개로 교체. 수정 전 사본 *.backup_before_guard_extend_20261206 (app.py, radar_import, lt_common, lt_auto_input). 남은 위험: tools/push_plan.py(자체 read_json), salim_import(읽기만 안전·저장 직접), wp_import 글 파일 쓰기, app.py _read_channel_data·글 직접 쓰기(약 876·2671·2875줄)는 미보호. push 안 함.



**완료(데이터 파일 덮어쓰기 방지, 12/6, PC: TK-X1E)**: 12/6 13:19 articles_radar_naver.json 137→1편 사고 원인(드라이브 동기화 중 파일이 잠깐 안 보임 → 빈 값 {}/[] 로 읽고 저장) 대응. app.py: load_queue/load_articles 가 파일 없음도 0.5→1→2초 재시도 후 RuntimeError(allow_missing=True 인자로만 빈 값 허용, 지금 쓰는 곳 없음), load_articles 도 빈 파일이면 오류. save_queue/save_articles 는 기존 10개 이상인데 새 데이터가 절반 미만이면 저장 거부(force=True 로만 통과)하고, 저장 직전 '<파일>.prev' 사본 1개를 덮어써 둠. 시험 tests/test_load_guard.py(임시 폴더). 앱 수정 전 사본 app.py.backup_before_load_guard_20261206. 남은 위험: app.py 의 _write_json_atomic 직접 호출(약 3755·8323줄 대기열 쓰기)·tools/ 스크립트(radar_import·wp_import·lt_auto_input·salim_import)는 아직 보호 없음 — 사용자 확인 후 고칠 예정.



**완료(살림노트 12/7 히트텍 세탁 최종본 단계, 12/4)**: id 2026-12-07_d93ae793 글·이미지·최종본(18,563자)·예약일 12/9 입력까지 끝. 발행은 사용자가 버튼으로(미발행). 백업 *_before_salim_import_final_20261204_1109.json.

**완료(살림노트 12/7 히트텍 세탁 1편 추가, 12/4)**: 글 단계까지만 앱에 추가(id 2026-12-07_d93ae793, 대기열 217→218, 글 187→188, 기존 21편 그대로). 원고 pipeline/salim_drafts/2026-12-07/22_1209_2000_A_히트텍세탁.md (복사본·검사결과·사실확인메모는 pipeline/salim_1207_heattech_run/). 이미지·최종본 단계는 아직 안 함(이미지는 비용 발생, 사용자 결정 대기). 백업 *_before_heattech_20261204.json. 근거는 제조사 상품 페이지 1곳뿐.



**완료(살림노트 12/7 21편 시즌성 점검, 12/4, 조사만)**: 결과 pipeline/salim_1207_check_run/점검표.md (21편 점검·후보·맞바꿈 6쌍). 앱 데이터 수정 없음. 확실한 교체 후보는 히트텍 세탁 1건뿐, 교체 여부·원고는 사용자 결정.



**완료(살림노트 12/7 C글 광고 느낌 줄이기, 12/4, PC: TK-X1E)**: ①C글 7편(01·06·09·11·15·18·20) 도입·요약 박스의 제품명을 포지션 설명으로 교체(원고 파일+앱 글 모두) ②상품 블록 순서 별점(70%, 280px)→사진→링크, 추천 배너 삭제(salim_upload.blocks_for) ③표지 아래 필수표기 글자색 #555555(salim_upload.finalize) ④최종본 7편 다시 만듦(--stage final --force --apply, 오류 0). 앱 데이터 백업 articles_naver_tips.backup_before_ad_fix_20261204.json. 다른 주 이미 만든 글은 안 건드림(최종본을 다시 만들면 새 방식 적용). salim-writer.md 에 규칙 추가. 남은 것: 사용자가 앱 최종본 화면에서 확인.



**완료(혜택주간 2026-12-07, 12/3)**: 14편 앱 입력·이미지·최종본·예약 저장 성공(07_앱입력결과.md, 09_기획표저장.md, 글장부·시즌달력 기록됨). 갱신 수정본 2편은 갱신/ 폴더(워드프레스 반영은 사용자). 이어갈 것: 사용자가 최종본 화면에서 API 발행·색인 요청. 미결: 01·04번 경감 50% 문구, 07번 갈아타기 링크 키워드, 표지 색('자격증·국비교육' 카테고리가 표지 색 표에 없어 3편 03·08·13이 정부지원금 색으로 나옴 → 코드 수정은 별도 요청 시).



**이어갈 것(N살림노트 12/7 주, 12/2, PC: TK-X1E)**: 원고 21편 전부 완성·검사 통과(분량 4,000자 이상)·앱 글 단계 넣음. 이미지·최종본 단계까지 끝남(12/2, 21편, 오류 0). 남은 것: 앱에서 최종본·예약 시각 확인 후 사람이 발행. (이미지 단계 기록: `python -X utf8 tools/salim_import.py --week 2026-12-07 --stage images --apply`, 비용 발생이라 사용자 승인 후) → `--stage final --apply`. 사용자에게 알릴 것: 제목 숫자 근거 없음(N2 10분, N5 20분, N12 10분, N20 3가지), N21 제조사 교체주기 못 찾음, N6·N1 제품 자료 부족(4단 등), N9 안치수 재는 법 근거 없음, 근거 없는 일반 요령 문단 다수, C4 뼈대 3회 사용.



이어갈 것(N살림노트 12/7 주, 12/2, PC: TK-X1E): 원고 19편(N1·N6 보류) 앱에 글 단계만 넣음(salim_import --stage text --apply, articles_naver_tips.json 바뀜). 남은 일: ①분량 하한 미달 17편(근거 부족, 3,199~3,888자) 보완 방향 사용자 결정 ②N1(로긴 식기건조대 자료 수집 실패)·N6(제목 6단 vs 실제 3·4단) 보류 ③80자 넘는 문단 N3·N19·N20 ④이미지 단계(비용, 확인 후)·최종본 단계 ⑤주간기획/살림_20261207/기록.md. C4 3편은 형식 ① 한계로 불가피.



이어갈 것(W싼세계 12/7, 12/2 밤, PC: TK-X1E): 21편 원고를 앱에 넣음(wp_import --apply, 대기열 145→166, 글 132→153, 이미지·최종본 성공, 백업 *.backup_before_wp_import_20261202.json). 드립포트=생활가전, 족욕기=생활용품 확정. 다음: 앱 최종본 화면에서 _예약표.md 보고 예약 날짜·시각 입력, 발행은 사용자. 글자 수 하한 턱걸이 글 주의. push 안 함(origin 과 갈라짐, reset 안 함).



이어갈 것(W싼세계 12/7, 12/2 저녁, PC: TK-X1E): 21편 원고 모두 완성(wp_check 위반 0, pipeline/wp_drafts/2026-12-07). 풀리오 목마사지기는 사용자가 준 전원·강도로 _추가자료에 추가해 다시 씀(파일명 끝에 V3). 사양이 모자란 제품(제니퍼룸·보아르 제습기·라이프란스·보아르 혼요·스위스마운틴·와플메이커·포장지)은 사용자 결정으로 사양 표에 '확인 필요/표시 없음'을 두고 씀. 남은 일: 드립포트·족욕기 카테고리 확인, 글자 수 하한 턱걸이 글 주의, 앱 입력·이미지. 커밋·push 안 함, reset 안 함.



이어갈 것(W싼세계 12/7, 12/2, PC: TK-X1E): 사양 21칸은 pipeline/wp_inbox/2026-12-07/_추가자료_쿠팡필수표기_20261202.txt 로 넣고(필수 표기정보 칸) wp_inbox_build 로 research 재생성 완료(_공식사양.json 은 원래대로 복원, 잘못 넣은 것은 _공식사양.with_쿠팡_*.json). 원고 완성 14편(wp_check 위반 0, pipeline/wp_drafts/2026-12-07): 1207 S·D, 1208 C·S·D, 1209 C·D, 1210 S, 1211 C·D, 1212 S·D, 1213 C + 1213 D 족욕기(카테고리는 작가가 생활용품으로 적음, 전기 안 씀). 1211 S 포장지는 폭·길이 사양이 없어 멈춤(사용자가 크기를 주거나 크기 없이 써도 된다고 결정). 못 쓴 7편(포장지 포함, 1207 C 커피머신·1209 S 제습기·1210 C 머그컵·1210 D 보아르 혼요·1212 C 방한장갑·1213 S 와플메이커)은 제니퍼룸·보아르제습기·라이프란스·보아르혼요·스위스마운틴·와플메이커 6개가 네이버 판매글 사양뿐이라 작가가 멈춤 → 사용자가 이 제품들의 쿠팡 필수 표기정보를 주면 _추가자료 에 넣고 build → wp-writer 재요청. 1208 D 풀리오는 사양 없이 후기로 씀. 1211 D 드립포트 카테고리(주방용품 vs 생활가전) 사용자 결정 필요. 칼세트=주방용품 확정. push 안 함(origin 과 갈라짐, reset 금지).



이어갈 것(데스크피커 12/7 주, 12/1 밤, PC: TK-X1E): 원고 27편 완성(pipeline/radar_drafts/2026-12-07, radar_check 위반 0·길이 경고 11편), 12/1 밤 사용자 요청으로 27편 앱에 넣음(articles_radar_naver.json, 백업 articles_radar_naver.backup_before_radar_import_20261201_233237.json). 다음: 앱에서 최종본(캡처 사진 고르기) → 끝나면 shrink_detail --clean --go 물을 것. 발행은 사용자. 남은 1편: 12/11-2 체험글(사용자가 radar_experience/984678590697568.md 작성). 12/12-2 모니터는 이노스(쇼핑커넥트에서 내려감) → 주연테크 V27Q120MC 로 교체 완료(approved.json·links.json·대기열 제목 수정, 백업 *모니터교체_20261201, 후보 검색 candidates_run/20261201_radar_naver). 새 규칙: 값 없는 행·문장은 빼고 '표시 없음'·'확인 필요' 금지(radar_rules 5장), 13편 정리함(원본 radar_drafts/_backup_2026-12-07_표시문구). 상세 이미지 받는 코드는 저장소에 없음(대화 임시 폴더에만, 도구로 만들면 좋음). push 안 함(origin 과 갈라짐).



진행 중(W싼세계 12/7, 11/30): 제품표·브랜드·D모델명·뚝배기 예외 끝, 원고 3편(와인오프너·목마사지기·뚝배기)은 사양 없이 쓴 임시본. 사양은 네이버 판매글로 7개 제품만 _공식사양.json 에 넣음(제니퍼룸·풀리오·라이프란스·보아르M600·단미·스위스마운틴·보아르혼요), 나머지 21개는 사양 부족. 다음: 사양 보강(사용자 필수표기정보 또는 상세 이미지) 후 wp-writer 21편 요청, 앞 3편 재작성.

내일 시작(W싼세계 12/7): ① 이 PC 커밋 c8c4064 등은 origin/main 과 갈라져 push 거절됨 → 백업 가지 tk-x1e-backup-20261130 으로 올림. 시작 때 git reset origin/main 하지 말고 사용자에게 먼저 알린다. ② 사용자가 pipeline/wp_inbox/2026-12-07/_사양입력양식.txt 의 21개 제품에 필수 표기정보를 채워 줌 → _공식사양.json items 에 넣고(출처 '쿠팡 필수 표기정보', 확인일) python tools/wp_inbox_build.py --week 2026-12-07 → ③ wp-writer(opus) 21편 요청(앞 3편 와인오프너·목마사지기·뚝배기는 덮어쓰기 재작성), 별점 4.5 미만(바바·보아르M600)·뚝배기 브랜드 예외는 사용자 승인됨. ④ 칼세트 카테고리(주방용품/생활가전) 결정, 커피머신 C 글 같은 종류 비교 확인.



## 이어갈 것 (2026-11-30, PC: 설성목장): 싼세계 12/7 주 기획표 1차안 — 확정됨, 빈 제품표 생성, 사용자 제품 28개 채움 대기

- 만든 것: pipeline/wp_plan_run/20261207/기획표.md(21편·제품 28개), pipeline/wp_inbox/2026-12-07/_주간계획.txt. 검색량·추세 원본 volume_cand.json·trend_cand.json. 구글 경쟁·서치콘솔 실적은 안 봄. 앱·글 데이터·코드는 안 건드림.

- 다음: 사용자가 소재 확인(약한 칸: 세탁망·와인오프너·드립포트·칼세트) → 빈 제품표 만들어 쿠팡 제품 28개 채움 → python tools/wp_inbox_build.py --week 2026-12-07 → D 키워드를 모델명으로 → wp-writer.



## 진행 중 (2026-11-30, PC: 설성목장): 살림주간 12/7, 2단계 기획표 1차(13편) — 사용자 [확인] 대기

- 끝낸 것: 주간 수집 11/23 주(조회 1269 일치·클릭 110 일치, 데이터 해시 그대로) · 성적표 주간기획/살림_20261207/01_성적표.md · 기획 1차 pipeline/stage_w1207_run1/report.md (13편, 목표 21+예비 5라 8편·5편 부족, 원인 '같은 갈래 2편 한도').

- 쓴 것: 씨앗 pipeline/final/seeds_20261207.txt(15개) · skip_20261207.txt(11/30 것 복사) · 명령 weekly_plan --week 2026-12-07 --seeds ... --skip ... --theme-cap 2 --today 2026-11-30 --out pipeline/stage_w1207_run1. 사용량 검색광고 14·데이터랩 33·블로그 25·Claude 6회($0.38).

- 2차(run2 씨앗 seeds_20261207b.txt 5편 약함)·3차(run3, must_20261207.txt 호기심형 7개 중 4개 채택: 세탁기 고무패킹·세탁기통세척·행주삶기·욕실화, 나머지 이불빨래주기·수건냄새·샤워기호스 3개는 중복/무관으로 빠짐). run1(어그세탁 뺌 12편)+run3 9편=21편, 예비 5편은 아직 0. 어그 skip 추가(skip_20261207.txt, 이전본 backup).

- 4차 run4(theme-cap 4)에서 일정5·예비5 가져옴, 호기심형 제목 5편 직접 작성, 어그세탁·물때클리너 뺌, 도어락·손잡이·40평공기청정기·여행용샤워기 안 가져옴. 확정 완료: pipeline/final/plan_20261207.json(일정 21·예비 5, 12/7~12/13 하루 3편), categories_20261207.json 채움, edits_20261207.json.

- 완료: 사용자 승인 → 앱 대기열에 26편 넣음(승인 21·예비 5, 링크 글 C 7편: 그릇정리대·슬림신발장·수저정리함·청소솔·행거수납장·욕실화·실내슬리퍼). 백업 backup/content_queue_naver_tips.backup_before_push_plan_20261130_152235.json, 되돌리기 push_plan --undo.

- 4단계 수집 완료: pipeline/candidates_run/20261207_naver_tips (검색어 11개, 추천+다음 후보 2개씩). 멈춤: 사용자가 앱 '🧾 제품 체크'에서 제품을 고르면 5단계(issue_links 미리 보기 → --execute, collect_research, shrink_detail, salim_slots.json).

- 다음: 4단계 제품 후보(검색어 시트 → product_candidates.py, 앱 '제품 체크'에서 사용자가 고를 때까지 멈춤). 욕실화 제목은 관리 글 쪽이라 원고 때 '보관 쉬운 욕실화 고르기' 함께 다룸.



## 이어갈 것 (2026-11-30, PC: 설성목장): 12/7 주 대기열 28편 교체 + 제품 후보 28칸 완료, 사용자가 앱 🧾 제품 체크에서 [확정 저장]

- 결과: 대기열 옛 21편 뺌·새 28편 넣음(다른 주 115편 그대로, 백업 content_queue_radar_naver.backup_before_1207주교체_20261130_1330.json). 후보: pipeline/candidates_run/20261207_radar_naver/ (candidates.json 은 손으로 보정, 원본 candidates.backup_before_보정_20261130.json).

- 보정한 칸: 인터픽셀(IPQ2726→2730)·일렉싱크(받침대→S15A)·트랜지션87(106→87)·지네전구(트리세트·대여 제외)·탁상달력(벽달력 제외)·SPM 3번째 추가·밀란소파(확정 상품).

- 확인 필요: 필립스 위즈 가격 미표시(예비 헤이홈 968724470871936) · 에브리윅 타공판(붙이는 철제 vs 일반) · 헤트라스 500ml×3(5개입은 ...882) · 미니트리 미스모네 3천원 상품이 트리인지.

- 사용량: 에고라이트 페이지 49개(검색 29 + 카테고리 확인 20) · 검색광고 0 · 서브에이전트 0. 링크 발급·장부·확정 저장·git push 안 함.



## 이어갈 것 (2026-11-30, PC: 설성목장): 12/7 주 28칸 확정 + 대기열 교체 미리보기 완료, 적용은 사용자 확인 대기

- 결과: assign_run_20261130_115434/plan_28_final.json(28칸, 새 run_id kw_radar_naver_20261207_v2) · plan_28_final_check.md · 식물등 후보는 assign_run_20261130_123446/. 확정값 파일 tools/assign_confirm_20261207.json, 만드는 도구 tools/finalize_assign.py.

- 실제 사용(이번 작업): 검색광고 1회 / 블로그 0 / 에고라이트 페이지 10개 / 서브에이전트 0. push_plan --apply·--undo 실제 실행·앱 대기열·장부·링크·git push 안 함(대기열 해시 그대로).

- 미리보기: 옛 21편 제거(push_plan --channel radar_naver --undo-run-id kw_radar_naver_20261207, 발행·작성된 것 0) 후 plan_28_final.json 28편 추가. 적용하려면 같은 명령에 --apply(순서: 먼저 undo, 다음 plan_28_final.json push).

- 비어 있는 것: 12/11 식물등 제목(후보 2개는 plan_28_final.json) · 12/11 트랜지션87 제목(사용자가 글 올릴 때 pipeline/radar_experience/984678590697568.md 에 경험 추가). 확인: 굿즈랩스튜디오 CORE 350 제목은 키워드가 앞 15자를 넘음 · 필립스 위즈 가격 미표시(예비 헤이홈) · 디퓨저 구성 500ml×3 vs 5개입.



## 이어갈 것 (2026-11-30, PC: 설성목장): 12/7 ★13칸 후보 보고서 완료, 사용자 확인 대기

- 결과: pipeline/keyword_run/2026-12-07_radar_naver/assign_run_20261130_115434/ (report.md, plan_28.json 새 파일, 13칸 모두 채움. 스마트 스피커만 모델 2개).

- 실제 사용: 검색광고 15회 / 블로그 문서 수 25회 / 에고라이트 페이지 39개 / 서브에이전트 0회. push_plan·plan.json·대기열·장부·링크 발급·git push 안 함.

- 사용자에게 확인받을 것: 틀 E "트랜지션 라이트 87"이 스웨그키 트랜지션87(984678590697568)인지 · 경험 메모 필요 · 네스트 미니 병행수입 가능 여부 · 이름만 확인한 모델 10개 상품 페이지 확인.

- 다음 주 쓰기: tools/assign_cells_<날짜>.json 을 복사해 칸만 바꾸고 init → akw → search → pick → cat → (selection.json·titles.json 직접 작성) → mvol → report.



## 완료 (2026-11-30, PC: 설성목장): radar_check 항목 s 적용 범위 + 배정안 제목 4칸

- 항목 s 는 원고 폴더 이름(주 시작일)이 2026-12-07 이후일 때만 검사. 11/30 주 원고 폴더는 s 위반 0, 12/7 이름으로 복사한 시험 파일 4개 중 위반 3개 걸림(정상 1개 통과).

- 배정안_28편_20261130.md 에 '임시 제목 4칸'(12/9·12/10·12/12·12/13) 추가, research 나오면 값 확인 예정. 백업 .backup_before_임시제목4칸_20261130.md

- 원고·plan.json·대기열·장부 안 건드림, push 안 함.



## 완료 (2026-11-30, PC: 설성목장): 쉼 규칙 반영 + radar_check 검사 s 추가 + 제목 점검 (사용자 확인 대기)

- 쉼 규칙(11/30 채팅 결정): 틀 A = 같은 제품군을 지난 2주 안에 틀 A 로 썼으면 쉼 + 같은 키워드 재사용 금지 / 틀 B = 제품군 쉼 없음, 같은 제품군 주 2편까지, 모델은 장부 기준 한 번만. (옛 '4주 쉼' 폐기)

- 배정안 4차: 12/8 틀 B → 앤커 A1638, 12/10 틀 B → 카멜마운트 RT3 (백업 있음). 키보드·마우스 틀 B·E 가 4편이라 '주 2편' 기준에 걸림 → 승인 때 판단 필요.

- radar_check: 항목 s 추가(틀 B·E: 상품카드 2종류·### 제품 소제목 2개·제목 비교어). 시험 파일 pipeline/stage_check_run/20261130/. tools/radar_rules.md 는 원고지침 v4.0 으로 덮음.

- 11/30 주 원고 21편 중 틀 B 12편이 s 위반(옛 규칙 원고라 정상, 고치지 않음). 12/7 주 제목 15칸 점검 결과는 채팅 보고. plan.json·대기열·장부는 안 건드림.



## 완료(위 항목으로 대체됨, 2026-11-30): 12/7 배정안 1칸 교체 + 원고지침 v4.0 도구 반영

- 한 일: 12/8 틀 B 를 ★사무용 의자로 교체(백업 있음). 장부 확인: 11/30 주에 린백 사무용 의자(12/3 B)·의자 허리쿠션(12/5 A) 이미 씀 → 4주 쉼 위반 후보, 사용자 판단 대기.

- 멈춘 곳: docs/데스크피커-원고지침_v4.0_20261130.md · 제품군풀_V1.3 파일이 로컬에 없음 → radar_rules.md 덮어쓰기·radar_check 검사 추가(3~5번)는 파일이 들어온 뒤.

- 다음 명령: 파일 확인 후 3번(radar_check ①②③ 검사) → 4번(11/30 주 원고 검사) → 5번(12/7 제목 13칸 점검).



## 이어갈 것 (2026-11-30, PC: 설성목장): 데스크피커 12/7 주 — 새 지침(하루 4편·틀 B 단독)으로 재기획 중

- 배정안(승인 대기): pipeline/keyword_run/2026-12-07_radar_naver/배정안_28편_20261130.md (기존 21편 중 17편 재사용, ★ 새 칸 11개는 제품군만 정함). 12/12 틀 B 는 발난로 대신 소형 제습기.

- 도구 수정 끝(커밋): filter.json radar_kw 하루 4편·주 28편(A1+B3), radar_import 파일 이름 순번 1~4·틀 E, product_candidates 는 radar 일 때 대안 후보 안 만듦. 아직 안 한 것: keyword_pipeline 방꾸미기 60/40·묶음(theme_off 에 방꾸미기), radar_check '틀 B·E 상품카드 본상품만' 검사, radar_rules.md 를 원고지침 v4.0 으로 덮기(v4.0 파일이 로컬에 없음), 제품군풀.md(로컬에 없음).

- 앱 대기열에는 옛 21편이 그대로 있음(되돌리기 `python tools/push_plan.py --undo`). 새 28편 확정 뒤 다시 넣기(미리보기 먼저). 4주 쉼 위반 후보: 12/11 보조배터리 A, 12/9 SPM 키보드 A(키보드 예외?), 12/10 RT3(노트북 거치대).



## 이어갈 것 (2026-11-30, PC: 설성목장): 데스크피커 12/7 주 — 기획 승인·대기열 21편 넣음, 다음은 제품 후보

- 다음 명령: `python tools/product_candidates.py --channel radar_naver --from-queue --week 2026-12-07` (ego lite 쇼핑커넥트 로그인 필요) → 사용자가 앱 "🧾 제품 체크"에서 고를 때까지 멈춤.

- 그 뒤: radar_issue_links 미리 보기(승인 뒤 실행, 한 번에 20개) → collect_research → shrink_detail → spec-reader·review-summarizer → radar-writer(원고지침 v3.8, 길이 150%) → radar_check → radar_import 미리 보기(승인 뒤) → 최종본, 발행은 사용자.

- 제품 고를 때 확인: 타공판·연필꽂이는 모델명이 없어 정확한 상품 확인 / 스트림덱 네오는 목록에 가격 표시 없음 / 카멜마운트 RT3 는 모니터암에 다는 노트북 받침 단품(원고에 모니터암 필요를 밝힐 것, 검색 결과 2개뿐). 12/7 새 6편 사전 검색: pipeline/candidates_run/20261130_radar_naver_6종검색, _카멜RT3(탐색용, 실행 폴더 아님).

- 기획: pipeline/keyword_run/2026-12-07_radar_naver/plan.json (손으로 고침 → keyword_pipeline 다시 돌리지 말 것). 대기열 되돌리기: `python tools/push_plan.py --undo`, 백업 content_queue_radar_naver.backup_before_1207주넣기_20261130.json.

- 사용자 결정: 겹치는 나머지 15편과 키보드·마우스 5편(상한 4)은 그대로 승인. 다음 주 기획 때는 지난 2주와 제품 종류 겹침을 먼저 줄일 것.

- GitHub: 이 메모까지 push. 다른 PC 는 시작 절차(fetch → reset origin/main → status 확인)로 맞추면 됨. 아래 11/29·11/28 TK-X1E 메모의 파일 변경은 커밋 4489ece 에 들어 있음.



## 이어갈 것 (2026-11-29, PC: TK-X1E): 데스크피커 GIF·사진 자동 채우기 + 발행 시각 표시 — 코드 완료, 앱 다시 켜고 확인

- 추가(같은 날): 최종본 날짜 칸 저장이 블로그 첫 화면 주소(https://blog.naver.com/guardradar)도 받음(예약 글, 살림노트와 같은 방식). 공개 뒤 [글 주소 자동 채우기]가 글 주소로 바꿈. 데이터 저장 없이 시험 통과.

- ② 화면을 열면 빈 상품 GIF·사진 칸(랜덤, 그 칸 상품 사진만)·표지를 자동으로 채움(0원). 대상: 계획일 11/30 이후이고 발행 표시가 없는 글(config.RADAR_AUTOFILL_SINCE). 사람이 고른 것·'안 넣음'·'선택 취소'는 그대로.

- ③ 화면 맨 위 '발행 날짜·시각': 살림노트 시간표(평일 07:00·12:00·20:00, 주말 09:30·14:00·20:30, 그날 계획 순서). 고쳐 저장하면 platform_scheduled_time.naver 에 저장.

- 시험 1편(노트북거치대, 임시 사진 폴더, 시험 파일 삭제, 데이터 변화 없음) 통과. 실제 글에는 아직 안 돌림. reviewer 안 부름. 이미 만든 최종본은 다시 만들어야 반영.



## 이어갈 것 (2026-11-28, PC: TK-X1E): 싼세계 11/30 주 — 21편 모두 앱에 넣음

- 앱에 21편(이미지·최종본까지), 보류 없음. 발행 날짜·예약 칸은 비움. 예약은 pipeline/wp_drafts/2026-11-30/_예약표.md 보고 최종본 화면에서 사람이 입력(첫 글 11/30 07:49, 마지막에 넣은 2편 12/1 07:50 리스·12/4 07:37 수면양말).

- 확인할 것(보온병 400ml 모델 표시값, 그릇세트 별점, 마지막 2편 판단 사항)은 보고 아래쪽: pipeline/wp_setup_run/20261127_주간_보고.md.

- 로컬 기록이 origin/main 과 갈라져 있음: git reset·push 하지 말고 사용자에게 알린 뒤 합치기 방법 정할 것. 오푸스는 원고 작성에만(나머지 소넷).



## 이어갈 것 (2026-11-27, PC: 설성목장): 개발환경 검토 — 사용자 결정 대기

- 다음 주 시작 파일(전체 정리·원문 포함, 드라이브에만): docs/개발환경_전체정리_20261127.md

- 검토서 docs/개발환경_검토_20261127.md, 주간 흐름 초안 3개 docs/초안_주간흐름/(살림·데스크·싼세계, 아직 안 켬). 앱 코드·데이터·에이전트 설정은 안 바꿈.

- 받을 것: 세 채널 claude.ai 프로젝트 기획 지시문(살림 먼저) → [확인 필요] 칸 채우고 .claude/skills 로 옮김. 싼세계는 옮길지부터 결정.

- 결정 대기: 데스크피커 1편 Sonnet 비교 시험+/usage 측정, 품절·삭제 상품 확인 도구, 쿠팡 Open API 자격은 사용자가 확인.

- GitHub 미반영: 새 문서 4개는 드라이브에만 있음(이 PC 의 git 제외 목록에 docs/ 가 있고, 강제 추가+push 는 권한 검사에서 막힘). 이 메모의 커밋도 아직 push 안 함 → 사용자 승인 대기.



## 완료 (2026-11-27, PC: 설성목장): claude.ai 프로젝트 파일 정리

- 사용자 승인("지워") 후 삭제 38 + 교체 2(싼세계 원고지침 1.8, 혜택 글뼈대규칙 발췌). 추정 토큰: 혜택 73,562→51,573 / 싼세계 67,099→22,269 / 대시보드 293,342→12,917.

- 지우거나 바꾸기 전 사본 40개: docs/archive/2026-11/claude프로젝트_보관/ (드라이브에만, git 제외).

- docs/혜택주머니/기획지침_자동.md 를 claude.ai 11/25판에 맞춤. 워드프레스 비밀번호 변경·가비아 해지는 사용자가 했다고 확인.



## 완료 (2026-11-27, PC: 설성목장): 전 채널 토큰 줄이기

- 원인(11/08~27 이 PC 기록): 살림노트 원고 1편 약 100만(데스크피커 12만), 검사 도구 소스·다른 원고 통째 읽기·머릿속 초안, 150k 넘는 긴 대화, 상세 이미지를 일반 에이전트가 읽음.

- 적용: 새 에이전트 fact-checker(sonnet, 사실 확인 메모) → 작가는 메모만 보고 씀 / 새 도구 tools/draft_digest.py(원고 겹침 요약), tools/review_compact.py(후기 압축) / 작가 4종·후기 요약·혜택주간 스킬에 '토큰 아끼기' / CLAUDE.md 규칙 / .claude/settings.json(자동 압축 200k, 명령 출력 2만 자) / collect_research.py 는 새로 받는 큰 상품 사진을 가로 1600 JPG 로 저장.

- 아직 실제 원고로는 안 돌려 봄. 다음 살림노트 1편에서 토큰·품질을 전과 비교할 것. 설정·에이전트는 새 대화부터 적용.

- 사용자 승인 대기: 11/23 주 조사 사진 삭제(약 390~420MB, 11/29 발행 확인 뒤) / 조사 사진 다시 압축(전체 대상이면 약 170MB, 위 삭제분과 일부 겹침, 원본 덮어씀) / push(11/27 완료).

- 추가(같은 날): 사용자 요청으로 push 함. 옛 채널 지침 19개 삭제(데스크피커 v3.2~3.6·v3.7 같은 복사본, 싼세계 v1.3~1.7, docs/archive/2026-11 의 옛 채널 지침, 살림노트 작업지시 옛 백업). 남긴 최신판: 데스크피커 v3.7, 싼세계 v1.8, docs/살림노트, docs/혜택주머니. claude.ai 채널 프로젝트에 올린 파일은 사용자가 직접 지워야 함.



## 완료 (2026-11-27, PC: 설성목장): 용량 정리(5.4GB → 1.75GB) + 이미지 저장 용량 줄이기

- 지움(약 3.7GB): 11/30 주 데스크피커 상세 이미지 원본·조각, preview/ 시험 파일, 시험용 데이터 복사본, 옛 기획 시험 캐시, naver_tips_keep 의 중복 사진, 옛 데이터 백업(종류별 최신 1개 남김), __pycache__. 발행용 사진(static/generated)·상품 사진(_img)·글 데이터는 그대로.

- 남긴 상세 이미지: '캡처' 자리가 있는 11/30 주 글 13편의 상품 원본(GIF 는 지정 번호만)과 원고가 적은 조각 7개. 캡처·발행이 끝나면 `python tools/shrink_detail.py pipeline/candidates_run/20261130_radar_naver_plan --clean --go` (사용자에게 먼저 묻기).

- 설정: AI 그림 JPG 90→82, 레이더 표지·카드 92→85, 표·제품 94→88, 업로드 폴더 90→85, 600KB 넘는 사진은 칸에 고를 때 가로 1600 JPG 로. 새 도구 tools/shrink_detail.py, CLAUDE.md '이미지 용량 규칙'. 앱은 다시 켜야 적용.

- git: 이 PC 에만 커밋, push 안 함(다른 PC 의 미push 커밋 때문). 작업 전 8763d11 은 드라이브로 넘어온 다른 PC 수정분.



## 이어갈 것 (2026-11-26): W싼세계 11/30 주 기획 2차안 — 사용자 제품 고르기 대기

- 사용자 지시: 제품 하나 = 글 하나(다시 쓰지 않음), 지난주·기존 글과 소재 겹침 금지. tools/wp_rules.md v1.8 과 wp-writer.md 에 반영(docs 사본 있음). W싼세계 프로젝트의 지침 원본은 사용자가 바꿔야 함. wp_inbox_build 의 재사용 경고는 옛 기준(3편까지) 그대로.

- 만든 것: pipeline/wp_plan_run/20261130/기획표.md(21편·제품 28개), pipeline/wp_inbox/2026-11-30/_주간계획.txt·_빈양식_제품표.tsv(1차안은 _1차안/). wp_inbox_build 확인: 21줄 읽힘.

- 다음: 사용자가 제품표 채움(11/30 분 4개 먼저, 파일 이름 _제품표_수집날짜.tsv) → 7번째 칸 필수 표기정보는 _추가자료 로 옮기고 새 브랜드는 _공식사양.json → python tools/wp_inbox_build.py --week 2026-11-30 → D 7줄 키워드를 모델명으로 → wp-writer(재사용 금지 알림).

- 안 한 것: 앱 대기열·글 데이터·코드, 구글 경쟁 확인, push. git reset 하지 말 것(origin 에 안 올라간 커밋 있음).



## 이어갈 것 (2026-11-25, 지시문 ⑨ 완료): 링크 읽기 고침 + 제목 2개 + 11/30 주 21편 앱 넣기(--apply) 끝

- radar_screen.py: list_runs 가 _radar_naver_plan 폴더도 읽음(폴더 날짜 최신 우선), load_naver_links 는 상태 '실패' 건너뜀. 11/30 주 상품카드 60개 모두 링크 있음(plan links.json 과 같음), 11/23 주 38개 전후 같음. 커밋 34ae50a.

- 제목 바꿈: 1205_3 → '니케 헤드폰 거치대 원목, 회전 걸이형과 다른 점', 1206_1 → '탁상시계 추천, 표시 방식·전원 방식 기준으로 고른 3가지'(세 제품 research 에 모두 표시 방식·전원 방식 근거). 원고 3편 고침(니케·탁상시계·USB허브 1204_1 옵션 문장). plan.md 도 같이 고침, plan.json·plan_push.json 은 안 고침(옛 제목 남음).

- radar_import --apply 21편 넣음(articles_radar_naver.json 89→110, 다른 항목 변화 없음, 대기열 JSON 변화 없음). 백업: *.backup_before_radar_import_apply_20261125, *.backup_before_title2_20261125, pipeline/radar_drafts/_backup/before_title2_20261125/

- 남은 일: 앱 화면에서 21편 최종본 만들기·확인 → 사용자가 네이버 예약 발행. 링크 발급·push 는 안 함.



## 완료 (2026-11-25, 지시문 ⑧): 11/30 주 21편 독립 검수 + radar_import 미리보기

- 서브에이전트 6개로 17편 숫자 대조(값 불일치 0, 표현·근거 없는 문장 수정). radar_check 위반 0(경고 5: 사진 6장·글자 수 4편, 노르잇 1569자). 미리보기 21편 모두 대기열 짝지음.

- 앱(radar_screen.py)은 이름이 _radar_naver 로 끝나는 폴더의 links.json 만 읽음 → 20261130_radar_naver_plan 은 안 읽힘(사용자 결정 필요). 안 한 것: apply, 링크 발급, push, 커밋.



## 완료 (2026-11-25, 지시문 ⑦): 대기열 제목 3개 + 원고 4편 수정 + 원고 16편

- 대기열 제목 3개 바꿈(11/30 B6 필립스, 12/4 A5 USB 허브, 12/4 B2 노르잇). 백업: content_queue_radar_naver.backup_before_title3_20261125.json, pipeline/stage_plan1130_run/20261123/plan.backup_before_title3_20261125.md. plan.md 표 제목·글자 수도 같이 바꿈.

- 원고 21편(pipeline/radar_drafts/2026-11-30/) radar_check 위반 0·경고 0. 1201_2 데스커 받침대도 사용자 요청으로 11/25 작성(깊이 220mm 사용자 확인값).

- 사용자 확정(11/25): 데스커 받침대 깊이(앞뒤 폭) 220mm, 서랍 폭과 같고 전체 옵션 공통. 1201_2 원고는 이 값으로 작성 완료(research 파일은 안 고침).

- 안 한 것: --apply(radar_import·push_plan), 링크 발급, 블로그 글쓰기, push.



## 최신 (2026-11-25 집 PC): origin HANDOFF 합치기 — 남은 일만 (출처: docs/archive/2026-11/HANDOFF_origin_20261125.md, 1,099줄 통째로 보관)

- N살림노트 11/30 주 19편: 앱 넣기 끝(text·images·final 오류 0). 남은 일 = 사용자가 네이버에서 예약 발행. 업로드 폴더 '예약 시각'은 원고 파일 이름에만 있음(origin 최신 커밋에 예약 시각 표 있음).

- 최종본 경고 1건: 02 눈삽 별점 상자(평점 5.04). RSS 로 주소가 채워진 다른 글 1건(2026-11-23_abbf7757 원목 서랍장).

- 실제 넣기 명령·백업 위치는 보관 파일 맨 위 두 항목 참고. 그 외 origin 기록은 모두 끝난 일이고 HANDOFF_old.md 에도 있음.



## 진행 중 (2026-11-25 집 PC, 지시문 ⑥): git 정리 — reset origin/main(mixed) 직전 기록

- 로컬 main 에서 빠지는 커밋(origin 에 없음): cb1d49e 원고지침 v3.7 원본 그대로 덮어쓰기 / fde4202 토큰 줄이기: radar-writer 읽을 범위 한정, spec-reader 신설 / 88e9fa9 토큰 줄이기: 원고지침 v3.7, HANDOFF 최신 3개만 / 14c4d78 작업 전 정리 커밋: 미커밋 수정 일괄 (모두 [PC: TK-X1E])

- 로컬 최근 8: cb1d49e fde4202 88e9fa9 14c4d78 762c449 d07d774 3addef2 3873049

- origin 최근 8: 5c92a85 303c792 bcfe45b 28cb99d 27a89aa 479d4af 46d597a a8c444e (N살림노트 19편 앱 넣기 등)

- 다음: git reset origin/main → status·diff 확인 → 문제 없으면 add -A, 커밋, push.



## 완료 (2026-11-25 TK-X1E): 토큰 줄이기

- 원고지침 v3.7(기록·중복 삭제, radar_check 4편 전후 같음), CLAUDE.md·에이전트 정의 축소, 사양·요약 sonnet(spec-reader 신설). 결과·전후 표: pipeline/stage_token_run/20261125/report.md

- HANDOFF 옛 기록은 docs/archive/2026-11/HANDOFF_old.md 로 옮김(N살림노트 salim_import 실제 넣기 명령 포함).

- 안 한 것: 원고·research·앱 데이터 수정, apply, 링크 발급, 서브에이전트 호출.



## 진행 중 (2026-11-25): 지시문 ④ 사양 읽기 + 원고 (기록 갱신)

- 완료: 사양 읽기 14개(11/30·12/1 상품 + 채팅 5개) + 12/2 일부. 원고 4편 radar_check 위반 0(1130_1, 1130_3, 1201_1, 1201_3, pipeline/radar_drafts/2026-11-30/).

- 보류: 1130_2 필립스(상세 이미지엔 '오픈형' 없고 스펙 표는 밀폐형 → 제목 변경 필요), 1201_2 데스커 받침대(깊이 못 찾음, 590mm 옵션 치수 없음).

- 완료 (2026-11-25 집 PC, 지시문 ⑤): 남은 5개 사양 읽기 끝 → 48개 모두 '사양 (상세 이미지 확인, 11/25)' 단락 있음. 새로 읽은 5개: 805516356620971, 805557444813385, 808766946916292(조각이 너무 작아 숫자 못 읽음·옵션마다 제품 다름), 882709459477952, 917791240257696.

- 이 날 git 은 reset·commit·push 모두 안 함(회사 PC 커밋 3개가 이 PC에 없고 origin 과 갈라져 있음 — 정리는 따로). research/·_detail 은 커밋 안 함.



## 완료 (2026-11-25): 11/30 주 데스크피커 상세 이미지·글자·옵션 받기 48개 (지시문 ③)

- 위치: pipeline/candidates_run/20261130_radar_naver_plan/research/_detail/<상품id>/ (NN.확장자, detail_text.txt, options.txt, list.json). 데스커 공식 페이지분은 996928541510400/official/. 808731499075232 는 판매대기라 제외.

- 안 한 것: research/*.md·대기열·앱 데이터 수정, 이미지 내용 읽기, apply, push, 링크 발급. 옵션 파일의 배송지 줄은 지움.



