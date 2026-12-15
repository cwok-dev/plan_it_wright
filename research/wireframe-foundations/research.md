# 와이어프레임 기초 조사 (2026-12-14)

기존 규칙(`storyboard-planning`)과 상관없이 바깥 자료만으로 정리했다.

## 1. 정의

와이어프레임은 화면에 무엇이 어디에 놓이는지를 정하는 뼈대 설계도다. 시각 디자인과 코드 작업에 들어가기 전에 페이지나 화면의 구조를 그리며, 위계·내비게이션·주요 요소의 자리를 다룬다.

- 흔히 건축 청사진에 빗댄다. 청사진이 시공자에게 설계를 어떻게 지을지 알려 주듯, 와이어프레임은 화면을 어떻게 만들지 알려 준다.
- 일부러 상세를 뺀다. 색, 글꼴, 이미지를 넣지 않고 회색조와 대체 상자(placeholder)로 그린다. 그래야 보는 사람이 생김새가 아니라 배치와 구조에 집중한다.
- 이론적인 자리는 Jesse James Garrett의 UX 5계층에서 골격면(skeleton plane)이다. 바로 위의 구조면(structure)이 "제품이 어떻게 작동하는가"를 정한다면, 골격면은 "그 기능이 어떤 형태를 띠는가"를 정한다. 예를 들어 메뉴 범주를 무엇으로 나눌지는 구조면에서 정하고, 그 메뉴를 화면 어디에 둘지는 골격면에서 정한다.

## 2. 목적

1. 구조 합의를 일찍 받는다. 화면 구조와 요소 배치를 놓고 기획·디자인·개발이 초기에 합의한다.
2. 구조 오류를 싸게 잡는다. 코드나 시각 디자인이 들어가기 전에 고치면 비용이 적게 든다.
3. 시선을 구조에 묶는다. 생김새를 빼서 "예쁜가"가 아니라 "이 자리, 이 순서가 맞나"를 논의하게 한다.
4. 다음 단계의 기준이 된다. 디자이너는 이 위에 시각 디자인을 입히고, 개발자는 요소의 위치와 역할을 읽는다.

## 3. 구성 요소

| 구성 요소 | 무엇을 정하나 |
|---|---|
| 레이아웃·구조 | 헤더, 이미지, 텍스트 블록, 버튼 같은 요소가 놓이는 자리 |
| 콘텐츠 위계 | 무엇이 가장 중요하고 시선이 어디로 먼저 가는지 |
| 내비게이션 | 사용자가 다른 화면으로 어떻게 이동하는지 |
| 인터페이스 요소 | 버튼, 입력창, 선택 상자처럼 사용자가 조작하는 요소 |
| 정보 표현 | 정보를 어떤 묶음과 형태(목록, 표, 카드 등)로 보여 줄지 |
| 주석(annotation) | 그림만으로 드러나지 않는 동작 방식, 조건부 로직, 콘텐츠 규칙, 설계 이유 |
| 상태 | 로딩, 빈 화면, 오류, 넘치는 콘텐츠 같은 극단적인 경우 |

인터페이스 요소, 내비게이션, 정보 표현의 세 갈래는 Garrett가 골격면을 나눈 interface / navigation / information design에 해당한다. 주석과 상태는 필수로 보는 자료와 선택으로 보는 자료가 갈린다.

## 4. 주변 산출물과의 경계

| | 다루는 것 | 충실도 | 동작 |
|---|---|---|---|
| 와이어프레임 | 구조, 배치 | 주로 낮음(높게 그리기도 함) | 정적 |
| 목업 | 시각 디자인(색, 타이포, 브랜드) | 중간~높음 | 정적 |
| 프로토타입 | 상호작용, 전환 | 낮음~높음 | 동작함 |
| 와이어플로(NN/g) | 와이어 장 + 장 사이 흐름 | 와이어와 같음 | 흐름을 화살표로 표시 |
| 스토리보드(국내 실무) | 와이어 + 기능 설명·정책·예외 디스크립션 | 와이어와 같음 | 정적 |

- 와이어플로: 앱처럼 사용자 행동에 따라 화면이 바뀌는 제품에서는 와이어 장만으로 흐름을 표현하기 어렵고, 플로차트만으로는 화면 맥락을 보여 줄 수 없다. NN/g는 둘을 합친 형식을 와이어플로라고 부른다.
- 국내 실무 용어: 와이어프레임을 "구조 합의용 초기 산출물"로, 스토리보드를 "와이어에 디스크립션을 붙인 최종 작업 지침서"로 나누어 부르는 경우가 많다.
- 저충실도 프로토타입은 "디지털 와이어프레임을 클릭할 수 있게 만든 것"으로 설명된다.

## 5. 자료 사이에서 갈리는 지점

1. 충실도: 저충실도만 와이어로 보는 자료가 있고, 고충실도 와이어도 인정하는 자료가 있다.
2. 주석: 와이어의 일부로 보는 쪽과 스토리보드(디스크립션)의 몫으로 보는 쪽으로 나뉜다.
3. 상태: "모든 상태를 그려라"는 쪽과 "주석으로 설명하라"는 쪽으로 나뉜다.
4. 흐름: 와이어는 한 장 단위라고 보는 쪽과, 앱에서는 장 사이 흐름까지 그려야 한다는 쪽(와이어플로)으로 나뉜다.

결정은 `decisions.md`에 적는다.

## 한계

NN/g의 와이어프레임 정의 글은 원문을 찾지 못했다. NN/g에서 확인한 것은 와이어플로 글뿐이다. 일부 내용은 검색 요약과 대학 강의 페이지를 거친 2차 자료이고, Garrett의 정확한 문구는 책 6장 원문으로 확인해야 한다.

## 출처

- IxDF — Wireframing: https://ixdf.org/literature/topics/wireframing
- Coursera — What Is a Wireframe?: https://www.coursera.org/articles/wireframe
- Slickplan — Creating wireframes: https://slickplan.com/blog/creating-wireframes
- Lucidchart — What is a wireframe: https://www.lucidchart.com/blog/what-is-a-wireframe
- Adobe XD — Wireframe design definition: https://xd.adobe.com/ideas/process/wireframing/wireframe-design-definition
- O'Reilly — UX for Beginners, Ch.57: https://oreilly.com/library/view/ux-for-beginners/9781491912676/ch57.html
- O'Reilly — Elements of UX, Ch.6 The Skeleton Plane: https://www.oreilly.com/library/view/the-elements-of/9780321688651/ch06.html
- NN/g — Wireflows: https://www.nngroup.com/articles/wireflows/
- Sketch — Wireframe vs mockup vs prototype: https://www.sketch.com/blog/wireframe-vs-mockup-vs-prototype/
- Balsamiq — Wireframe vs mockup vs prototype: https://balsamiq.com/blog/wireframe-vs-mockup-vs-prototype/
- Uxcel — Wireframe annotations & documentation: https://uxcel.com/lessons/wireframes-annotations--documentation-187
- Balsamiq — Empty states & error screens: https://balsamiq.com/examples/product-app/empty-states-error-screens/
- IT위키 — 스토리보드: https://www.itwiki.kr/w/%EC%8A%A4%ED%86%A0%EB%A6%AC%EB%B3%B4%EB%93%9C
- 이랜서 — 와이어프레임 작성법: https://www.elancer.co.kr/blog/detail/755
