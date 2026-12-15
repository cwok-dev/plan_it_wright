# 와이어프레임 부품 목록 (A–Z) — 2차 (2026-12-14)

저충실도 부품 세트(W9)에 넣을 부품 종류를 모은 목록이다. 기능이 다르면 생김새가 비슷해도 따로 나눴다(예: 알림 팝업 · 확인 팝업 · 입력 팝업). 같은 기능 안에서 강조 · 크기 · 톤만 다른 것은 한 부품의 변형으로 적었다.

- **층**은 decisions.md 「구성 요소」의 층이다: 영역 · 내비게이션 · 조작 · 입력 · 정보 표현 · 피드백 · 겹침 · 도움 · 상태(화면 상태 틀) · OS. 웹 전용은 「웹」, 앱 전용은 「앱」을 붙였다.
- **출처**: K = KRDS, C = Carbon, S = SEED(당근), D = designsystems.surf, B = 브런치 「디자이너의 학습」(나미), A = Apple HIG · Material 3 검색, ⊕ = 출처에는 부품으로 없지만 와이어를 그리려면 필요해서 Claude가 더한 것.
- 이 목록은 부품 종류의 목록이다. 피그마에 만든 부품의 값은 토큰 파일 `skills/plan-it-wright/assets/wireframe-kit/`에 있다.

## 팝업 기준 (W18)

「팝업」은 딤 위에 뜨는 창 전체를 부르는 말이다. 창이 뜨는 자리에 따라 이름 끝을 나누고, 가운데 뜨는 팝업은 사용자에게서 무엇을 받는지로 다시 나눈다.

| 자리 | 부품 | 사용자에게서 받는 것 | 버튼 |
|---|---|---|---|
| 가운데 | Alert · 알림 팝업 | 읽었다는 것 | 「확인」 하나 |
| 가운데 | Confirm · 확인 팝업 | 실행할지 말지 | 「취소」 / 「확인(행동 이름)」. 변형: 세 갈래 |
| 가운데 | Prompt · 입력 팝업 | 입력값 하나 | 입력 칸 하나 + 「취소」 / 「확인」 |
| 가운데 | Form dialog · 양식 팝업 | 입력값 여러 개 | 입력 칸 여럿 + 「취소」 / 「저장」 |
| 가운데 | Selection dialog · 선택 팝업 | 목록에서 고른 값 하나 | 없음(고르면 바로 닫힘) |
| 가운데 | Content dialog · 내용 팝업 | 받지 않음(읽기만) | X 또는 「닫기」 |
| 가운데 | Announcement popup · 공지 팝업 | 받지 않음(저절로 뜸) | 「오늘 보지 않기」 · 「닫기」 |
| 아래 | Bottom sheet · 바텀시트 | 옵션 · 짧은 입력 | 내용에 따라 |
| 아래 | Menu sheet · 액션시트 | 실행할 행동 하나 | 행동 목록 |
| 옆 | Side panel(막는 형) · Navigation drawer | 상세 작업 · 메뉴 이동 | 내용에 따라 |

딤이 없는 창은 팝업 계열이 아니다: Modeless dialog(모달리스 창) · Full-screen dialog(전체 화면 창) · New window(새 창) · Permission request(OS 권한 창) · Popover · Tooltip · Toast · Snackbar.

## 목록

