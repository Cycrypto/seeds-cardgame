# 트럼프카드 게임 테스트 스위트

## 개요

이 디렉토리는 트럼프카드 셔플 & 뽑기 프로그램의 pytest 기반 테스트 코드를 포함합니다.
TDD(Test-Driven Development) 원칙에 따라 작성되었습니다.

## 테스트 구조

```
test/
├── __init__.py                  # 테스트 패키지 초기화
├── conftest.py                  # Pytest 설정 및 픽스처
├── test_card.py                 # Card 엔티티 테스트
├── test_enums.py                # Suit, Rank 열거형 테스트
├── test_card_factory.py         # CardFactory 테스트
├── test_deck_manager.py         # DeckManager 테스트
├── test_history_manager.py      # HistoryManager 테스트
├── test_game.py                 # Game Controller 테스트
├── test_integration.py          # 통합 테스트
├── test_edge_cases.py           # 엣지 케이스 및 예외 테스트
└── README.md                    # 이 파일
```

## 테스트 실행 방법

### 전체 테스트 실행

```bash
pytest
```

### 특정 파일 테스트 실행

```bash
pytest test/test_card.py
pytest test/test_game.py
```

### 특정 클래스 또는 함수 테스트 실행

```bash
# 특정 클래스
pytest test/test_card.py::TestCardCreation

# 특정 테스트 함수
pytest test/test_card.py::TestCardCreation::test_card_should_have_suit_rank_and_color
```

### 상세 출력으로 실행

```bash
pytest -v
```

### 실패한 테스트만 재실행

```bash
pytest --lf
```

### 커버리지 측정과 함께 실행

```bash
pytest --cov=src --cov-report=html
```

커버리지 리포트는 `htmlcov/index.html`에서 확인할 수 있습니다.

### 병렬 실행 (빠른 테스트)

```bash
pytest -n auto
```

### 마커를 사용한 선택적 실행

```bash
# 통합 테스트만 실행
pytest -m integration

# 느린 테스트 제외
pytest -m "not slow"

# 단위 테스트만 실행
pytest -m unit
```

## 테스트 카테고리

### 1. 도메인 계층 테스트 (Domain Layer Tests)
- `test_card.py`: Card 엔티티 테스트 (5개 테스트 클래스)
- `test_enums.py`: Suit, Rank 열거형 테스트 (2개 테스트 클래스)

### 2. 애플리케이션 계층 테스트 (Application Layer Tests)
- `test_card_factory.py`: 52장 카드 생성 테스트 (4개 테스트 클래스)
- `test_deck_manager.py`: 덱 관리 테스트 (8개 테스트 클래스)
- `test_history_manager.py`: 이력 관리 테스트 (10개 테스트 클래스)
- `test_game.py`: 게임 컨트롤러 테스트 (8개 테스트 클래스)

### 3. 통합 테스트 (Integration Tests)
- `test_integration.py`: 전체 시스템 통합 테스트 (5개 테스트 클래스)

### 4. 엣지 케이스 및 예외 테스트 (Edge Cases & Exception Tests)
- `test_edge_cases.py`: 경계값, 안정성 테스트 (7개 테스트 클래스)

## 픽스처 (Fixtures)

`conftest.py`에는 재사용 가능한 픽스처들이 정의되어 있습니다:

### 기본 픽스처
- `fresh_game`: 새로운 게임 인스턴스
- `started_game`: 시작된 게임 (52장 준비)
- `initialized_deck`: 초기화된 덱
- `empty_history`: 빈 히스토리

### 샘플 카드 픽스처
- `sample_cards`: 테스트용 샘플 카드들
- `all_hearts`: 하트 무늬 13장
- `all_aces`: 모든 무늬의 에이스 4장

### 게임 상태 픽스처
- `game_with_10_drawn`: 10장을 뽑은 게임
- `game_with_half_drawn`: 26장을 뽑은 게임
- `nearly_empty_game`: 5장만 남은 게임

### 사용 예시

```python
def test_example(started_game, sample_cards):
    # started_game 픽스처를 사용하여 시작된 게임으로 테스트
    card = started_game.draw_card()
    assert card is not None
```

## 헬퍼 함수

`conftest.py`에는 유용한 헬퍼 함수들이 있습니다:

- `create_game_with_n_cards_drawn(n)`: n장을 뽑은 게임 생성
- `create_history_with_specific_suits(suit_counts)`: 특정 무늬별 카드가 있는 히스토리 생성
- `assert_card_conservation(game)`: 카드 보존 법칙 검증
- `assert_suit_conservation(game)`: 무늬별 보존 법칙 검증
- `get_card_signature(card)`: 카드 고유 시그니처 반환
- `get_unique_card_count(cards)`: 고유 카드 개수 반환

## 테스트 작성 가이드라인

### Given-When-Then 패턴 사용

모든 테스트는 Given-When-Then 패턴을 따릅니다:

```python
def test_example():
    """
    Given: 게임이 시작되어 있음
    When: 카드를 한 장 뽑음
    Then: 덱의 남은 카드 수가 51이 되어야 함
    """
    # Given
    game = Game()
    game.start()

    # When
    game.draw_card()

    # Then
    assert game.deck.get_remaining_count() == 51
```

### 테스트 명명 규칙

- 테스트 함수명은 `test_`로 시작
- 서술적이고 명확한 이름 사용
- 예: `test_should_draw_card_and_decrease_count()`

### 독립성

- 각 테스트는 독립적으로 실행 가능해야 함
- 테스트 간 의존성 없음
- 픽스처를 사용하여 필요한 상태 준비

## 테스트 커버리지 목표

- **라인 커버리지**: 90% 이상
- **분기 커버리지**: 85% 이상
- **함수 커버리지**: 100%
- **중요 비즈니스 로직**: 100%

## CI/CD 통합

### GitHub Actions 예시

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.10'
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
      - name: Run tests
        run: |
          pytest --cov=src --cov-report=xml
      - name: Upload coverage
        uses: codecov/codecov-action@v2
```

## 문제 해결

### ImportError 발생 시

프로젝트 루트에서 실행하세요:

```bash
cd /Users/cycrpto/Desktop/coding-test/cardgame
pytest
```

또는 PYTHONPATH 설정:

```bash
export PYTHONPATH="${PYTHONPATH}:."
pytest
```

### 특정 테스트 디버깅

```bash
# pdb 디버거와 함께 실행
pytest --pdb

# 실패 시 즉시 중단
pytest -x

# 출력 표시
pytest -s
```

## 추가 리소스

- [Pytest 공식 문서](https://docs.pytest.org/)
- [테스트 케이스 명세](../docs/test-cases.md)
- [기능 요구사항](../docs/functional-requirements.md)
- [사용자 스토리](../docs/user-stories.md)

## 라이선스

이 테스트 코드는 TDD 학습 및 개발 목적으로 작성되었습니다.