# 도형 이동 뒤에도 유지되는 연결

편집 가능한 흐름도와 복귀 경로를 만들 때 읽는다. 목표는 도형을 움직여도 선의 시작과 끝이 같은 도형에 붙어 있는 PPTX다. 복귀선이 화면에서 닿아 보이는지만 확인하지 않는다.

## 제작

1. 상태 도형과 연결선에 구분 가능한 이름을 붙이고 출발 상태, 재진입 상태, 방향을 정한다.
2. 제작 도구가 제공하는 도형 간 연결 API를 사용한다. 복귀선은 하나의 기본 꺾인 연결선으로 만들고 양 끝을 실제 도형의 접점에 연결한다. 좌표만 지정한 선, 자유곡선, 세 선분 묶음은 대체물이 아니다.
3. 내보낸 파일에서 연결 관계가 남아 있는지 검사한다. OOXML에서는 `p:cxnSp`의 `a:stCxn`과 `a:endCxn`이 같은 장의 실제 도형 ID를 가리켜야 한다. 그림자와 불필요한 꺾임은 제거하고 화살표는 도착 쪽에 둔다.
4. 도구의 내보내기에서 연결이 누락되면 지원되는 PPTX 처리 도구나 PowerPoint의 기본 연결 기능으로 복원한 뒤 전체를 다시 렌더링한다. 구현 방법보다 최종 파일의 동작이 기준이다.

Windows PowerPoint가 있다면 `ConnectorFormat.BeginConnect`와 `EndConnect`로 양 끝을 연결할 수 있다. 사각형 접점은 위에서 시작해 반시계 방향으로 번호를 매기지만, 도형 종류와 접점 수를 먼저 확인한다. `RerouteConnections`는 접점 자체를 바꾸며 최단 경로를 찾을 수 있어 바깥 복귀 경로를 보존해야 할 때 무조건 호출하지 않는다. 연결 뒤 실제 배치를 확인한다.

공식 API 확인일: 2026-12-08. [ConnectorFormat](https://learn.microsoft.com/en-us/office/vba/api/powerpoint.connectorformat), [BeginConnect](https://learn.microsoft.com/en-us/office/vba/api/powerpoint.connectorformat.beginconnect), [EndConnect](https://learn.microsoft.com/en-us/office/vba/api/powerpoint.connectorformat.endconnect), [RerouteConnections](https://learn.microsoft.com/en-us/office/vba/api/powerpoint.shape.rerouteconnections).

## 최종 파일의 이동 시험

시험은 발표용 최종본을 복사해서 한다. 시험 때문에 발표용 파일의 배치를 바꾸지 않는다.

- 원래 배치에서 선 양 끝의 연결 대상 이름 또는 ID와 화살표 방향을 기록하고 해당 장을 이미지로 저장한다.
- 시작 도형을 주변 여백 안에서 가로와 세로로 옮긴다. 예를 들어 가로 24pt, 세로 12pt를 옮긴다. 선의 끝점을 손대거나 선을 재생성하지 않는다. 실제 이동량은 기록한다.
- 별도 사본에서 도착 도형도 같은 방식으로 옮긴다. 각 사본을 저장하고 다시 열어 양 끝의 연결 상태와 대상, 선의 위치 변화를 확인하고 이미지로 저장한다.
- 이동 전후 이미지에서 선이 도형 경계에 붙고 화살표 방향을 읽을 수 있는지 확인한다. 정상 경로와 겹치거나 라벨을 가리면 원래 발표본의 배치를 조정하고 시험을 다시 한다.
- 연결 대상 데이터 검사와 실제 프로그램의 이동 검사를 구분해 기록한다. 정적 PNG, 선 두께 변경, OOXML ID 확인만으로 실제 이동 시험을 통과했다고 보고하지 않는다.

완료 기록에는 연결선 이름, 출발 및 도착 도형, 프로그램, 이동량, 저장 및 재열기 결과, 전후 이미지 경로를 남긴다. 글자 라벨은 별도 텍스트 상자라면 자동으로 따라오지 않을 수 있다. 시험한 이동 범위를 넘어 모든 배치의 가독성을 보장하지 않는다. 사용할 프로그램이 없어서 이동을 시험하지 못하면 미검증으로 적는다.
