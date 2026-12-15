# Plan It Wright

한국어 글과 기획을 다듬고, 흐름과 화면의 뼈대를 잡은 뒤 최종 산출물로 만드는 AI 에이전트 스킬입니다.

그럴듯한 표현, 장식용 도식, 반복되는 카드 UI를 덜어내는 것만으로는 부족합니다. **독자가 무엇을 이해하고, 결정하고, 실행해야 하는지**부터 정합니다. 문장과 구조를 먼저 검토하고, 그레이스케일로 정보 위계를 확인한 다음 시각 디자인과 상호작용을 입힙니다.

## 무엇을 하나요?

| 작업 | 스킬이 확인하는 것 | 결과 |
| --- | --- | --- |
| 한국어 글쓰기·퇴고 | 주어와 서술어, 정보 순서, 번역투, 근거, 독자의 행동 | 수정본과 필요한 편집 이유 |
| 기획서 | 문제와 해결책의 구분, 선택지, 범위, 검증 방법 | 판단할 수 있는 기획서 |
| 플로우차트 | 조건, 책임 주체, 실패·취소·재시도, 종료 | 편집 가능한 흐름 원본 |
| PPT 뼈대 | 장표별 주장, 근거, 읽기 순서, 그리드 | 그레이스케일 스토리보드 |
| GUI 와이어프레임 | 사용자 과업, 정보 위계, 입력·오류·복구 | 주요 상태가 연결된 화면 설계 |
| 최종 제작·프로토타입 | 구조 보존, 실제 콘텐츠, 상호작용, 전달 품질 | 편집 가능한 산출물과 검수 기록 |

한국어 규범 사전이나 특정 회사의 디자인 시스템을 대체하지 않습니다. 여기의 문체와 수치는 시작을 돕는 편집·설계 기준입니다. 사용자가 정한 문체, 브랜드, 플랫폼 제약을 우선합니다.

## 설치

이 저장소를 내려받은 뒤 `skills/plan-it-wright` 폴더 전체를 사용하는 에이전트의 스킬 디렉터리에 복사합니다. `SKILL.md`만 복사하면 참조 자료와 서식이 빠집니다.

Codex의 기본 사용자 스킬 경로에 복사하는 예시입니다. 이미 같은 이름의 스킬이 있다면 먼저 변경 내용을 비교하세요. 아래 명령은 기존 폴더가 있으면 중단합니다. 별도 `CODEX_HOME`을 쓰는 환경은 목적지를 해당 경로의 `skills`로 바꾸세요.

```powershell
git clone https://github.com/cwok-dev/plan_it_wright.git
Set-Location plan_it_wright
$skillDestination = Join-Path $HOME '.codex/skills/plan-it-wright'
if (Test-Path -LiteralPath $skillDestination) { throw '기존 스킬을 먼저 확인하세요.' }
New-Item -ItemType Directory -Force -Path (Split-Path $skillDestination) | Out-Null
Copy-Item -LiteralPath './skills/plan-it-wright' -Destination $skillDestination -Recurse
```

```bash
git clone https://github.com/cwok-dev/plan_it_wright.git
cd plan_it_wright
skill_destination="${CODEX_HOME:-$HOME/.codex}/skills/plan-it-wright"
if [ -e "$skill_destination" ]; then
  printf '%s\n' '기존 스킬을 먼저 확인하세요.'
else
  mkdir -p "$(dirname "$skill_destination")"
  cp -R skills/plan-it-wright "$skill_destination"
fi
```

다른 에이전트에서는 해당 도구가 지원하는 스킬 경로와 호출 방식에 맞춰 사용하세요. 핵심 지침은 Markdown이며, 특정 유료 플러그인을 요구하지 않습니다. PPTX 생성·디자인 편집·브라우저 실행은 작업 환경에서 제공하는 도구가 필요합니다.

## 사용 예

```text
$plan-it-wright
이 기획서를 제품팀이 구현 범위를 결정할 수 있게 고쳐줘.
근거 없는 수치는 만들지 말고, 빠진 결정은 따로 표시해줘.
```

```text
$plan-it-wright
회의실 예약 서비스의 사용자 흐름과 와이어프레임을 만들어줘.
중복 예약, 빈 결과, 전송 실패와 재시도까지 포함해줘.
```

```text
$plan-it-wright
이 내용을 임원 보고용 8장 PPT로 만들어줘.
먼저 그레이스케일 그리드 뼈대를 잡고, 이어서 최종본까지 완성해줘.
```

```text
$plan-it-wright
첨부한 화면의 기능은 유지하면서 정보 위계와 한국어 문구를 다듬어줘.
핵심 과업을 수행할 수 있는 프로토타입까지 만들어줘.
```

짧은 문장 수정에 전체 제작 절차를 적용하지 않습니다. 반대로 최종 산출물을 요청했다면 뼈대에서 작업을 끝내지 않습니다. 사용자가 중간 검토를 요청한 경우에만 해당 지점에서 멈춥니다.

## 읽어보기

- [스킬 진입점](skills/plan-it-wright/SKILL.md)
- [한국어 문장과 편집 예시](skills/plan-it-wright/references/korean-writing.md)
- [기획서 작성](skills/plan-it-wright/references/planning.md)
- [플로우차트 작성](skills/plan-it-wright/references/flowcharts.md)
- [PPT 그리드와 스토리보드](skills/plan-it-wright/references/slides.md)
- [와이어프레임: 장 · 흐름 · 상태](skills/plan-it-wright/references/wireframes.md)
- [와이어프레임 부품 목록](skills/plan-it-wright/references/wireframe-parts.md)과 [부품 세트](skills/plan-it-wright/assets/wireframe-kit/README.md)
- [최종 제작과 프로토타이핑](skills/plan-it-wright/references/production.md)
- [회의실 예약: 기획부터 프로토타입 명세까지](skills/plan-it-wright/references/worked-example.md)
- [수동 평가 시나리오](evals/scenarios.md)

## 기여와 검증

실제로 실패한 요청, 기대한 결과, 수정 전후를 함께 제안해 주세요. 취향 차이를 보편적인 금지 규칙으로 만들기보다 어떤 독자와 상황에서 문제가 생기는지 설명해 주세요. 공유할 수 없는 원문과 개인정보는 예시에서 제거해 주세요.

```bash
python scripts/validate_repo.py
```

이 명령은 패키지 구조, 상대 링크와 기본 메타데이터를 검사합니다. 문장의 자연스러움이나 설계의 유용성을 자동으로 보증하지 않습니다. 내용 변경 후에는 [평가 시나리오](evals/scenarios.md)로 실제 결과도 확인하세요.

MIT 라이선스로 배포합니다. 자유롭게 수정하고 공유할 수 있습니다. 자세한 조건은 [LICENSE](LICENSE)를 확인하세요.
