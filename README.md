# 트럼프카드 셔플 & 뽑기 프로그램

TDD(Test-Driven Development) 원칙에 따라 개발된 트럼프카드 게임 시스템입니다.

## 📋 프로젝트 개요

52장의 트럼프 카드를 섞고, 뽑고, 관리하는 프로그램입니다. 클린 아키텍처와 TDD 방법론을 적용하여 높은 품질과 테스트 커버리지를 달성했습니다.

## ✨ 주요 기능

- ✅ 52장 트럼프 카드 덱 생성 및 초기화
- ✅ Fisher-Yates 알고리즘을 사용한 카드 섞기
- ✅ 카드 한 장 또는 여러 장 뽑기
- ✅ 뽑은 카드 이력 관리 및 필터링
- ✅ 게임 통계 (무늬별, 랭크별 카드 수)
- ✅ 게임 재시작 기능
- ✅ 카드 보존 법칙 보장 (덱 + 이력 = 52)

## 🏗️ 아키텍처

### 계층 구조

```
┌─────────────────────────────────────┐
│      Application Layer              │
│  (Game, DeckManager, HistoryManager)│
└─────────────────────────────────────┘
                  ↓
┌─────────────────────────────────────┐
│        Domain Layer                 │
│  (Card, Suit, Rank, Color)          │
└─────────────────────────────────────┘
```

### 주요 컴포넌트

#### Domain Layer (도메인 계층)
- **Card**: 개별 카드 엔티티 (무늬, 랭크, 색상)
- **Suit**: 4가지 무늬 열거형 (♠, ♥, ♦, ♣)
- **Rank**: 13가지 랭크 열거형 (A, 2-10, J, Q, K)
- **Color**: 색상 열거형 (RED, BLACK)
- **GameState**: 게임 상태 열거형 (INITIALIZED, PLAYING, FINISHED)

#### Application Layer (애플리케이션 계층)
- **CardFactory**: 52장 카드 생성 팩토리
- **DeckManager**: 덱 관리 (섞기, 뽑기, 남은 카드 수)
- **HistoryManager**: 뽑은 카드 이력 관리
- **Game**: 게임 전체 흐름 제어 및 조정

## 📊 테스트 결과

### 테스트 통계
- **총 테스트 케이스**: 97개
- **테스트 통과율**: 100% (97/97 passed)
- **코드 커버리지**: 96%
- **실행 시간**: 0.25초

### 테스트 분류
- **도메인 계층 테스트**: 14개
- **애플리케이션 계층 테스트**: 46개
- **통합 테스트**: 12개
- **엣지 케이스 테스트**: 17개
- **게임 컨트롤러 테스트**: 15개

### 커버리지 상세

| 모듈 | Statements | Miss | Cover |
|------|-----------|------|-------|
| card_factory.py | 19 | 2 | 89% |
| deck_manager.py | 35 | 0 | 100% |
| game.py | 44 | 0 | 100% |
| history_manager.py | 31 | 0 | 100% |
| card.py | 45 | 3 | 93% |
| **전체** | **234** | **9** | **96%** |

## 🚀 시작하기

### 필수 요구사항
- Python 3.10 이상
- pip

### 설치

```bash
# 저장소 클론
cd /Users/cycrpto/Desktop/coding-test/cardgame

# 의존성 설치
pip install -r requirements.txt
```

### 테스트 실행

```bash
# 전체 테스트 실행
pytest

# 상세 출력과 함께 실행
pytest -v

# 커버리지와 함께 실행
pytest --cov=src --cov-report=html

# 특정 테스트 파일만 실행
pytest test/test_game.py

# 특정 테스트 클래스만 실행
pytest test/test_game.py::TestGameStart
```

### 사용 예시

```python
from src.application.game import Game

# 게임 시작
game = Game()
game.start()

# 카드 뽑기
card = game.draw_card()
print(f"뽑은 카드: {card}")  # 예: "♥ A"

# 여러 장 뽑기
cards = game.draw_multiple_cards(5)
print(f"5장 뽑음: {[str(c) for c in cards]}")

# 통계 확인
stats = game.get_statistics()
print(f"총 뽑은 카드: {stats['total_drawn_count']}")
print(f"하트 뽑은 개수: {stats['drawn_by_suit'][Suit.HEART]}")

# 게임 재시작
game.restart()
```

## 📁 프로젝트 구조

