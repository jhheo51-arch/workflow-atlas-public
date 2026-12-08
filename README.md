# Workflow Atlas 공개판

Codex와 Claude Code로 반복하는 작업의 기준을 한곳에 모았습니다. 업무 범위 정리, 결과 검증, 의사결정 보고, 제안요청서 작성과 발표자료 제작에 쓰는 스킬을 담았습니다.

| 스킬 | 언제 쓰나 | 남기는 결과 |
| --- | --- | --- |
| [작업 범위 정리](skills/scope-the-work/SKILL.md) | 요청이 넓거나 완료 조건이 모호할 때 | 바꿀 대상, 사용자가 할 수 있어야 하는 행동, 확인 방법 |
| [결과 전달 전 검증](skills/check-the-delivery/SKILL.md) | 수정본이나 시제품을 전달하기 직전 | 확인한 동작, 확인 환경, 남은 제한 |
| [1페이지 핵심 보고](skills/one-page-brief/SKILL.md) | 검증 결과를 한 장으로 보고하고 결정이 필요할 때 | 결론, 근거, 적용 범위와 다음 판단 조건 |
| [RFP 작성과 대응](skills/rfp/SKILL.md) | 제안요청서를 작성하거나 접수한 요청에 대응할 때 | 요구사항과 증빙, 평가 및 검수표, [OptiMesh 가상 예시](skills/rfp/examples/optimesh-rfp-20261126-v1.md) |
| [발표자료 제작](skills/presentation-deck/SKILL.md) | 관찰 기록이나 보고서를 발표로 옮길 때 | 발표자 노트가 포함된 PPTX와 전체 미리보기 PNG |

[금융앱 리워드 실습](examples/reward-conditions-20261207-v1/README.md)에서 가상 관찰을 읽고, 범위 정리, 한 장 보고, 결과 검증, 모의 발주와 응답 검토까지 진행하세요.

