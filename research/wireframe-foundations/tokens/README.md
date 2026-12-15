# 와이어프레임 부품 토큰

피그마 파일 「와이어프레임 부품 v2」(`zJBeOEvExpsMXobHn8tEj3`)의 변수 · 스타일 · 부품 · 아이콘을 파일로 옮긴 것이다(W17). 2026-12-15에 피그마에서 읽어 만들었다. 피그마가 원본이고, 피그마를 고치면 이 파일도 다시 뽑는다.

## 파일

| 파일 | 담은 것 | 피그마에서 온 곳 |
|---|---|---|
| `color.tokens.json` | 기본 색(gray 0–1000 · red 50–900 · black/alpha-50)과 쓰임 색(bg · text · border · icon). 쓰임 색은 기본 색을 참조한다. | 변수 모음 Primitives · Color |
| `space.tokens.json` | 간격 `space/0–64`, 모서리 `radius/0–16 · full` | 변수 모음 Space |
| `typography.app.tokens.json` · `typography.app-senior.tokens.json` · `typography.web.tokens.json` | 글자 크기 · 줄 높이 · 글꼴, 아이콘 크기(`icon-size/sm–xl`). 모드마다 한 파일 | 변수 모음 Typography의 세 모드 |
| `layout.mobile.tokens.json` · `layout.tablet-fold.tokens.json` · `layout.web.tokens.json` | 단 수 · 양옆 여백 · 홈, 여백(`padding/…`) · 간격(`gap/…`). 모드마다 한 파일 | 변수 모음 Layout의 세 모드 |
| `text-styles.tokens.json` | 글자 스타일 11개(Display · Title 1–3 · Body 1–2 · Label · Caption). 크기 · 줄 높이 · 글꼴은 Typography 변수를 참조한다. | 글자 스타일 |
| `layout-grids.json` | 격자 스타일 3개(Mobile 4단 · Tablet · Fold 8단 · Web 12단) | 격자 스타일 `Layout/…` |
| `icons/line/*.svg` · `icons/fill/*.svg` · `icons/index.json` | 24px 아이콘 105종 × 2벌. 색은 `currentColor`로 바꿔 두었다(피그마에서는 `icon/default`). | 「1 기초」 페이지 `Icon/Line/…` · `Icon/Fill/…` |
| `components/*.json` | 부품 132개(컴포넌트 세트와 단독 컴포넌트). 페이지마다 한 파일 | 「2 영역 · OS」 – 「9 상태」 페이지 |

## 형식

- `*.tokens.json`은 W3C Design Tokens 형식(DTCG)이다. 참조는 `{space.20}`처럼 쓰고, 크기는 `{"value": 16, "unit": "px"}`로 쓴다.
- 파일 사이에 참조가 있다. 쓰임 색은 같은 파일 안을, `layout.*`은 `space.tokens.json`을, `text-styles`는 `typography.*` 한 벌을 함께 읽어야 풀린다.
- 모드는 파일을 나눠 담는다. 앱은 `typography.app` + `layout.mobile`, 고령자 친화 앱은 `typography.app-senior` + `layout.mobile`, 웹은 `typography.web` + `layout.web`을 함께 쓴다.
- `text-styles`의 `lineHeight`는 배수가 아니라 px 값인 `line-height/…` 변수를 참조한다. 피그마 글자 스타일이 px 줄 높이를 쓰기 때문이다.
- `$extensions.com.figma.scopes`는 피그마 변수를 어느 속성에 쓸 수 있는지다. 피그마로 다시 들일 때 쓴다.

## 부품 파일 읽는 법

`components/*.json`의 부품 하나는 이름 · 피그마 ID · 설명(`desc`, 「무엇 — 쓰임 / 가르는 기준: …」) · 속성(`props`)을 갖고, 세트는 `variants`에 변형마다, 단독 부품은 `tree`에 층 구조를 담는다. 층 하나의 키는 아래와 같다.

| 키 | 뜻 |
|---|---|
| `t` · `n` | 층 종류(FRAME · TEXT · INSTANCE …) · 층 이름 |
| `w` · `h` · `x` · `y` | 크기와 위치(px). 위치는 오토 레이아웃 밖에 놓인 층에만 적는다. |
| `lay` | 오토 레이아웃. `m` 방향, `pad` 위 · 오른쪽 · 아래 · 왼쪽 여백, `gap` 간격, `main` · `cross` 정렬, `sz` 가로 · 세로 크기 방식(FIXED · HUG · FILL) |
| `sz` | 오토 레이아웃 안 층의 가로 · 세로 크기 방식 |
| `var` | 속성에 연결된 변수 이름(여백 · 간격 · 모서리 · 크기) |
| `fill` · `stroke` · `sw` · `dash` | 채움 · 선 · 선 두께 · 점선. `$`로 시작하면 연결된 색 변수다(`$bg/page`). |
| `r` | 모서리 반지름. 네 값이면 왼쪽 위부터 시계 방향 |
| `txt` · `ts` · `align` · `deco` | 글자 · 글자 스타일 · 가로 정렬 · 밑줄 |
| `of` | 인스턴스가 가리키는 부품(`세트 / 변형`). 아이콘 인스턴스는 안쪽을 적지 않는다. |
| `hidden` · `op` | 숨김 · 불투명도 |

벡터 층(말풍선 꼬리 등)은 크기만 적고 패스는 적지 않는다.