| # | 영어 이름 | 한국어 이름 | 층 | 기능 | 이웃 부품과 가르는 기준 | 출처 |
|---|---|---|---|---|---|---|
| 1 | Accordion | 아코디언 | 정보 표현 | 여러 섹션의 머리만 쌓아 두고, 누른 섹션의 내용을 펼친다 | 2개 이상일 때만 쓴다(1개면 Disclosure). 하나만 펼침 / 여럿 펼침 | K C S D |
| 2 | Action bar (Toolbar) | 툴바 | 조작 | 목록·표 위에서 검색·필터·정렬·일괄 행동 버튼을 묶는다 | App bar는 화면 전체 머리, 툴바는 특정 콘텐츠에 붙는다 | K C D |
| 3 | Alert | 알림 팝업 | 겹침 · 팝업 | 딤 위 가운데 창. 행동의 결과나 꼭 알아야 할 사실을 알리고 「확인」 하나로 닫는다. 사용자에게서 받는 것은 「읽었다」뿐이다 | 버튼이 하나다. 둘이면 Confirm. 바깥을 눌러도 닫히지 않는다 | B C K A |
| 4 | Announcement popup | 공지 팝업 | 겹침 · 팝업 | 화면에 들어올 때 저절로 뜨는 공지·이벤트 창. 「오늘 보지 않기」(또는 「다시 보지 않기」) · 「닫기」를 둔다 | 사용자 행동 없이 뜬다. Alert는 사용자 행동의 결과로 뜬다 | K |
| 5 | App bar, root | 최상위 상단바 | 내비게이션 · 앱 | 앱 최상위 탭 화면의 머리. 제목과 핵심 진입 아이콘(알림·검색 등) | 뒤로 가기가 없다 | S D |
| 6 | App bar, sub-page | 하위 상단바 | 내비게이션 · 앱 | 2단계 이하 화면의 머리. 뒤로 가기 또는 닫기 + 제목 + 오른쪽 행동(최대 3개) | 행동이 3개를 넘으면 Overflow menu로 접는다 | K S D |
| 7 | Attachment input | 미디어 첨부 | 입력 | 사진·영상을 골라 썸네일로 쌓고 대표 지정·순서 변경·삭제·다시 시도를 한다 | File upload는 파일을 이름 목록으로 보인다 | S |
| 8 | Autocomplete | 자동완성 | 입력 | 글자를 넣는 동안 아래에 후보를 띄운다 | Combobox는 목록에서 고르거나 직접 입력한다 | D |
| 9 | Avatar | 아바타 | 정보 표현 | 사람·사업자의 프로필 이미지 | 이미지가 없으면 Identity placeholder를 보인다 | S D |
| 10 | Avatar stack | 아바타 묶음 | 정보 표현 | 여러 사람을 겹쳐 보여 참여자 수를 알린다 | — | S |
| 11 | Back button | 뒤로 가기 | 내비게이션 | 직전 화면이나 상위 화면으로 돌아간다. 상단바 왼쪽에 둔다 | Close는 겹침·흐름 전체를 끝낸다. 입력 내용을 잃게 되면 Confirm을 먼저 띄운다 | K S |
| 12 | Backdrop | 딤(배경 가림막) | 겹침 | 팝업 · 시트 · 막는 패널 뒤를 어둡게 덮어 뒤 화면 조작을 막는다. 딤을 바탕으로 뜨는 창이 「팝업 계열」이다 | Modeless dialog · Full-screen dialog에는 없다 | K C S |
| 13 | Badge | 배지 | 정보 표현 | 대상의 상태·분류를 짧은 글로 붙인다(완료, 검토 중). 누를 수 없다 | Tag는 누를 수 있고, Notification badge는 개수·새 소식을 알린다 | K C S D |
| 14 | Banner, page | 페이지 배너 | 피드백 | 페이지 맨 위에서 그 페이지 전체의 상태를 알린다(제재됨, 검토 중, 기능 안내) | Callout은 본문 속 국지 메시지, System banner는 서비스 전체 공지다 | S C |
| 15 | Banner, system | 긴급 공지 | 피드백 | 서비스 전체에 걸친 긴급 공지(장애, 점검 예고)를 상단 전체 폭으로 보인다 | 닫기가 없고 한 번에 하나만 둔다 | K C |
| 16 | Bottom CTA | 하단 고정 버튼 | 조작 · 영역 | 화면 아래에 고정된 그 화면의 핵심 행동 버튼(1~2개) | 본문 속 Button과 달리 스크롤해도 제자리에 있다 | S ⊕ |
| 17 | Bottom navigation (Tab bar) | 탭바 | 내비게이션 · 앱 | 앱 최상위 화면 3~5개 사이를 오가는 하단 고정 바 | Tabs는 한 화면 안에서 콘텐츠만 바꾼다 | K S D |
| 18 | Bottom sheet | 바텀시트 | 겹침 · 시트 · 앱 | 딤 위, 화면 아래에서 올라와 지금 맥락을 유지한 채 부가 정보·옵션·짧은 입력을 보인다 | 행동 목록만 있으면 Menu sheet. 가운데 뜨면 팝업. 긴 여정의 한 단계로 쓰지 않는다 | K S D |
| 19 | Breadcrumb | 브레드크럼 | 내비게이션 · 웹 | 웹 페이지의 계층 위치를 보이고 상위로 이동시킨다 | 단계 진행은 Step indicator로 보인다 | K C D |
| 20 | Button | 버튼 | 조작 | 행동을 실행한다(제출, 저장, 삭제). 강조 단계: 주 · 보조 · 약함 · 글자(밑줄 없는 굵은 글자). 삭제도 주 버튼(검정)으로 그린다 | Link는 이동한다. 행동이 즉시 상태를 바꾸면 Toggle button | K C S D |
| 21 | Button pair | 버튼 짝 | 조작 | 함께 쓰는 두 버튼(취소 + 확인). 비중이 같으면 5:5, 유도하고 싶은 행동이 있으면 2.5:7.5로 나눈다 | 3개 이상은 나란히 두지 않는다 | S D |
| 22 | Calendar | 달력(보기) | 정보 표현 | 날짜별 일정·가능 여부를 보여 준다 | Date picker는 날짜를 고르는 입력이다 | K S |
| 23 | Callout | 콜아웃 | 피드백 | 본문 흐름 속에 팁·주의를 강조한 상자. 보기만 / 눌러서 이동 / 닫기 | Page banner는 상단 전체 폭, Inline message는 입력 칸에 붙는다 | C S |
| 24 | Card | 카드 | 정보 표현 | 한 주제의 정보·행동을 묶은 상자. 누르면 상세로 간다 | 고르는 용도면 Select box, 펼치는 용도면 Accordion | C D |
| 25 | Carousel | 캐러셀 | 정보 표현 | 한 자리에서 여러 항목을 좌우로 넘겨 본다. 위치 표시(점 · 3/5) | 중요한 정보에는 쓰지 않는다 | K |
| 26 | Checkbox | 체크박스 | 입력 | 항목마다 따로 켜고 끈다. 여러 개를 고를 수 있다 | 저장 버튼을 눌러야 적용된다(Switch는 즉시 적용) | K C S D |
| 27 | Checkbox, select-all | 전체 선택 체크박스 | 입력 | 하위 항목을 한 번에 고르거나 푼다. 일부만 고르면 중간 상태 | 약관 「전체 동의」 | K C S |
| 28 | Chip, filter | 선택 칩 | 입력 | 짧은 키워드로 조건을 고른다(하나 / 여럿). 가로로 놓는다 | Radio·Checkbox는 세로·긴 문장, Button은 행동 실행 | S D A |
| 29 | Chip, input | 입력 칩 | 입력 | 사용자가 넣은 값을 칩으로 보이고 X로 지운다 | — | S D |
| 30 | Chip, suggestion | 제안 칩 | 입력 | 추천 검색어·추천 답장처럼 누르면 그 값을 바로 넣는다 | 선택 칩은 상태를 켜고 끈다 | S A |
| 31 | Close button | 닫기 | 내비게이션 | 겹침이나 독립 흐름을 끝내고 나간다(X) | Back은 한 단계 뒤로 간다. 두 버튼을 같은 자리에 섞지 않는다 | K S |
| 32 | Coach mark | 코치마크 | 도움 | 화면 요소를 밝혀 새 기능·사용 순서를 단계별로 안내한다(이전 · 다음 · 그만 보기) | Tooltip은 요소 하나를 짧게 설명한다 | K |
| 33 | Combobox | 콤보박스 | 입력 | 목록에서 고르거나 목록에 없는 값을 직접 입력한다 | Select는 고르기만 한다 | C D |
| 34 | Confirm | 확인 팝업 | 겹침 · 팝업 | 딤 위 가운데 창. 사용자가 한 행동을 실행할지 되묻고 「취소」 / 「확인(행동 이름)」 중 하나를 받는다. 변형: 세 갈래(저장 / 저장 안 함 / 취소) | 버튼이 하나면 Alert, 입력 칸이 있으면 Prompt, 값을 고르면 Selection dialog. 버튼으로만 닫힌다 | B S C K A |
| 35 | Content dialog | 내용 팝업 | 겹침 · 팝업 | 딤 위 가운데 창. 긴 글·이미지(약관 전문, 이용 안내)를 읽게 하고 X나 「닫기」로 닫는다. 응답을 받지 않는다 | Alert는 짧은 메시지에 「확인」을 받는다. 내용 팝업은 내용이 스크롤되고 바깥을 눌러 닫을 수 있다 | S C K B D |
| 36 | Content placeholder | 이미지 대체 그림 | 상태 | 이미지가 없거나 못 불러올 때 그 자리에 대체 그림을 보인다 | 사람 이미지는 Identity placeholder | S |
| 37 | Contextual floating button | 상황 플로팅 버튼 | 조작 · 앱 | 특정 상황에서만 떠오르는 보조 행동(맨 위로, 새 글 n개 보기) | FAB은 그 화면의 주 행동이고 늘 있다 | S |
| 38 | Contextual help (Toggletip) | 도움말 말풍선 | 도움 | ⓘ·?를 눌러야 열리는 설명. 링크·닫기 등 누를 것을 담을 수 있다 | Tooltip은 짧고 누를 것이 없다 | K C S |
| 39 | Data table | 데이터 표 | 정보 표현 · 웹 | 행·열 대량 데이터에 정렬·선택·펼침·일괄 작업을 더한 표 | Table은 단순 비교만 한다 | C D |
| 40 | Date input | 날짜 입력 | 입력 | 날짜를 직접 타이핑한다(년·월·일 나눈 칸 / 한 칸 / 기간 두 칸) | Date picker는 달력에서 고른다 | K C |
| 41 | Date picker | 날짜 선택 | 입력 | 달력에서 하루·기간·여러 날을 고른다. 펼치는 꼴: 화면 안 / 시트 / 팝오버 | 시간은 Time picker가 맡는다 | K C S D |
| 42 | Description list | 항목-값 목록 | 정보 표현 | 「항목명 : 값」 쌍을 줄지어 보인다(주문 정보, 계약 정보) | List item은 누르는 행이다 | C D |
| 43 | Disclosure | 펼침 | 정보 표현 | 섹션 하나의 보충 정보를 펼치고 접는다(「자세히」) | Accordion은 섹션 2개 이상 | K S |
| 44 | Divider | 구분선 | 영역 | 내용 구획을 나눈다. 세기 3단: 그룹 안 짧은 선 / 그룹 사이 전체 선 / 두꺼운 간격 | — | S K D |
| 45 | Dropzone | 끌어 놓기 영역 | 입력 · 웹 | 파일을 끌어다 놓는 영역. 늘 File upload 버튼과 함께 쓴다 | — | K C S |
| 46 | Empty state | 빈 상태 | 상태 | 처음 써서 데이터가 없을 때 무엇이 쌓일지 설명하고 첫 행동을 권한다 | No results는 조건 때문에 비었다 | C S D |
| 47 | Error message | 오류 문구 | 피드백 | 입력 칸 바로 아래에 그 칸의 오류를 알린다 | 화면 전체 실패는 Error state | K C S D |
| 48 | Error state | 불러오기 실패 | 상태 | 네트워크·서버 오류로 내용을 못 보일 때 이유와 「다시 시도」·「돌아가기」를 보인다 | 권한 문제는 Restricted state | C S |
| 49 | File upload | 파일 첨부 | 입력 | 버튼으로 파일을 골라 이름 목록으로 보인다. 올리는 중 · 완료 · 오류(형식·크기·개수) | Attachment input은 썸네일로 보인다 | K C |
| 50 | Filter bar | 필터 바 | 입력 | 목록 위에서 칩으로 조건을 걸고 「초기화」로 한 번에 푼다 | 칩 하나는 Chip, filter | S D C |
| 51 | Floating action button (FAB) | 플로팅 버튼 | 조작 · 앱 | 그 화면에서 가장 자주 쓰는 주 행동. 오른쪽 아래에 떠 있다. 눌러서 메뉴가 펼쳐지는 변형 | 상황에 따라 나타나는 것은 Contextual floating button | K S |
| 52 | Footer | 푸터 | 영역 · 웹 | 웹 하단에 정책 링크·사업자 정보·연락처·저작권을 모은다 | — | K S |
| 53 | Form dialog | 양식 팝업 | 겹침 · 팝업 | 딤 위 가운데 창. 입력 칸 여러 개를 채워 저장한다(주소 추가, 일정 등록). 「취소」 / 「저장」 | 입력 칸이 하나면 Prompt. 칸이 많거나 화면을 넘으면 Full-screen dialog | C A |
| 54 | Full-screen dialog | 전체 화면 창 | 겹침 | 화면 전체를 덮는 창(글쓰기, 상세 선택). 왼쪽 위 X로 닫는다. 딤이 없어 팝업 계열이 아니다 | 일반 페이지는 Back으로 나가고, 전체 화면 창은 X로 닫는다(입력 내용이 있으면 Confirm) | K S ⊕ |
| 55 | Header (GNB) | 헤더 | 영역 · 웹 | 웹 상단에 로고·주 메뉴·검색·유틸리티 링크를 둔다 | 앱에서는 App bar | K C D |
| 56 | Help panel | 도움 패널 | 도움 · 웹 | 화면 옆에 붙어 개념·옵션 설명을 모아 보인다 | Contextual help는 요소 하나에 붙는다 | K |
| 57 | Helper text | 도움말 문구 | 입력 | 입력 칸 아래에서 입력 방법을 늘 보여 준다 | Tooltip은 숨겨져 있다. 오류가 나면 Error message로 바뀐다 | K C S D |
| 58 | Icon | 아이콘 | 정보 표현 | 기능·내용 종류를 나타내는 기호. 누를 수 없다 | 누르면 Icon button | D |
| 59 | Icon button | 아이콘 버튼 | 조작 | 글자 없이 아이콘만 있는 버튼(검색, 공유, 설정) | — | K C S |
| 60 | Identity placeholder | 기본 프로필 | 상태 | 사람·사업자 이미지가 없을 때 보이는 기본 그림 | 사물 이미지는 Content placeholder | S |
| 61 | Image | 이미지 | 정보 표현 | 정해진 비율의 이미지 자리. 위에 배지·사진 수·관심 버튼을 얹을 수 있다 | — | K S |
| 62 | In-page navigation | 페이지 내 목차 | 내비게이션 · 웹 | 긴 문서에서 섹션으로 바로 이동한다 | — | K |
| 63 | Infinite scroll loader | 이어 불러오기 표시 | 피드백 | 목록 끝에 닿으면 저절로 다음 묶음을 불러오며 아래에 로딩을 보인다 | Load more는 눌러야 불러온다 | C ⊕ |
| 64 | Inline loading | 제자리 로딩 | 피드백 | 버튼·입력 칸 하나가 처리 중임을 그 자리에 보인다 → 완료·실패 | 화면 전체면 Loading, full-screen | C K S |
| 65 | Input button | 선택 필드 | 입력 | 입력 칸처럼 생겼지만 타이핑할 수 없다. 눌러 시트·피커를 열고 고른 값을 보인다 | Select는 그 자리에서 목록을 연다. Text field는 타이핑한다 | S |
| 66 | Keyboard | 키보드 | OS · 앱 | 입력 중 상태를 그릴 때 화면 아래를 차지하는 OS 키보드 | 서비스가 모양을 바꿀 수 없다 | ⊕ |
| 67 | Label | 레이블 | 입력 | 입력 칸의 이름 | 자리표시 글(placeholder)로 대신하지 않는다 | K C S D |
| 68 | Link | 링크 | 조작 | 다른 화면·외부로 이동한다. 단독 / 본문 속 / 외부(↗) | Button은 행동을 실행한다 | K C S D |
| 69 | List header | 목록 소제목 | 정보 표현 | 목록을 구획하는 소제목 | — | S |
| 70 | List item | 목록 행 | 정보 표현 | 앞(아이콘·이미지) · 제목 · 부가 정보 · 뒤(화살표·스위치)로 된 한 줄. 누르면 상세로 간다 | Description list는 누르지 않는 값 목록 | S D K C |
| 71 | Load more | 더 보기 버튼 | 내비게이션 | 목록 아래에서 눌러 다음 묶음을 이어 붙인다 | Pagination은 쪽을 바꾼다 | K C |
| 72 | Loading, full-screen | 전체 로딩 | 상태 | 화면 전체가 처리 중일 때 가운데에 스피너를 보인다(내용이 있으면 딤을 깐다) | Skeleton은 콘텐츠 윤곽을 보인다 | K C S |
| 73 | Main menu | 주 메뉴(드롭다운) | 내비게이션 · 웹 | 웹 헤더의 1~3단계 메뉴를 펼친다 | 모바일은 Navigation drawer | K |
| 74 | Media player | 동영상 재생 | 정보 표현 | 동영상·오디오를 재생한다(재생·멈춤·자막) | — | K |
| 75 | Menu | 메뉴(드롭다운 메뉴) | 겹침 | 누른 요소 옆에 붙어 뜨는 행동 목록. 누르면 바로 실행한다 | Select는 값을 고른다. 아래에서 오르면 Menu sheet | C S D |
| 76 | Menu button | 메뉴 버튼 | 조작 | 눌러서 Menu를 여는 버튼(글자 + ▾) | 아이콘만 있으면 Overflow menu button | C |
| 77 | Menu sheet (Action sheet) | 액션시트 | 겹침 · 시트 · 앱 | 딤 위, 아래에서 올라오는 행동 목록(수정, 삭제, 신고). 누르면 바로 실행하고, 바깥을 누르면 닫힌다 | 행동이 둘 이하이고 설명이 필요하면 Confirm. 값을 고르면 Selection dialog나 Bottom sheet | S A D |
| 78 | Modeless dialog | 모달리스 창 | 겹침 · 웹 | 떠 있는 동안에도 뒤 화면을 조작할 수 있는 창(메일 쓰기 창, 채팅 창). 딤이 없어 팝업 계열이 아니다 | 팝업은 딤으로 뒤를 막는다 | B S C |
| 79 | Multiselect | 다중 선택 목록 | 입력 | 펼친 목록에서 여러 값을 체크해 고른다 | Select는 하나만 고른다 | C S |
| 80 | Navigation drawer | 전체 메뉴(햄버거) | 내비게이션 | 옆에서 밀려 나오는 전체 메뉴 | Side panel은 내용·작업을 담는다 | K S C D |
| 81 | New window | 새 창(브라우저) | 겹침 · 웹 | 현재 브라우저 창 밖에 새 창을 띄운다(본인인증, 결제창) | 현재 창 안에 뜨는 것이 아니어서 팝업 계열이 아니다. 팝업 차단의 영향을 받는다 | B |
| 82 | No results state | 결과 없음 | 상태 | 검색·필터 결과가 없을 때 조건을 바꾸도록 안내한다 | Empty state는 데이터가 아직 없다 | C S D |
| 83 | Notification badge | 알림 배지 | 피드백 | 아이콘·탭 위의 점 또는 숫자로 새 소식·안 읽은 수를 알린다 | Badge는 상태 라벨이다 | S C K D |
| 84 | Number input | 숫자 입력 | 입력 | 숫자를 직접 넣고 위아래 버튼으로도 바꾼다 | Quantity picker는 버튼으로만 바꾼다 | C |
| 85 | Overflow menu button | 더보기(⋮) | 조작 | 자리가 모자랄 때 남는 행동을 메뉴로 숨긴다 | — | C S |
| 86 | Pagination | 쪽 번호 | 내비게이션 | 페이지 번호로 목록 쪽을 바꾼다 | 표는 Table pagination, 이어 붙이기는 Load more | K C S D |
| 87 | Password field | 비밀번호 입력 | 입력 | 글자를 가려 입력하고 보기 / 가리기를 바꾼다 | — | K C |
| 88 | Permission request | 권한 요청 창 | OS · 앱 | OS가 띄우는 위치·알림·사진 권한 창 | 서비스가 모양을 바꿀 수 없다. 서비스가 띄우는 팝업이 아니므로 Confirm과 따로 그린다 | B ⊕ |
| 89 | Popover | 팝오버 | 겹침 | 누른 요소에 붙어 떠오르는 작은 층. 정보나 짧은 조작을 담는다 | Tooltip · Contextual help · Menu의 바탕이 되는 꼴이다 | C D A |
| 90 | Progress bar | 진행 막대 | 피드백 | 진행 정도를 막대로 보인다(업로드 %). 끝을 모르는 변형도 있다 | 단계 위치는 Step indicator | C D |
| 91 | Prompt | 입력 팝업 | 겹침 · 팝업 | 딤 위 가운데 창. 값 하나를 입력받는다(이름 바꾸기, 사유 입력). 「취소」 / 「확인」 | 입력 칸이 하나다. 둘 이상이면 Form dialog. Alert · Confirm은 입력 칸이 없다 | B |
| 92 | Pull to refresh | 당겨서 새로고침 | 피드백 · 앱 | 목록 맨 위에서 당겨 새로 불러오며 위에 로딩을 보인다 | — | S ⊕ |
| 93 | Quantity picker | 수량 조절 | 입력 | −/+로 한 단계씩 바꾼다. 최소·최대에서 버튼이 꺼진다. 최소에서 −가 삭제로 바뀌는 변형 | 범위가 넓으면 Number input·Text field | K S |
| 94 | Radio | 라디오 | 입력 | 여러 개 중 하나만 고른다. 세로로 2~6개 | 6개를 넘으면 Input button으로 시트를 연다 | K C S D |
| 95 | Range slider | 범위 슬라이더 | 입력 | 손잡이 둘로 최솟값~최댓값 범위를 고른다 | Slider는 값 하나 | K C S |
| 96 | Reaction button | 반응 버튼 | 조작 | 좋아요·관심을 누르고 수를 보인다 | Toggle button은 상태만 바꾼다 | S |
| 97 | Restricted state | 권한 없음 | 상태 | 볼 권한이 없을 때 이유와 할 일(로그인, 인증)을 보인다 | 오류 때문이면 Error state | C |
| 98 | Result section | 완료 화면 | 상태 | 작업을 마친 결과와 다음 행동을 보인다(신청 완료) | — | S |
| 99 | Search bar | 검색창 | 입력 | 검색어 입력 + 지우기 + 닫기 또는 뒤로. 화면 맨 위에 둔다 | 목록 걸러내기는 Filter bar | S C D |
| 100 | Search suggestions | 최근·추천 검색어 | 정보 표현 | 검색창 아래에 최근 검색어·추천어 목록을 보인다 | Autocomplete는 입력에 따라 바뀐다 | D ⊕ |
| 101 | Segmented control | 세그먼트 컨트롤 | 입력 | 같은 콘텐츠의 보기·필터를 2~4개 중 하나로 바꾼다(조작) | Tabs는 다른 영역으로 탐색한다 | S C D A |
| 102 | Segmented text input | 나눔 입력 | 입력 | 구간마다 따로 입력하고 일부를 가린다(주민등록번호, 카드 번호) | 가릴 필요 없으면 Text field 하나로 받는다 | S |
| 103 | Select | 셀렉트 | 입력 | 눌러서 연 목록에서 값 하나를 골라 제출한다 | Menu는 행동, Radio는 2~6개를 펼쳐 비교 | K C S D |
| 104 | Select box | 선택 카드 | 입력 | 테두리 있는 카드에 제목·설명을 넣어 비교하며 고른다(하나 / 여럿) | Chip은 짧은 키워드, Radio는 설명이 짧다 | S C |
| 105 | Selection dialog | 선택 팝업 | 겹침 · 팝업 | 딤 위 가운데 창. 선택지 목록에서 값 하나를 누르면 바로 반영하고 닫는다(정렬 기준, 신고 사유) | 값을 고른다. 행동을 고르면 Menu sheet. 아래에서 오르면 Bottom sheet | A ⊕ |
| 106 | Side navigation | 사이드 메뉴 | 내비게이션 · 웹 | 웹 왼쪽에 하위 메뉴를 늘어놓는다 | — | K C S D |
| 107 | Side panel | 사이드 패널 | 겹침 · 패널 · 웹 | 옆에서 밀려 나와 맥락을 유지한 채 상세·부가 작업을 한다. 변형: 딤을 깔고 뒤를 막는 형 / 딤 없는 고정형 | 아래에서 오르면 Bottom sheet. 가운데 뜨면 팝업 | S C D |
| 108 | Skeleton | 스켈레톤 | 피드백 | 불러오는 동안 나타날 콘텐츠의 윤곽을 먼저 보인다 | Spinner는 「처리 중」만 알린다. 같이 쓰지 않는다 | C S |
| 109 | Slider | 슬라이더 | 입력 | 손잡이를 끌어 값 하나를 고른다(연속 / 단계) | 정확한 값이 중요하면 Number input | K C S D |
| 110 | Snackbar | 스낵바 | 피드백 | 아래에 잠깐 떠서 결과를 알리고 「되돌리기」·「다시 시도」 같은 행동 하나를 준다 | Toast는 행동 없이 한 줄만 보인다 | K S D A |
| 111 | Spinner | 스피너 | 피드백 | 처리 중임을 도는 원으로 알린다. 끝을 아는 변형은 원이 채워진다 | — | K C S D |
| 112 | Splash screen | 스플래시 | 상태 · 앱 | 앱을 켤 때 불러오는 동안 보이는 첫 화면 | — | K |
| 113 | Status bar | 상태바 | OS · 앱 | 화면 맨 위 시간·배터리 줄. 프레임 기본 부품 | — | ⊕ |
| 114 | Step indicator | 단계 표시 | 내비게이션 | 여러 단계 중 지금 위치와 남은 단계를 보인다 | Progress bar는 양, Breadcrumb은 계층 | K C S |
| 115 | Switch | 스위치 | 입력 | 설정을 즉시 켜고 끈다 | Checkbox는 저장해야 적용된다 | K C S D |
| 116 | Table | 표 | 정보 표현 | 행·열로 값을 비교한다 | 정렬·선택이 필요하면 Data table | K D |
| 117 | Table pagination | 표 쪽 이동 | 내비게이션 · 웹 | 표 아래에서 쪽당 행 수와 범위를 바꾼다 | Pagination은 쪽 번호를 누른다 | S C |
| 118 | Tabs | 탭 | 내비게이션 | 한 화면 안에서 서로 다른 콘텐츠 영역으로 바꿔 본다. 1차는 선 탭, 2차는 칩 탭 | Segmented control은 같은 콘텐츠의 보기만 바꾼다 | K C S D |
| 119 | Tag | 태그 | 정보 표현 | 분류 키워드. 누르면 그 조건으로 거르고, X로 푼다 | Badge는 누를 수 없다 | K C S D |
| 120 | Tag group | 메타 정보 줄 | 정보 표현 | 아이콘·글을 「·」로 이어 속성을 요약한다(3분 전 · 조회 12) | — | S |
| 121 | Text | 제목·본문 글 | 정보 표현 | 화면 제목, 섹션 제목, 본문, 보조 글. 위계(W6)를 나르는 기본 부품 | — | ⊕ |
| 122 | Text field | 한 줄 입력 | 입력 | 한 줄 글자를 넣는다. 지우기(X) 버튼 | 여러 줄이면 Textarea | K C S D |
| 123 | Text list | 글머리 목록 | 정보 표현 | 점·번호로 된 글 목록 | 누르는 목록은 List item | K C D |
| 124 | Textarea | 여러 줄 입력 | 입력 | 여러 줄 글을 넣는다. 글자 수 표시 | — | K C S D |
| 125 | Time picker | 시간 선택 | 입력 | 휠을 굴려 오전/오후 · 시 · 분을 고른다 | 날짜는 Date picker | S |
| 126 | Toast | 토스트 | 피드백 | 행동 결과를 한 줄로 잠깐 보이고 사라진다. 누를 것이 없다 | 행동이 필요하면 Snackbar | K B A |
| 127 | Toggle button | 토글 버튼 | 조작 | 눌러서 상태를 켜고 끈다(팔로우, 알림 받기) | Switch는 설정 화면의 켜기·끄기다 | S D |
| 128 | Tooltip | 툴팁 | 도움 | 길게 누르거나(앱) 마우스를 올리면(웹) 짧은 설명을 보인다. 누를 것이 없다 | 누를 것이 있으면 Contextual help | K C D |
| 129 | Tree view | 트리 | 정보 표현 · 웹 | 폴더처럼 계층을 펼치고 접는다 | 한 단계면 Accordion | C D |
| 130 | Unavailable state | 없는 콘텐츠 | 상태 | 삭제·만료·비공개된 대상을 열었을 때 그 사실과 갈 곳을 보인다 | 오류가 아니라 대상이 없다 | C ⊕ |
| 131 | Wheel picker | 휠 피커 | 입력 | 세로로 굴려 순서 있는 값을 고른다(연도, 수량) | 짧은 선택지 몇 개는 Radio·Segmented control | S |