실습 도중 RFP 대응표가 5열로 보이면 이전 양식입니다. [같은 버전의 자료로 실습하기](https://github.com/jhheo51-arch/workflow-atlas-public/blob/fb9de5bb11d9c61fa745c4b7672b47e767c452d6/examples/reward-conditions-20261207-v1/README.md)를 열어 이어가세요.

## 발표자료 디자인 기준

[선택 경계와 오선택 방지 기준](skills/presentation-deck/references/selection-clearance.md)을 추가했습니다. 제목 상자와 라벨을 포함한 업무 그룹 사이의 편집 여백을 검사하고 실제 드래그에서 오선택과 재시도를 별도로 기록합니다. [출입 권한 신청 재실습](skills/presentation-deck/practice/access-request/BRIEF.md)과 [첫 제출본의 실제 검증 결과](skills/presentation-deck/examples/access-request-selection-first/README.md)를 함께 확인할 수 있습니다.

[공통 제작 기준과 12개 기업 선택표](skills/presentation-deck/design-guide.md) / [기업별 문서 폴더](skills/presentation-deck/design.md/) / [2026-12-08 검증 결과](skills/presentation-deck/design-audit-20261208.md)

기업별 문서에 색상 HEX와 용도, 공식 자료의 서체와 실제 제작용 Pretendard, 글자 크기, 여백, 도입과 근거 및 마무리 구조, 도형과 표 규칙을 담았습니다. **공식 자료에서 확인한 값과 Atlas가 제안한 제작값을 구분**하며, 미확인 공식값은 `[확인]`으로 남겼습니다. 65개 글자색과 배경색 조합을 계산해 4.5:1 이상을 확인했습니다. 이 결과는 문서 및 색상 검증이며 12개 스타일의 실제 발표 효과를 검증했다는 뜻은 아닙니다.

## 발표자료 예시

**진행 중인 새 주제: 시설 고장 접수와 재확인.** 공개 커밋만 받은 새 에이전트의 후보를 보존했습니다. 글자 40개와 초기 선택 경계 10개 쌍을 확인했고, **접수 업무 A의 실제 드래그 1회**에서 역할명과 라벨 및 연결 유지를 확인했습니다. 다른 업무와 제목 쪽 경계, 복귀선 근접 이동은 제어 중단으로 미검증입니다. [현재 PPTX](skills/presentation-deck/examples/facility-repair-draft/report.pptx?raw=1) / [네 장 미리보기](skills/presentation-deck/examples/facility-repair-draft/preview.png) / [실제 입력과 전후 화면](skills/presentation-deck/examples/facility-repair-draft/mouse-check-20261208/README.md)

**선택 여백과 실제 드래그를 확인한 첫 제출본.** 새 에이전트가 공개 커밋만 보고 만든 가상 출입 신청 보고입니다. 사용자가 선택한 검증 완료 후보를 검토자가 수정하지 않고 보존했습니다. 글자 32개, 초기 선택 간격 10개 쌍과 실제 드래그 7회를 확인했습니다. 최종 후보의 오선택과 무이동은 0회이며 제출 전 실패 이력은 별도로 공개합니다. [첫 PPTX 받기](skills/presentation-deck/examples/access-request-selection-first/report.pptx?raw=1) / [시험별 화면과 검증 기록](skills/presentation-deck/examples/access-request-selection-first/README.md)

[![출입 신청 보고 첫 제출본 네 장](skills/presentation-deck/examples/access-request-selection-first/preview.png)](skills/presentation-deck/examples/access-request-selection-first/preview.png)

[내 발표 레퍼런스 모음: 열두 가지 목적에서 고르기](skills/presentation-deck/reference-library/README.md). 승인 요청, 가상 화면 비교, 업무 인계, 품질 검수, 관찰 기록, 세 가지 숫자 보고, 대기자 자리 제안, 복귀선 분리, 텍스트 상자와 선택 여백 검증을 PPTX, 미리보기, 가져다 쓸 구성과 함께 정리했습니다. 최신 제작 기준과 이전 배치 참고본의 차이도 표시했습니다.

**텍스트 상자 높이까지 검사한 새 첫 제출본.** 새 에이전트가 보완 커밋 링크로 택배 수령 보고를 다시 제작했습니다. 검토자가 고치지 않은 첫 PPTX에서 글자 영역과 여백 검사 39개가 모두 통과했습니다. 원본 네 장과 실제 드래그 후 다섯 사본의 재열기 화면에서 잘림 및 선 겹침을 확인했습니다. 역할명과 소속 라벨, 연결 대상도 유지됐습니다. [첫 PPTX 받기](skills/presentation-deck/examples/parcel-receipt-text-fit-first/report.pptx?raw=1) / [검증 기록과 이전 높이 부족 사례](skills/presentation-deck/examples/parcel-receipt-text-fit-first/README.md) / [글자 높이 기준과 검사 도구](skills/presentation-deck/references/text-fit.md)

[![글자 높이를 검사한 택배 수령 보고 네 장](skills/presentation-deck/examples/parcel-receipt-text-fit-first/preview.png)](skills/presentation-deck/examples/parcel-receipt-text-fit-first/preview.png)

**복귀선을 분리한 새 에이전트의 첫 제출본.** 고정 커밋 링크만 받은 새 에이전트가 행사 식사 선택표 보고를 만들었습니다. 일반 경로는 좌우와 위쪽, 복귀선은 아래쪽 접점으로 나눴습니다. 검토자가 첫 PPTX를 고치지 않고 별도 사본에서 네 업무를 실제 마우스로 각각 옮겼으며, 저장 후 재열기에서도 역할명, 소속 라벨과 연결 유지 및 선과 글자 겹침 없음을 확인했습니다. 검증 범위는 기록한 네 이동이며 모든 재배치를 보장하지 않습니다. [첫 PPTX 받기](skills/presentation-deck/examples/event-meal-separated-first/report.pptx?raw=1) / [실제 드래그 화면과 검증 기록](skills/presentation-deck/examples/event-meal-separated-first/README.md) / [적용한 디자인 기준](skills/presentation-deck/design-guide.md)

[![행사 식사 선택표 첫 제출본 다섯 장](skills/presentation-deck/examples/event-meal-separated-first/preview.png)](skills/presentation-deck/examples/event-meal-separated-first/preview.png)

**역할명과 라벨이 함께 움직이는 새 주제 첫 제출본**. 새 에이전트에게 고정 커밋 링크 하나만 전달해 교육 대기자 보고를 제작시켰습니다. 네 업무를 각각 이동하고 저장 후 다시 열어 본체, 역할명과 소속 라벨의 동반 이동 및 연결 유지를 확인했습니다. PPTX와 PNG는 검토자가 수정하지 않은 첫 제출본입니다. [첫 PPTX 받기](skills/presentation-deck/examples/training-waitlist-first/report.pptx?raw=1) / [이동 사용법과 검토 기록](skills/presentation-deck/examples/training-waitlist-first/README.md)

**실제 마우스 검증과 개선본:** 도구 경로 오류를 해결하고 네 업무를 각각 드래그했습니다. 역할명, 소속 라벨과 연결은 유지됐으며, 좁았던 라벨 두 개의 초기 위치를 조정한 뒤 다시 시험했습니다. 저장 후 재열기와 글자 가림을 확인했습니다. [개선 PPTX 받기](skills/presentation-deck/examples/training-waitlist-mouse/report.pptx?raw=1) / [전후 화면과 실제 이동 범위](skills/presentation-deck/examples/training-waitlist-mouse/README.md) / [개선본 전체 미리보기](skills/presentation-deck/examples/training-waitlist-mouse/preview.png). 첫 제출본과 종전 COM 증거는 그대로 보존했습니다. 큰 재배치와 다른 편집기는 미검증입니다.

[![마우스 이동 후 수정 전후 비교](skills/presentation-deck/examples/training-waitlist-mouse/comparison.png)](skills/presentation-deck/examples/training-waitlist-mouse/comparison.png)

[![교육 대기자 보고 첫 제출본](skills/presentation-deck/examples/training-waitlist-first/preview.png)](skills/presentation-deck/examples/training-waitlist-first/preview.png)

**짧은 표지와 실제 연결선의 첫 제출본**. 새 에이전트가 보완한 고정 커밋으로 같은 보고를 다시 만들었습니다. 출처와 공백 제외 표지 82자에서 49자, 마지막 장 105자에서 83자로 줄었습니다. 복귀선은 양 끝이 연결된 한 개의 기본 연결선이며, 양쪽 도형 이동 후 저장과 재열기에서 연결을 유지했습니다. 검토자가 PPTX와 PNG를 고치지 않았습니다. [첫 PPTX 받기](skills/presentation-deck/examples/room-booking-connected/report.pptx?raw=1) / [이전과 이번 나란히 보기](skills/presentation-deck/examples/room-booking-connected/comparison.png) / [이동 시험과 검토 기록](skills/presentation-deck/examples/room-booking-connected/README.md)

[![짧은 표지와 실제 연결선을 적용한 첫 제출본](skills/presentation-deck/examples/room-booking-connected/preview.png)](skills/presentation-deck/examples/room-booking-connected/preview.png)

**보완한 디자인 기준의 새 주제 첫 결과물**. 이전 대화가 없는 새 에이전트에게 고정 과제 링크 하나만 전달해 회의실 예약 보고를 만들었습니다. Pretendard, 큰 글자와 여백, 시간 비교와 재확인 복귀 경로를 확인했습니다. 표지와 마지막 장 문장은 더 줄일 수 있고 복귀선은 배치 변경 때 수동 조정이 필요합니다. PPTX와 PNG는 검토자가 고치지 않은 첫 제출본입니다. [첫 PPTX 받기](skills/presentation-deck/examples/room-booking-first/report.pptx?raw=1) / [검토 결과와 사용 제한](skills/presentation-deck/examples/room-booking-first/README.md) / [실습 과제](skills/presentation-deck/practice/room-booking/BRIEF.md)

[![회의실 예약 보고 첫 전달본 다섯 장](skills/presentation-deck/examples/room-booking-first/preview.png)](skills/presentation-deck/examples/room-booking-first/preview.png)

**다른 주제의 독립 제작 첫 결과물**. 새 에이전트에게 고정 링크 하나만 주고 교육 영상 자막 검수 보고를 만들었습니다. 표지 요청 중복 방지와 수정 후 재검수 복귀를 확인했습니다. 마지막 장은 표로 정리됐지만 제목과 하단 설명을 더 줄일 수 있어 간결성은 부분 충족입니다. 검토자가 고치지 않은 첫 전달본입니다. [첫 PPTX 받기](skills/presentation-deck/examples/caption-review-first/report.pptx?raw=1) / [검토 결과와 사용 제한](skills/presentation-deck/examples/caption-review-first/README.md) / [실습 과제](skills/presentation-deck/practice/caption-review/BRIEF.md)

[![교육 영상 자막 검수 보고 첫 전달본 다섯 장](skills/presentation-deck/examples/caption-review-first/preview.png)](skills/presentation-deck/examples/caption-review-first/preview.png)

[이전 담당 수락 보고 재실습](skills/presentation-deck/examples/request-handoff-retrial/README.md)에서는 표지 요청 통합과 수락 대기 복귀, 마지막 장 106자에서 83자로 축소를 확인했습니다. [이전 실습 과제](skills/presentation-deck/practice/request-handoff/BRIEF.md)와 원본도 보존했습니다.

**같은 보고 개선본**. 반복 설명을 덜어 제목과 본문을 공백 제외 340자에서 205자로 줄였습니다. 가상 화면, 좌우 비교와 판단표를 크게 배치한 네 장입니다. [PPTX 받기](skills/presentation-deck/examples/document-version-refined/report.pptx?raw=1) / [전후 나란히 보기](skills/presentation-deck/examples/document-version-refined/comparison.png) / [검증과 사용 제한](skills/presentation-deck/examples/document-version-refined/README.md)

[![같은 업무 보고 개선본 네 장](skills/presentation-deck/examples/document-version-refined/preview.png)](skills/presentation-deck/examples/document-version-refined/preview.png)

발표 기본 서체는 **Pretendard**입니다. 색상과 배치뿐 아니라 줄간격, 도형 내부 여백, 표 행 높이와 서체 대체까지 공통 기준을 적용합니다. [공통 제작 기준](skills/presentation-deck/design-guide.md) / [디자인 기준의 비판 검토](skills/presentation-deck/design-review-20261208.md)

**같은 보고 재실습**. 최신 스킬로 같은 원자료를 다시 제작했습니다. 가상 화면과 좌우 비교는 개선됐고 전체 글자량은 거의 같았습니다. [이전과 이번 나란히 보기](skills/presentation-deck/examples/document-version-retrial/comparison.png) / [이번 첫 PPTX](skills/presentation-deck/examples/document-version-retrial/report.pptx?raw=1) / [15개 기업 자료 조사와 장별 평가](skills/presentation-deck/corporate-deck-review-20261208.md)

**중복과 그림자 독립 실습**. 가상 공용 문서의 최신본 표시 제안입니다. 첫 전달본의 글꼴과 그림자는 기준을 충족했고, 별도 디자인 평가자가 중복 문장과 비교 구조의 개선점을 찾았습니다. [첫 PPTX](skills/presentation-deck/examples/document-version/report.pptx?raw=1) / [미리보기](skills/presentation-deck/examples/document-version/preview.png) / [장별 평가](skills/presentation-deck/design-review-20261208.md#5a1d4a8-독립-제작과-아트디렉터-역할-평가)

**새 에이전트의 첫 전달본**. 가상의 공용 장비 반납 상태 시범 운영을 제안하는 네 장 보고입니다. 공개 커밋 f8e2995와 제작 과제만 읽고 Pretendard, 제목 36pt, 본문과 표 22pt 이상을 적용했습니다. 검토자가 편집하지 않은 파일입니다. [PPTX 받기](skills/presentation-deck/examples/equipment-return/report.pptx?raw=1) / [전체 미리보기](skills/presentation-deck/examples/equipment-return/preview.png) / [검토 결과](skills/presentation-deck/design-review-20261208.md#f8e2995-독립-실습-결과)

**새 기준 적용 예시**. 검수 기록을 한 장으로 전달하는 업무 제안입니다. 제목 36pt, 본문과 표 22pt 이상, Pretendard로 통일했습니다. 공개 커밋만 받은 에이전트의 독립 초안을 검토한 뒤 서체와 문장, 여백을 다듬었습니다. [발표 PPTX](skills/presentation-deck/examples/review-record/report.pptx?raw=1) / [전체 미리보기](skills/presentation-deck/examples/review-record/preview.png)

### 같은 3분 보고를 세 가지 디자인으로 보기

**아래 세 예시는 서체 통일 전 배치 참고용입니다. 최신 기준 준수 검증본은 아닙니다.** 두 PNG를 재압축해 줄인 3,782바이트를 같은 자료로 설명합니다. 왼쪽은 취할 행동, 가운데는 전체에서 줄어든 비율, 오른쪽은 파일별 정확한 값에 초점을 맞췄습니다. 미리보기를 누르면 세 장을 크게 볼 수 있습니다.

| 토스 | Apple | 삼성전자 |
| --- | --- | --- |
| [![토스형 세 장 미리보기](skills/presentation-deck/examples/style-comparison/toss.png)](skills/presentation-deck/examples/style-comparison/toss.png) | [![Apple형 세 장 미리보기](skills/presentation-deck/examples/style-comparison/apple.png)](skills/presentation-deck/examples/style-comparison/apple.png) | [![삼성전자형 세 장 미리보기](skills/presentation-deck/examples/style-comparison/samsung.png)](skills/presentation-deck/examples/style-comparison/samsung.png) |
| [PPTX 받기](skills/presentation-deck/examples/style-comparison/toss.pptx?raw=1) / [디자인 기준](skills/presentation-deck/design.md/toss.md) | [PPTX 받기](skills/presentation-deck/examples/style-comparison/apple.pptx?raw=1) / [디자인 기준](skills/presentation-deck/design.md/apple.md) | [PPTX 받기](skills/presentation-deck/examples/style-comparison/samsung.pptx?raw=1) / [디자인 기준](skills/presentation-deck/design.md/samsung.md) |

[12개 기업 디자인 기준과 선택표](skills/presentation-deck/design-guide.md)

**수치 보고 예시**. 공개 이미지 두 장의 재압축 결과를 경영 보고 형식으로 정리했습니다. 대표 숫자, 파일별 비교표와 막대, 다음 배포의 판단 기준을 차례로 볼 수 있습니다. [보고 PPTX](skills/presentation-deck/examples/png-size-review-v2.pptx?raw=1) | [세 장 미리보기](skills/presentation-deck/examples/png-size-review-v2.png) | [적용한 Salesforce 가이드](skills/presentation-deck/design.md/salesforce.md)

금융앱 기획자가 팀장에게 시제품 비교 시험을 요청하는 3분 발표입니다. 가상 이용자 한 명의 관찰 세 건을 네 장에 담았습니다. 아래 이미지를 누르면 크게 볼 수 있습니다.

[![지급 시점 안내 시험을 요청하는 발표 네 장. 승인 요청, 회차별 관찰, 대안 비교, 시험 과제 순서입니다.](skills/presentation-deck/examples/preview.png)](skills/presentation-deck/examples/preview.png)

[편집 가능한 PPTX 다운로드](skills/presentation-deck/examples/reward-brief-20261208-v1.pptx?raw=1) | [보고 목적별 12개 기업 디자인 가이드](skills/presentation-deck/design-guide.md) | [스킬 사용법과 호출 예시](skills/presentation-deck/SKILL.md)

**교육 발표 예시**. 가상 독서 모임의 발언에서 담당자, 결과물, 기한을 찾아 회의록 한 줄을 쓰는 3분 실습입니다. [PPTX 다운로드](skills/presentation-deck/examples/meeting-minutes-20261208-v1.pptx?raw=1) | [네 장 미리보기](skills/presentation-deck/examples/meeting-minutes-preview.png)

## 사용 방법

저장소에서 원하는 `SKILL.md`를 열어 도구에 읽혀도 됩니다. 프로젝트에서 계속 쓰려면 스킬 폴더 전체를 Codex의 `.agents/skills/` 또는 Claude Code의 `.claude/skills/`에 복사한 뒤 새 세션에서 해당 스킬을 선택하세요. [Codex 스킬 경로](https://developers.openai.com/api/reference/cli), [Claude Code 스킬 안내](https://code.claude.com/docs/en/skills)

도구에서 고정 커밋 링크를 열 수 없으면 공개 저장소를 복제한 뒤 링크 끝의 커밋을 선택하세요. 선택한 버전의 README에서 스킬 파일과 디자인 기준을 열 수 있습니다.

예를 들어 `scope-the-work`로 “문의 양식을 짧게 만들어 주세요”를 검토하면, 어떤 항목에서 입력이 막히는지와 제출까지 확인할 조건을 먼저 정합니다. 수정 뒤 `check-the-delivery`로 모바일과 키보드에서 실제로 제출할 수 있는지 확인합니다.

## 출처와 확인 범위

범위 정리와 결과 검증은 공개 공통 지침에서 정리했습니다. 핵심 보고와 RFP는 기존 작업 사례를 바탕으로 공개 스킬의 방식을 참고했습니다. 출처와 적용 방식은 각 스킬에서 확인할 수 있습니다. [공개 공통 지침](https://github.com/jhheo51-arch/jhheo51-arch/blob/main/AGENTS.md)
