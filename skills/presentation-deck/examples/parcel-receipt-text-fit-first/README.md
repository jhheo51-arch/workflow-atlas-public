# 택배 수령 확인, 글자 높이 검증 첫 제출본

[첫 PPTX 다운로드](report.pptx?raw=1) / [전체 미리보기](preview.png) / [글자 영역 기준과 검사 도구](../../references/text-fit.md) / [디자인 기준](../../design-guide.md)

## 문제 정의

이전 사내 택배 보고는 화면에 글자가 보였지만 여러 텍스트 상자의 높이가 실제 글자보다 작았다. 큰 글자와 상자 내부 여백을 유지하면서 모든 텍스트를 검사하고, 업무를 실제로 이동해도 역할명, 라벨과 연결선이 유지되는 첫 제출본을 확인한다.

운영 책임자에게 한 층의 택배 수령 확인 시험을 요청하는 가상 3분 보고다. 실제 회사 정책, 개인정보, 관찰 수치나 운영 성과는 없다.

## 문제 해결

이전 대화가 없는 새 에이전트에게 [6803440의 공개 과제 링크](https://github.com/jhheo51-arch/workflow-atlas-public/blob/6803440ec0719427e6080a53075831d18baedf8d/skills/presentation-deck/practice/parcel-receipt/BRIEF.md) 하나를 자료로 전달했다. 같은 커밋의 스킬, 공통 디자인, Atlassian 가이드, 연결선과 글자 영역 검사 지침을 읽고 제작했다. 기존 로컬 발표물과 개인 메모리는 제공하지 않았다.

**검토자가 고치지 않은 첫 제출본이다.** 제작자는 제출 전에 실제 드래그에서 복귀선이 라벨에 닿는 문제를 찾아 초기 배치를 수정하고 다시 시험했다. 제작자의 내부 초안 수정은 있었으며, 첫 생성 후보가 무수정으로 통과했다는 뜻은 아니다. 첫 제출 이후 검토자는 파일을 읽고 별도 검사 기록만 만들었다.

![첫 제출본 네 장](preview.png)

[1장](slides/1.png), [2장](slides/2.png), [3장](slides/3.png), [4장](slides/4.png)을 개별로 볼 수 있다. PPTX와 미리보기의 제출 원본 해시는 [해시 명세](submission-hashes.json)에 있다.

## 결과 검토

### 글자 영역과 상자 높이

검토자가 Windows PowerPoint 16.0으로 첫 제출본을 다시 열고 공개 검사 도구를 실행했다. **검사 39개, 실패 0개, 미검증 0개**다. 제목과 본문, 출처, 그룹 안 역할명과 라벨, 표 셀을 포함한다. 표 셀은 내부 공간 대비 글자 높이와 폭을 수치로 검사하고 끝 위치는 이미지로 확인한다. 전체 네 장에서 글자 잘림과 겹침, 표 마지막 행 및 출처를 확인했다.

| 검사 | 이전 첫 제출본 | 이번 첫 제출본 |
| --- | --- | --- |
| 검사한 텍스트 영역 | 45개 | 39개 |
| 높이 등 검사 실패 | 28개 | 0개 |
| 두 줄 표지 제목의 글자 높이 | 약 95.68pt | 약 95.68pt |
| 해당 제목의 내부 높이 | 약 21.81pt | 120pt |
| 구성 | 5장 | 4장 |

두 파일의 문구와 장 구성이 달라 개체별 일대일 수정 비교는 아니다. 이전 파일은 실패 사례로 보존했다. [이전 PPTX](previous/report.pptx?raw=1), [이전 미리보기](previous/preview.png), [이전 검사](previous/text-fit.json), [이번 검사](text-fit.json)를 대조할 수 있다. 허용 오차 0.5pt는 반올림 차이용이며 부족한 줄 높이를 허용하는 값이 아니다.

Pretendard, 제목 36pt, 본문과 표 22pt 이상, 역할 및 보조 라벨 20pt, 출처 12pt를 확인했다. 글자를 줄이는 자동 맞춤은 사용하지 않았다. 표 1개, 발표자 노트 4장, 그림자와 매크로 프로젝트 0개다. [파일 구조 검사](structure.json)는 수치 검사와 시각 검토를 대신하지 않는다.

### 실제 마우스 드래그와 복귀선

새 에이전트가 `@oai/sky`의 클릭과 드래그로 PowerPoint 업무를 이동하고 각 사본을 저장한 뒤 다시 열었다. 편집 창은 1200×720px, 슬라이드 배율은 65%였다. 검토자는 다섯 재열기 이미지와 저장 파일의 좌표 및 연결 정보를 별도로 대조했다. 좌표 대입으로 마우스 시험을 대신하지 않았다. 검토자가 선이나 라벨을 보정한 사본도 아니다.

단위는 pt이며 오른쪽과 아래쪽이 양수다. 각 시험은 원래 배치의 별도 사본이다. B 추가 시험은 복귀선 양 끝을 더 가깝게 하는 방향이다.

| 업무 | 실제 x / y 이동 | 동반 이동과 연결 | 증거 |
| --- | --- | --- | --- |
| A, 도착 등록 | +18 / -9.50 | 역할명과 도착 기록 동반 이동, 연결 유지 | [PNG](tests/mouse-A.png), [PPTX](tests/mouse-A.pptx?raw=1), [좌표](tests/motion-A.json) |
| B, 수령 확인 | +14 / 0 | 역할명과 두 소속 라벨 동반 이동, 연결 유지 | [PNG](tests/mouse-B.png), [PPTX](tests/mouse-B.pptx?raw=1), [좌표](tests/motion-B.json) |
| C, 기록 종료 | +18.46 / +13.85 | 같은 본체 안의 역할명 이동, 별도 소속 라벨 없음 | [PNG](tests/mouse-C.png), [PPTX](tests/mouse-C.pptx?raw=1), [좌표](tests/motion-C.json) |
| D, 정보 보완 | -18 / +5 | 역할명과 보완 후 재확인 동반 이동, 연결 유지 | [PNG](tests/mouse-D.png), [PPTX](tests/mouse-D.pptx?raw=1), [좌표](tests/motion-D.json) |
| B, 추가 근접 이동 | +25 / -18 | 역할명과 소속 라벨 동반 이동, 연결 유지 | [UI](ui/mouse-B-close.png), [PNG](tests/mouse-B-close.png), [PPTX](tests/mouse-B-close.pptx?raw=1), [좌표](tests/motion-B-close.json) |

다섯 사본에서 선택하지 않은 업무는 움직이지 않았고 개체의 크기와 글자는 바뀌지 않았다. 네 연결선의 실제 연결 대상과 접점도 유지됐다. 복귀선은 양 끝이 연결된 기본 꺾인 연결선 하나이며 일반 경로와 다른 면으로 진입한다. 원본과 다섯 이동 이미지에서 선분 공유, 경로 교차, 관계없는 본체 관통, 글자 가림이 보이지 않았다.

라벨은 소속 업무를 따르며 선 중앙을 자동 추적하지 않는다. C 이동에서 본인 수령은 B에 남고, D 이동에서 미수령도 B에 남는다. `ui/`는 실제 조작 화면이고 `tests/`의 PNG는 저장 후 재열어 내보낸 이미지다.

| A 이동 | B 이동 |
| --- | --- |
| [![A](tests/mouse-A.png)](tests/mouse-A.png) | [![B](tests/mouse-B.png)](tests/mouse-B.png) |
| C 이동 | D 이동 |
| [![C](tests/mouse-C.png)](tests/mouse-C.png) | [![D](tests/mouse-D.png)](tests/mouse-D.png) |

### 다시 검사하는 방법

Windows PowerPoint와 PowerShell에서 이 예시 폴더를 기준으로 다음을 실행한다. 검사 파일은 PPTX를 수정하지 않는다. 표 셀의 위치와 전체 화면은 이미지에서도 확인한다.

```powershell
pwsh -File ../../scripts/check-text-fit.ps1 -Pptx report.pptx -ReportPath text-fit-recheck.json
python checks/compare-motion.py report.pptx tests/mouse-A.pptx 3 A-work-arrival motion-A-recheck.json
```

두 번째 명령은 Python 표준 라이브러리만 사용하며 마우스를 재조작하거나 시각적 겹침을 판정하지 않는다. B는 `B-work-confirm`, C는 `C-work-close`, D는 `D-work-supplement`를 지정한다.

### 사용 제한

검증은 기록한 개별 이동과 Windows PowerPoint 환경에 한정한다. 모든 큰 재배치와 문구 변경, 그룹 해제, 다른 편집기 및 발표 PC의 서체 대체는 미검증이다. 모든 구간의 최소 픽셀 간격을 검토자가 정밀 측정한 것은 아니다. 발표 시간은 원고 851 한글 음절을 분당 320음절로 읽는다는 제작 가정과 전환 여유 20초를 합친 179.6초 추정이다. 실제 낭독과 청중 효과, 업무 성과를 검증하지 않았다.

### 앞으로 추진

문구나 글꼴, 상자 크기를 바꾸면 저장 후 전체 글자 영역 검사를 다시 하고 모든 장을 렌더링한다. 업무 그룹 경계가 바뀌면 복귀선 양 끝을 포함한 실제 이동과 재열기를 반복한다. 실제 시험 전에는 담당자, 기간과 비교 기준을 확정하고 보류 조건을 우선 적용한다.

| 위치 | 역할 | 최신 여부 | 커밋과 푸시 |
| --- | --- | --- | --- |
| report.pptx와 preview.png | 검토자가 수정하지 않은 첫 제출 공개본 | 이번 제출본 | main에 함께 반영 |
| previous/ | 높이 부족이 있었던 이전 첫 제출본 | 비교용 보존본 | main에 함께 반영 |
| tests/, ui/, checks/ | 이동 사본과 검증 근거 | 이번 검사 | main에 함께 반영 |
| 저장소 밖 제작 및 검토 폴더 | 원본 보관과 내부 후보 | 중간본 포함 | 직접 푸시하지 않음 |