## 목록에서 뺀 것

화면 구조나 흐름을 그리는 데 쓰지 않아서 뺐다.

| 이름 | 출처 | 뺀 이유 |
|---|---|---|
| 공식 배너, 운영기관 식별자 | K | 정부 서비스 전용 |
| 파비콘 | K | 화면 밖(브라우저 탭) |
| 건너뛰기 링크, 숨긴 콘텐츠, 음성지원(TTS), 접근 가능한 미디어 대체 수단 | K | 화면에 보이지 않거나 접근성 구현 항목 |
| 언어 변경, 화면 크기 조정 | K | Select · Menu로 그린다 |
| 스크롤 포그 | S | 시각 효과 |
| 코드 스니펫, AI 라벨, 매너온도 | C S | 특정 서비스 · 도메인 전용 |

## 출처끼리 갈리는 곳

1. **Toast와 Snackbar:** KRDS는 나눈다(토스트 = 한 줄, 행동 없음 / 스낵바 = 행동·닫기 있음). SEED와 Material은 스낵바 하나로 합친다. 목록은 KRDS대로 나눴다.
2. **팝업:** 브런치 글은 팝업을 「새 브라우저 창」으로, 모달리스를 「레이어 팝업」으로 정의한다. 국내 실무에서는 딤 위에 뜨는 창을 두루 「팝업」이라 부른다. 목록은 실무 쓰임을 따라 「팝업 = 딤 위에 뜨는 창 전체」로 정했고(W18), 브런치의 팝업은 New window(새 창)로 이름을 바꿨다.
3. **얼럿과 컨펌:** SEED는 둘을 Alert Dialog 하나로 묶고, Carbon은 Acknowledgment · Transactional · Danger로 나눈다. 브런치 글은 Alert(알림만) · Confirm(확인/취소) · Prompt(입력)로 나눈다. 목록은 브런치의 셋에 양식 · 선택 · 내용 · 공지 팝업을 더해 사용자에게서 받는 것으로 나눴다.

## 출처

- KRDS 컴포넌트: https://www.krds.go.kr/html/site/component/component_summary.html (55개 부품 페이지 전부)
- Carbon 컴포넌트: https://carbondesignsystem.com/building-blocks/core/components/overview (42개 부품 + 로딩 · 빈 상태 · 알림 · 상태 표시 패턴)
- SEED 컴포넌트: https://seed-design.io/components (llms 문서 55개 전부)
- designsystems.surf: https://designsystems.surf/components (55개 유형 전부)
- 브런치 「디자이너의 학습」: https://brunch.co.kr/magazine/study-n-grow (22편 중 UI 부품을 다룬 글 3편: 팝업과 모달의 차이, 모달의 종류, 모달리스)
- Apple HIG — Alerts · Action sheets · Popovers · Sheets: https://developer.apple.com/design/human-interface-guidelines/components
- Material 3 컴포넌트 개요: https://developer.android.com/design/ui/mobile/guides/components/material-overview
