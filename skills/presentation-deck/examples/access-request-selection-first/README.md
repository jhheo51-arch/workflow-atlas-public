# 출입 신청 안내, 선택 여백 검증 첫 제출본

[첫 PPTX 다운로드](report.pptx?raw=1) / [전체 미리보기](preview.png) / [선택 여백 기준](../../references/selection-clearance.md) / [공통 디자인 기준](../../design-guide.md)

## 문제 정의

제목 글자가 업무 도형을 가리지 않아도 제목 상자와 업무 선택 경계가 맞닿으면 다른 개체가 선택될 수 있다. 큰 글자와 여백을 유지하면서 네 업무를 실제 마우스로 각각 선택하고 이동할 수 있는지 검증한다.

일반 사무공간의 신규 출입 신청 안내를 한 팀에서 제한적으로 시험하자는 가상 3분 보고다. 실제 회사 정책, 신청 기록과 운영 성과는 없으며 개인정보나 실제 권한을 사용하지 않았다. 긴급 출입과 특수 보안구역은 제외한다.

## 문제 해결

이전 대화를 모르는 새 에이전트에게 [a6be6b1 고정 커밋의 공개 과제](https://github.com/jhheo51-arch/workflow-atlas-public/blob/a6be6b14e66cf674258bf85cfae6867f4c7f26ab/skills/presentation-deck/practice/access-request/BRIEF.md)만 자료로 전달했다. 같은 커밋의 스킬, 공통 디자인, Atlassian 가이드, 글자 높이, 선택 경계와 연결선 기준을 읽고 제작했다. 기존 로컬 발표물과 개인 메모리는 제공하지 않았다. 저장 공간 부족으로 중단됐다가 공간 확보 후 같은 작업을 재개했다.

**검토자가 PPTX와 미리보기를 수정하지 않은 첫 제출본이다.** 제작자는 제출 전 후보를 수정하고 자체 검수했다. 전체 7회 시험을 마친 v4 뒤에 라벨 위치를 더 다듬은 v5를 만들었지만, v5 시험 중 컴퓨터 제어가 중단됐다. 사용자가 전체 검증이 끝난 v4 전달을 선택해 이 파일을 첫 제출본으로 고정했다. v5의 미완료 시험을 v4 통과에 합산하지 않는다. 첫 생성 후보가 무수정으로 통과했다는 뜻도 아니다.

![첫 제출본 네 장](preview.png)

[1장](slides/1.png), [2장](slides/2.png), [3장](slides/3.png), [4장](slides/4.png)을 개별로 볼 수 있다. 공개 사본과 제작자 제출본의 바이트를 대조했으며 [원본 해시](submission-hashes.json)를 보존했다.

## 결과 검토

### 글자 높이와 선택 여백

제작자가 Windows PowerPoint 16.0에서 저장 후 다시 열어 글자 영역 32개를 검사했다. **실패 0개, 미검증 0개**다. 검토자는 [저장된 측정값](text-fit.json)의 원본 해시와 첫 PPTX가 같음을 확인하고 32개의 글자 높이 및 폭을 다시 대조했다. 검토자가 PowerPoint 측정을 새로 실행한 것은 아니다. 표 셀은 내부 공간 대비 크기를 수치로 검사하고 위치는 이미지로 확인한다.

최종 제목 상자와 네 업무의 전체 경계로 초기 10개 쌍, 이동 후 사본별 10개 쌍을 별도로 계산했다. 모두 기준을 충족했다. 단위는 pt이며 이 파일은 960×540pt다.

| 검사 항목 | 제작 기준 | 첫 제출본 |
| --- | --- | --- |
| 제목 상자와 가장 가까운 업무 | 30pt 이상 | 48pt |
| 서로 다른 업무의 전체 선택 경계 | 24pt 이상 | 최소 42pt |
| 글자 영역과 내부 공간 | 글자와 내부 여백 수용 | 32개 통과 |
| 전체 및 이동 후 렌더 이미지 | 글자 잘림, 경로 겹침과 가림 확인 | 원본 4장과 이동 7장 확인 |

[초기 경계 좌표와 계산](selection-gap.json), [전체 개체 목록](baseline.json), [파일 구조 검사](structure.json)를 제공한다. 역할명이 같은 본체 안에 들어 있는 A와 C는 단일 도형이고 B와 D는 소속 라벨을 포함한 그룹이다. 단일 도형도 독립된 업무 선택 단위로 검사했다. 배경 면이나 그룹 자식을 별도 업무로 세지 않았다.

Pretendard, 제목 36pt, 본문과 표 22pt 이상, 보조 라벨 20pt, 출처 12pt를 확인했다. 마지막 장의 한계 표시도 20pt다. 표 1개, 발표자 노트 4장, 그림자와 매크로 프로젝트 0개다. 글자를 줄이는 자동 맞춤을 사용하지 않았다.

### 실제 마우스 드래그

새 에이전트가 실제 포인터 입력으로 선택하고 끌어 놓은 뒤 각각 저장하고 다시 열었다. 검토자는 저장 파일의 좌표와 연결 정보를 독립 코드로 다시 비교하고 모든 이동 후 이미지를 열었다. 검토자가 마우스를 재조작하거나 선과 라벨을 따로 보정하지 않았다.

실제 입력은 `@oai/sky`, PowerPoint 배율은 75%, 선택 화면은 1536×823px였다. [입력 위치와 시험별 집계](mouse-inputs.json)에 창 기준 픽셀의 클릭 및 드래그 시작과 끝, 선택한 개체, 오선택과 재시도 횟수를 남겼다. C의 제목 쪽 경계 시험은 본체 위쪽 경계에서 시작했다. 정렬 맞춤 때문에 입력 픽셀과 저장된 pt 이동량은 다를 수 있다.

**최종 v4의 7회 시험에서 내부 글자 오선택, 다른 업무나 제목의 오이동, 무이동 및 재시도는 관찰되지 않았다.** 아래 이동량은 저장된 실제 값이다. 오른쪽과 아래쪽이 양수이며 단위는 pt다. 각 시험은 원래 배치의 별도 사본이다.

| 시험 | 실제 x / y 이동 | 선택 화면 | 저장 후 결과와 독립 비교 |
| --- | --- | --- | --- |
| A 신청 작성 | +18.4 / -12 | [UI](ui/mouse-A-selected.png) | [PNG](tests/mouse-A.png), [PPTX](tests/mouse-A.pptx?raw=1), [좌표](tests/motion-A.json) |
| B 조건 확인 | -18.4 / -8.5 | [UI](ui/mouse-B-selected.png) | [PNG](tests/mouse-B.png), [PPTX](tests/mouse-B.pptx?raw=1), [좌표](tests/motion-B.json) |
| C 권한 설정 | +16 / -15 | [UI](ui/mouse-C-selected.png) | [PNG](tests/mouse-C.png), [PPTX](tests/mouse-C.pptx?raw=1), [좌표](tests/motion-C.json) |
| D 내용 보완 | +18.4 / +12.8 | [UI](ui/mouse-D-selected.png) | [PNG](tests/mouse-D.png), [PPTX](tests/mouse-D.pptx?raw=1), [좌표](tests/motion-D.json) |
| C의 제목 쪽 경계 | -12 / -15 | [UI](ui/mouse-C-title-edge-selected.png) | [PNG](tests/mouse-C-title-edge.png), [PPTX](tests/mouse-C-title-edge.pptx?raw=1), [좌표](tests/motion-C-title-edge.json) |
| B를 D에 가깝게 | +24 / +12 | [UI](ui/mouse-B-near-selected.png) | [PNG](tests/mouse-B-near.png), [PPTX](tests/mouse-B-near.pptx?raw=1), [좌표](tests/motion-B-near.json) |
| D를 B에 가깝게 | -24 / +12.8 | [UI](ui/mouse-D-near-selected.png) | [PNG](tests/mouse-D-near.png), [PPTX](tests/mouse-D-near.pptx?raw=1), [좌표](tests/motion-D-near.json) |

역할명은 각 본체 안에 있다. ‘통과’와 ‘보완 필요’는 B, ‘보완 제출’은 D에 속한다. 본체와 역할명 및 소속 라벨은 같은 이동량으로 따라왔고 제목 및 다른 업무의 좌표, 크기와 문구는 바뀌지 않았다. 네 기본 연결선의 연결 대상과 접점도 보존됐다. 라벨은 소속 업무를 따르며 선 중앙을 자동 추적하지 않는다.

복귀선은 D 아래쪽에서 B 아래쪽으로 연결된 한 개의 기본 꺾인 연결선이다. 일반 경로와 다른 면으로 들어오며, 원본과 7개 이동 이미지에서 선분 공유, 경로 교차, 관계없는 본체 관통 및 글자 가림을 관찰하지 않았다. 제작자의 픽셀 중심 거리 측정 최솟값은 12px이며 검토자는 전체 화면의 시각 확인과 별도로 이 값을 재측정하지 않았다. 이 보조 측정은 1280×720 PNG에서 글자 주변 80px와 RGB 채널별 오차 30 이내를 사용했고 다른 글자를 선 후보에서 제외했다. 밝은 안티앨리어싱 가장자리를 제외해 픽셀 경계 사이의 빈 간격과는 다르다.

### 제출 전 실패와 재시도

이전 후보의 실패를 최종 7회 통과와 분리해 보존했다.

| 이전 후보에서 발견한 것 | 처리와 증거 |
| --- | --- |
| 단일 개체 그룹화 오류, 복귀선 경로 부족 | 제작 단계에서 수정. 최종본은 A와 C를 단일 도형, B와 D를 라벨 포함 그룹으로 구성 |
| B 중심 클릭이 내부 글자를 선택함, 1회 | 끌기 전에 해제 후 본체의 빈 곳을 다시 선택. [첫 선택](history/test-B-selected.png), [재선택](history/test-B-selected-retry1.png) |
| C 제목 쪽 경계에서 무이동, 1회 | 본체 위쪽 경계에서 재시도. [무이동 사본](history/test-C-title-edge.pptx?raw=1), [선택 화면](history/test-C-title-edge-selected.png) |
| B 근접 이동에서 복귀선이 D 라벨에 닿음 | 제출 전 D 라벨의 초기 위치 조정 후 v4에서 전체 7회 재시험. [실패 PNG](history/test-B-near-reopened.png), [실패 PPTX](history/test-B-near.pptx?raw=1), [당시 원본](history/candidate-v3.pptx?raw=1) |

이 이력을 포함하면 전체 제작 과정의 오선택과 무이동은 각각 1회다. ‘최종 후보 0회’를 ‘제작 전 과정 0회’로 바꾸지 않는다. v5는 검증 미완료인 탐색 후보로 로컬에 보존했고 공개 전달본에 포함하지 않았다.

### 다시 검사하는 방법

이 예시 폴더에서 Python 표준 라이브러리로 실행한다. 코드는 파일을 읽을 뿐 마우스를 조작하거나 이미지를 시각 평가하지 않는다.

```powershell
python checks/inspect_group_motion.py report.pptx --output bounds-recheck.json
python checks/check-selection-gap.py report.pptx bounds-recheck.json 3 Title gap-recheck.json Task_A Task_B Task_C Task_D
python checks/compare-motion.py report.pptx tests/mouse-B.pptx 3 Task_B motion-recheck.json
```

글자 측정을 새로 수행하려면 Windows PowerPoint가 있는 환경에서 `pwsh -File ../../scripts/check-text-fit.ps1 -Pptx report.pptx -ReportPath text-fit-recheck.json`을 실행하고 모든 장도 이미지로 확인한다. 이동 후 경계 계산은 `tests/gap-*.json`에, 개체 목록은 `tests/bounds-*.json`에 있다.

### 사용 제한

검증은 기록한 작은 이동과 Windows PowerPoint 환경에 한정한다. 임의 위치나 빈 그룹 내부를 잡는 모든 클릭, 큰 재배치, 그룹 해제, 다른 편집기 및 서체 대체는 검증하지 않았다. 보완 필요 라벨은 소속 B를 따라 움직이지만 선과의 세로 간격이 넓어 더 가까운 배치를 선호할 수 있다. 이 취향상 차이를 숨기거나 편집 기능의 자동 보장으로 표현하지 않는다. 실제 낭독 시간, 청중 이해도와 업무 효과는 미검증이다.

발표 시간은 제작자가 노트의 발화 원고를 공백 제외 954자로 세고 분당 360자, 전환과 멈춤 20초를 가정해 `954 / 360 × 60 + 20 = 179초`로 추정했다. 원고 제목과 출처 URL은 글자 수에서 제외했다. 실제 낭독 측정값이 아니다.

### 앞으로 추진

문구, 글꼴이나 그룹 경계를 바꾸면 글자 높이와 선택 여백을 다시 검사한 뒤 실제 드래그와 재열기를 반복한다. 추가 배치 개선은 이 첫 제출본을 보존하고 새 버전에서 수행한다. 실제 업무 시험 전에는 담당자, 기간과 비교 기준을 확정하고 실제 낭독을 확인한다.

| 위치 | 역할 | 최신 여부 | 커밋과 푸시 |
| --- | --- | --- | --- |
| report.pptx, preview.png | 수정하지 않은 첫 제출 공개 사본 | 사용자가 선택한 검증 완료본 | main에 함께 반영 |
| slides/, tests/, ui/ | 원본 렌더, 실제 이동 사본과 조작 화면 | 이번 검증 증거 | main에 함께 반영 |
| history/ | 제출 전 실패 증거 | 비교용 보존본 | main에 함께 반영 |
| 로컬 제작 폴더 | 제작자 원본과 미완료 v5 탐색 후보 | v4만 전달본으로 채택 | 별도 Git 저장소 아님, 전체 폴더는 미게시 |
