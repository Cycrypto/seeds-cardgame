# 트럼프카드 셔플 & 뽑기 프로그램 - 개념 데이터 모델

## 1. 엔티티(Entity) 식별

### 1.1 Card (카드)
카드 한 장을 나타내는 기본 단위

**속성:**
- `suit` (무늬): ♠ 스페이드, ♥ 하트, ♦ 다이아몬드, ♣ 클로버
- `rank` (랭크): A, 2, 3, 4, 5, 6, 7, 8, 9, 10, J, Q, K
- `color` (색상): Red (하트, 다이아몬드) / Black (스페이드, 클로버)

**제약조건:**
- 각 카드는 무늬와 랭크의 조합으로 고유하게 식별됨
- 총 52개의 유일한 카드 인스턴스 존재

---

### 1.2 Deck (덱)
현재 게임에서 뽑을 수 있는 카드들의 집합

**속성:**
- `cards` (카드 목록): Card 객체들의 순서 있는 컬렉션
- `remainingCount` (남은 카드 수): 현재 덱에 남아있는 카드 수
- `isShuffled` (섞임 상태): 카드가 섞였는지 여부

**행위:**
- `initialize()`: 52장의 카드로 덱 초기화
- `shuffle()`: Fisher-Yates 알고리즘으로 카드 섞기
- `drawCard()`: 덱에서 카드 한 장 뽑기
- `drawMultiple(n)`: 덱에서 n장 뽑기
- `getRemainingCount()`: 남은 카드 수 반환
- `isEmpty()`: 덱이 비었는지 확인

**제약조건:**
- 최대 52장까지 포함 가능
- 남은 카드 수는 0 이상 52 이하
- 같은 카드가 중복되어 존재할 수 없음

---

### 1.3 DrawnCardHistory (뽑은 카드 이력)
게임 중 뽑은 카드들의 기록

**속성:**
- `drawnCards` (뽑은 카드들): Card 객체들의 순서 있는 컬렉션
- `drawOrder` (뽑은 순서): 각 카드가 뽑힌 순서 (타임스탬프 또는 인덱스)
- `totalDrawnCount` (총 뽑은 카드 수): 현재까지 뽑은 카드의 총 개수

**행위:**
- `addCard(card)`: 뽑은 카드를 이력에 추가
- `addMultiple(cards)`: 여러 카드를 이력에 추가
- `clear()`: 이력 초기화
- `getHistory()`: 전체 이력 반환
- `filterBySuit(suit)`: 특정 무늬로 필터링
- `filterByRank(rank)`: 특정 랭크로 필터링

**제약조건:**
- 최대 52장까지 저장 가능
- 뽑은 순서가 보존되어야 함

---

### 1.4 Game (게임)
전체 게임 세션을 관리하는 컨트롤러

**속성:**
- `deck`: Deck 인스턴스
- `history`: DrawnCardHistory 인스턴스
- `sessionCount` (세션 카운트): 게임 재시작 횟수
- `currentState` (현재 상태): INITIALIZED, PLAYING, FINISHED

**행위:**
- `start()`: 게임 시작 (덱 초기화 및 섞기)
- `restart()`: 게임 재시작 (모든 상태 리셋)
- `drawCard()`: 카드 한 장 뽑기 (덱에서 뽑고 히스토리에 추가)
- `drawMultipleCards(n)`: 여러 장 뽑기
- `shuffleDeck()`: 덱 섞기
- `getStatistics()`: 게임 통계 반환

**제약조건:**
- 게임 시작 시 자동으로 카드 섞기
- 덱이 비어있을 때 뽑기 시도 시 에러 처리

---

---

## 2. 엔티티 관계도 (ER Diagram)

```
┌─────────────────┐
│     Game        │
│ (게임 세션)      │
└────────┬────────┘
         │
         │ 1:1
         │
    ┌────┴────┐
    │         │
    ▼         ▼
┌──────────┐ ┌──────────────────┐
│   Deck   │ │ DrawnCardHistory │
│  (덱)    │ │  (뽑은 카드 이력) │
└────┬─────┘ └────┬─────────────┘
     │            │
     │ 0..52      │ 0..52
     │            │
     └─────┬──────┘
           │
           ▼
      ┌────────┐
      │  Card  │
      │ (카드)  │
      └────────┘
```

**관계 설명:**
- Game은 1개의 Deck과 1개의 DrawnCardHistory를 포함 (1:1 관계)
- Deck은 0~52개의 Card를 포함 (1:N 관계)
- DrawnCardHistory는 0~52개의 Card를 참조 (1:N 관계)

---

## 3. 데이터 타입 및 값 도메인

### 3.1 Suit (무늬) - Enumeration
```
SPADE    (♠ 스페이드)   - Black
HEART    (♥ 하트)      - Red
DIAMOND  (♦ 다이아몬드) - Red
CLUB     (♣ 클로버)    - Black
```