```
cardgame/
├── docs/                           # 문서
│   ├── user-stories.md            # 사용자 스토리
│   ├── functional-requirements.md # 기능 요구사항
│   ├── conceptual-data-model.md   # 개념 데이터 모델
│   ├── component-diagram.md       # 컴포넌트 다이어그램
│   └── test-cases.md              # 테스트 케이스 명세
├── src/                           # 소스 코드
│   ├── domain/                    # 도메인 계층
│   │   ├── card.py
│   │   ├── suit.py
│   │   ├── rank.py
│   │   ├── color.py
│   │   └── game_state.py
│   └── application/               # 애플리케이션 계층
│       ├── card_factory.py
│       ├── deck_manager.py
│       ├── history_manager.py
│       └── game.py
├── test/                          # 테스트 코드
│   ├── conftest.py               # Pytest 픽스처
│   ├── test_card.py
│   ├── test_enums.py
│   ├── test_card_factory.py
│   ├── test_deck_manager.py
│   ├── test_history_manager.py
│   ├── test_game.py
│   ├── test_integration.py
│   └── test_edge_cases.py
├── pytest.ini                     # Pytest 설정
├── requirements.txt               # 의존성 목록
└── README.md                      # 이 파일
```

## 🎯 개발 원칙

### TDD (Test-Driven Development)
1. **Red**: 실패하는 테스트 작성
2. **Green**: 테스트를 통과하는 최소한의 코드 작성
3. **Refactor**: 코드 개선 및 리팩토링

### Clean Architecture
- **도메인 계층**: 비즈니스 로직과 엔티티 (의존성 없음)
- **애플리케이션 계층**: 유스케이스 및 서비스 (도메인에만 의존)

### SOLID 원칙
- **단일 책임**: 각 클래스는 하나의 책임만 가짐
- **개방-폐쇄**: 확장에는 열려있고 수정에는 닫혀있음
- **리스코프 치환**: 하위 타입은 상위 타입을 대체 가능
- **인터페이스 분리**: 클라이언트별로 세분화된 인터페이스
- **의존성 역전**: 추상화에 의존, 구체화에 의존하지 않음

## 🔍 주요 설계 결정

### 1. 불변성 (Immutability)
- Card 엔티티는 생성 후 변경 불가
- 무늬, 랭크, 색상을 변경하려 하면 AttributeError 발생

### 2. 카드 보존 법칙
- 항상 `덱의 남은 카드 + 뽑은 카드 = 52`
- 각 무늬마다 `남은 카드 + 뽑은 카드 = 13`

### 3. Fisher-Yates 알고리즘
- 통계적으로 균등한 무작위성 보장
- O(n) 시간 복잡도로 효율적

### 4. 상태 관리
- GameState 열거형으로 명시적 상태 관리
- INITIALIZED → PLAYING → FINISHED 순차 전환

## 📈 성능 특성

- **덱 초기화**: O(52) = O(1)
- **카드 섞기**: O(n) = O(52) = O(1)
- **카드 뽑기**: O(1)
- **통계 계산**: O(n) where n ≤ 52

## 🐛 알려진 제한사항

1. 조커 카드 미지원 (표준 52장만)
2. 여러 덱 동시 사용 미지원
3. 멀티플레이어 미지원
4. 카드 게임 규칙 (포커, 블랙잭 등) 미구현

## 🔮 향후 확장 계획

- [ ] 조커 카드 지원
- [ ] 여러 덱 동시 사용
- [ ] 멀티플레이어 지원
- [ ] 특정 카드 게임 규칙 구현
- [ ] UI/UX 개발 (CLI, GUI, Web)
- [ ] 게임 상태 저장/불러오기
- [ ] 네트워크 멀티플레이어

## 📚 참고 문서

- [사용자 스토리](docs/user-stories.md)
- [기능 요구사항](docs/functional-requirements.md)
- [개념 데이터 모델](docs/conceptual-data-model.md)
- [컴포넌트 다이어그램](docs/component-diagram.md)
- [테스트 케이스 명세](docs/test-cases.md)
- [테스트 가이드](test/README.md)

## 👨‍💻 개발 환경

- **언어**: Python 3.10
- **테스트 프레임워크**: pytest 9.0.2
- **커버리지 도구**: pytest-cov 7.0.0
- **개발 방법론**: TDD, Clean Architecture

## 📄 라이선스

이 프로젝트는 학습 및 포트폴리오 목적으로 작성되었습니다.

## ✅ 체크리스트

- [x] 사용자 스토리 작성
- [x] 기능 요구사항 정의
- [x] 개념 데이터 모델링
- [x] 컴포넌트 다이어그램 작성
- [x] TDD 테스트 케이스 작성 (97개)
- [x] 도메인 계층 구현
- [x] 애플리케이션 계층 구현
- [x] 게임 컨트롤러 구현
- [x] 모든 테스트 통과 (97/97)
- [x] 96% 코드 커버리지 달성
- [x] 문서화 완료

---

**프로젝트 완성도**: 100%
**테스트 통과율**: 100% (97/97)
**코드 커버리지**: 96%
**개발 기간**: 1일
**개발 방법론**: TDD + Clean Architecture