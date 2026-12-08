# 같은 업무 보고 재실습과 기업 발표자료 비교

## 문제 정의

같은 공용 문서 최신본 표시 보고를 최신 공개 스킬 85056ca로 다시 제작했다. 새 제작자는 이전 결과물을 보지 않았고, 동일 업무 원자료와 공개 스킬로 첫 PPTX와 PNG를 만들었다. 검토자는 결과물을 편집하지 않았다.

저장소의 기업 가이드는 12개다. 추가 비교 대상으로 NVIDIA, Netflix, Spotify를 선정해 15개사를 조사했다. 12개사의 대표 슬라이드는 이미지로 직접 확인했고 3개사는 자료의 존재만 확인했다. UI 가이드와 실제 발표자료의 검증 범위를 구분했다.

## 문제 해결

[이전 PPTX](examples/document-version/report.pptx) / [이번 첫 PPTX](examples/document-version-retrial/report.pptx) / [나란히 미리보기](examples/document-version-retrial/comparison.png)

| 항목 | 이전 | 이번 | 판정 |
| --- | --- | --- | --- |
| 2장 | 갱신일과 역할을 표시한다고 설명 | 링크, 갱신일, 관리 역할을 가상 UI 안에 배치 | 요구 달성 |
| 3장 | 두 비교 조건과 공통 확인에 순번 부여 | 두 경로를 좌우 배치, 공통 기록은 아래에 표시 | 요구 달성 |
| 화면 글자 수 | 102 / 132 / 101 / 112 | 104 / 104 / 118 / 118 | 합계 447에서 444, 감소가 작음 |
| 제목과 본문 | 첫 장 승인 요청 중복 | 첫 장 기능 설명과 아래 요약이 다른 장과 겹침 | 추가 편집 필요 |
| 글꼴과 크기 | Pretendard, 제목 36pt | Pretendard, 제목 38pt, 본문 22pt 이상 | 기본 가독성 충족 |

글자 수는 공백을 제외하고 슬라이드의 텍스트 상자와 표를 합산했다. 제목, 출처, 쪽수도 포함하며 발표자 노트는 제외했다.

## 직접 본 기업 발표자료

2026년 12월 8일 조사했다. 쪽수는 PDF 또는 PPTX 첫 장을 1로 셌다. 현대오토에버는 제3자 보관 사본으로 확인했으며 나머지는 기업 공식 도메인 또는 공식 배포 서버에서 열었다. 대표 쪽에서 관찰한 범위만 기록한다.