### 3.2 Rank (랭크) - Enumeration
```
ACE   (A)
TWO   (2)
THREE (3)
FOUR  (4)
FIVE  (5)
SIX   (6)
SEVEN (7)
EIGHT (8)
NINE  (9)
TEN   (10)
JACK  (J)
QUEEN (Q)
KING  (K)
```

### 3.3 Color (색상) - Enumeration
```
RED   (빨강)
BLACK (검정)
```

### 3.4 GameState (게임 상태) - Enumeration
```
INITIALIZED (초기화됨)
PLAYING     (진행 중)
FINISHED    (종료됨)
```

---

## 4. 핵심 데이터 흐름

### 4.1 게임 시작 흐름
```
1. Game.start() 호출
2. Deck.initialize() → 52장의 Card 생성
3. Deck.shuffle() → 카드 무작위 섞기
4. DrawnCardHistory 초기화
5. GameState = PLAYING
```

### 4.2 카드 뽑기 흐름
```
1. Game.drawCard() 호출
2. Deck.isEmpty() 확인
3. Deck.drawCard() → Card 반환 및 덱에서 제거
4. DrawnCardHistory.addCard(card) → 이력에 추가
5. Deck.remainingCount 감소
```

### 4.3 게임 재시작 흐름
```
1. Game.restart() 호출
2. Deck.initialize() → 52장 복원
3. Deck.shuffle() → 재섞기
4. DrawnCardHistory.clear() → 이력 초기화
5. sessionCount 증가
```

---

## 5. 데이터 무결성 제약조건

### 5.1 비즈니스 규칙
1. **카드 고유성**: 동일한 (무늬, 랭크) 조합의 카드가 덱과 이력에 동시에 존재할 수 없음
2. **카드 보존 법칙**: Deck.remainingCount + History.totalDrawnCount = 52 (항상)
3. **순서 보존**: DrawnCardHistory는 뽑은 순서를 반드시 보존해야 함
4. **음수 방지**: remainingCount는 절대 음수가 될 수 없음
5. **상한선**: 뽑은 카드 수는 최대 52장을 초과할 수 없음

### 5.2 유효성 검사
1. **카드 뽑기 전**: `remainingCount > 0` 확인
2. **여러 장 뽑기**: `n > 0 AND n <= remainingCount` 확인
3. **덱 초기화**: 정확히 52장 (4무늬 × 13랭크) 생성 확인
4. **중복 검사**: 덱 내 중복 카드 없음 확인

---

## 6. 향후 확장 고려사항

### 6.1 추가 가능한 엔티티
- **Player**: 멀티 플레이어 지원 시
- **Hand**: 플레이어의 손패 관리
- **GameSettings**: 게임 설정 (조커 포함 여부, 덱 수 등)
- **SavedGame**: 게임 상태 저장/불러오기

### 6.2 확장 가능한 속성
- Card에 `value` (게임별 점수) 추가
- Deck에 `deckCount` (여러 덱 사용) 추가
- Game에 `timestamp` (게임 시작/종료 시간) 추가
- History에 `metadata` (각 뽑기의 부가 정보) 추가

---

## 7. 계산형 데이터 (Statistics)

통계(Statistics)는 별도의 엔티티가 아닌, Game에서 필요 시 Deck과 DrawnCardHistory의 현재 상태를 기반으로 계산하는 값입니다.

**계산 가능한 통계 정보:**
- `totalDrawnCount`: History.totalDrawnCount에서 직접 조회
- `drawnBySuit`: History.drawnCards를 무늬별로 그룹화하여 계산
- `remainingBySuit`: Deck.cards를 무늬별로 그룹화하여 계산
- `sessionCount`: Game.sessionCount에서 직접 조회

**구현 예시:**
```
Game.getStatistics() {
  return {
    totalDrawnCount: this.history.totalDrawnCount,
    drawnBySuit: calculateBySuit(this.history.drawnCards),
    remainingBySuit: calculateBySuit(this.deck.cards),
    sessionCount: this.sessionCount
  }
}
```

---

## 8. 데이터 모델 요약

| 엔티티 | 주요 역할 | 인스턴스 수 | 라이프사이클 |
|--------|----------|------------|-------------|
| Card | 카드 기본 단위 | 52개 (고정) | 게임 전체 |
| Deck | 뽑을 카드 관리 | 1개 | 게임 세션 |
| DrawnCardHistory | 뽑은 카드 기록 | 1개 | 게임 세션 |
| Game | 게임 전체 제어 | 1개 | 애플리케이션 |

이 개념 데이터 모델은 사용자 스토리와 기능 요구사항을 충족하며, 향후 확장 가능한 구조를 제공합니다.