| 기업 | 자료와 날짜 | 직접 본 쪽 | 보이는 구조 | 이 보고에 적용할 점 |
| --- | --- | --- | --- | --- |
| 토스 | [SLASH22, 애플 한 주가 고객에게 전달되기까지](https://static.toss.im/assets/homepage/slash22/pt-session/SLASH22_이승천님.pdf), 2022 | 4, 12 | 시스템 관계도가 화면 대부분을 차지한다. 문제 전환 장은 짧은 문장 하나다. | 지금 파일과 원본을 연결하는 관계를 큰 도식으로 보여준다. |
| Apple | [WWDC16 Session 416](https://devstreaming-cdn.apple.com/videos/wwdc/2016/416k7f0xkmz28rvlvwb/416/416_understanding_swift_performance.pdf?dl=1), 2016 | 9, 17 | 단일 문장 장과 비교 축 세 개를 크게 배치한 장이 교대로 나온다. | 결론 장의 설명을 덜고 근거 장에는 비교 화면을 크게 둔다. |
| 삼성전자 | [3Q26 Earnings Conference Call](https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2026_3Q_conference_eng.pdf), 2026-10-29 | 4, 7 | 결과와 전망을 위치로 구분하고 그래프와 사진을 결합한다. 본문 밀도는 높다. | 결과와 다음 판단의 위치만 참고하고 짧은 발표에서는 세부 목록을 줄인다. |
| 현대오토에버 | [2025년 연간 경영실적, 공개 사본](https://file.alphasquare.co.kr/media/pdfs/company-ir/20260202현대오토에버_2025년_연간_경영실적_발표.pdf), 2026-02-02 사본 파일명 | 4, 6 | 현재 기간의 열과 변화율을 강조한다. 표 옆 설명은 밀도가 높다. | 이번에 판단할 열을 강조하고 표의 모든 행을 본문에서 다시 설명하지 않는다. |
| Salesforce | [Q3 FY27 Quarterly Investor Deck](https://s205.q4cdn.com/626266368/files/content_files/Q3-FY27-Quarterly-Investor-Deck.pdf), 2026-12-02 | 5, 6 | 대표 수치가 주변 지표보다 훨씬 크고 다른 장에는 증거가 격자로 정리된다. | 결론, 근거와 부가 정보의 면적을 다르게 배정한다. |
| IBM | [3Q 2025 Earnings](https://www.ibm.com/downloads/documents/us-en/1443d5dda6cf4177), 2025-10-22 | 4, 6 | 짧은 설명은 왼쪽, 대표 수치와 그래프는 오른쪽에 모인다. | 설명보다 근거가 먼저 읽히도록 영역을 배정한다. |
| Microsoft | [FY25 Q4 Earnings Call Slides](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/SlidesFY25q4), 2025-07-30 | 3, 5 | 큰 제목, 소제목, 비교표로 위계를 만든다. 표 밑 목록까지 있어 정보량이 많다. | 위계는 참고하되 동일한 값을 표와 목록으로 반복하지 않는다. |
| Alphabet / Google | [Q1 2025 Earnings Slides](https://s206.q4cdn.com/479360582/files/doc_financials/2025/q1/2025q1-alphabet-earnings-slides.pdf), 2025-04-24 | 4, 7 | 나란한 그래프에 값과 증감률을 직접 붙이고 문장 목록은 덜어낸다. | 같은 척도의 비교 근거를 크게 보여준다. 일부 비영점 축은 따라 하지 않는다. |
| Adobe | [Investor Meeting, Summit 2025](https://www.adobe.com/cc-shared/assets/investor-relations/pdfs/21305202/atrg43rwge.pdf), 2025-03-18 | 20, 100 | 대표 숫자, 도넛과 짧은 요약의 크기 차이가 분명하다. | 요약 설명과 실제 근거가 같은 크기로 경쟁하지 않게 한다. |
| Atlassian | [Investor Forum 26](https://investors.atlassian.com/files/doc_downloads/2026/05/FY26-TEAM-Investor-Forum.pdf), 2026-05-06 | 4, 5, 7 | 큰 수치 상자, 화면을 채우는 관계도, 큰 면적 그래프를 각각 쓴다. | 두 줄 제목의 길이만 줄이기보다 판단 근거를 가장 크게 만든다. |
| NVIDIA | [Investor Presentation Q4 FY24](https://s201.q4cdn.com/141608511/files/doc_financials/2024/q4/NVDA-F4Q24-Quarterly-Presentation-FINAL.pdf), 2024-02-26 | 7 | 왼쪽 그래프의 최신 막대에만 강조색을 쓰고 오른쪽에 해설한다. 해설량은 많다. | 차이 한 곳에 시선을 모으고 부연은 원고로 이동한다. |
| Spotify | [Q4 2022 Update](https://s29.q4cdn.com/175625835/files/doc_financials/2022/q4/Shareholder-Deck-Q4-2022-FINAL.pdf), 2023-01-31 | 4, 5 | 실제값과 전망, 판정을 한 행에 정렬한다. 별도 설명 장은 빽빽하다. | 조건과 결정을 같은 행에 두어 문장 설명을 줄인다. |

### 시각 확인을 마치지 못한 세 곳

| 기업 | 발견한 자료 | 남은 제한 |
| --- | --- | --- |
| Shopify | [Investor Overview Q4 2024](https://s27.q4cdn.com/572064924/files/doc_financials/2024/q4/Investor-Overview-Deck-Q4-2024.pdf) | 검색 색인은 발견했으나 공식 파일 접근이 403/404로 실패했다. 슬라이드 디자인 비교에서 제외했다. |
| GitHub | [Universe 2024 Opening Keynote](https://www.youtube.com/watch?v=dSf8QOjazrQ), 2024-10-29 | 공식 채널과 발표 날짜만 확인했다. 실제 영상의 슬라이드 화면은 미확인이다. |
| Netflix | [Culture 원본 발표](https://www.slideshare.net/slideshow/culture-1798664/1798664), 2009-08 | Netflix 공식 뉴스가 연결한 원본이다. 실제 슬라이드 이미지 관찰은 완료하지 못했다. [공식 연결 근거](https://about.netflix.com/en/news/sharing-our-latest-culture-memo) |

## 결과 검토

### 디자인 페르소나의 판정

발표자료 아트디렉터 역할의 별도 에이전트가 이전과 이번의 각 장 이미지를 확인했다. 판정은 부분 개선이다.

- 첫 장은 기능 설명을 다음 가상 화면에서 다시 보여주고, 정확한 원본을 찾는다는 목적을 세 번째 장에서 반복한다. 승인할 범위 한 문장만 남길 여지가 크다.
- 두 번째 장은 요청한 가상 화면이 생겼다. 이전에 있던 두 개의 비슷한 파일명 사례가 사라져 문제를 직관적으로 보여주는 근거는 약해졌다.
- 세 번째 장은 좌우 비교가 됐다. 담당자, 시행일, 참여자 미정 항목이 추가돼 글자가 늘었다. 이 세부사항은 노트에 옮길 수 있다.
- 네 번째 장은 조건과 결정 표가 의미를 전달한다. 시험 전이므로 머리글 ‘확인한 조건’은 ‘판정 조건’으로 고쳐야 한다. 확대, 재시험, 보류를 제목과 표에서 반복하고 마지막에 승인 범위를 다시 적어 글이 늘었다.

### 기업 자료와 비교해 부족한 점

가장 큰 차이는 화면에서 근거가 차지하는 면적과 중요도다. 현재 보고는 결론, 설명, 요약을 차례로 읽게 한다. 토스의 큰 관계도, Apple의 단일 메시지, Alphabet의 비교그래프처럼 한 장의 중심 근거를 더 크게 만들 수 있다.

색과 카드, 두 줄 제목만 바꾸는 것으로는 글자량 문제가 해결되지 않는다. 실제 기업 발표에도 흰 배경과 두 줄 제목, 카드가 있다. 각 장에서 무엇을 반드시 보아야 하는지 정하고 나머지 설명을 원고로 옮겨야 한다.

**사용 제한**  이번 자료는 가상 제안이다. 효과 수치나 사용자 관찰이 없으며 공식 기업 발표의 성과 숫자를 옮겨 넣을 수 없다. 이번 발표는 원고 길이와 읽기 속도 가정으로 약 3분을 계획했다. 사람의 실제 낭독과 청중 이해도는 미검증이다.

**앞으로 추진**  먼저 1장과 4장의 중복 문장을 줄이고, 2장에는 실제 혼선을 설명하는 가상 파일명과 원본 화면을 함께 크게 배치한다. 3장에는 비교 과제와 공통 기록만 남긴다. 같은 내용의 원고와 화면을 대조해 중요한 조건을 잃지 않았는지 확인한 뒤 청중이 판단을 말할 수 있는지 시험한다.
