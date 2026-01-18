# 트럼프카드 셔플 & 뽑기 프로그램 - TDD 테스트 케이스

## 목차
1. [도메인 계층 테스트](#1-도메인-계층-테스트)
2. [애플리케이션 계층 테스트](#2-애플리케이션-계층-테스트)
3. [통합 테스트](#3-통합-테스트)
4. [엣지 케이스 및 예외 테스트](#4-엣지-케이스-및-예외-테스트)

---

## 1. 도메인 계층 테스트

### 1.1 Card Entity 테스트

#### TC-CARD-001: 카드 생성 테스트
**목적**: 카드 객체가 올바르게 생성되는지 검증

**Given**: 무늬가 "HEART"이고 랭크가 "ACE"인 카드를 생성하려고 함
**When**: 새로운 카드 객체를 생성함
**Then**:
- 카드의 무늬는 "HEART"여야 함
- 카드의 랭크는 "ACE"여야 함
- 카드의 색상은 "RED"여야 함

**테스트 코드 예시**:
```javascript
test('카드는 무늬, 랭크, 색상 속성을 가져야 한다', () => {
  const card = new Card(Suit.HEART, Rank.ACE);

  expect(card.suit).toBe(Suit.HEART);
  expect(card.rank).toBe(Rank.ACE);
  expect(card.color).toBe(Color.RED);
});
```

---

#### TC-CARD-002: 카드 색상 자동 할당 테스트
**목적**: 무늬에 따라 색상이 자동으로 올바르게 할당되는지 검증

**Given**: 각 무늬의 카드를 생성하려고 함
**When**: SPADE, HEART, DIAMOND, CLUB 카드를 각각 생성함
**Then**:
- SPADE 카드는 BLACK 색상을 가져야 함
- HEART 카드는 RED 색상을 가져야 함
- DIAMOND 카드는 RED 색상을 가져야 함
- CLUB 카드는 BLACK 색상을 가져야 함

**테스트 코드 예시**:
```javascript
test('무늬에 따라 색상이 자동으로 할당되어야 한다', () => {
  const spadeCard = new Card(Suit.SPADE, Rank.ACE);
  const heartCard = new Card(Suit.HEART, Rank.ACE);
  const diamondCard = new Card(Suit.DIAMOND, Rank.ACE);
  const clubCard = new Card(Suit.CLUB, Rank.ACE);

  expect(spadeCard.color).toBe(Color.BLACK);
  expect(heartCard.color).toBe(Color.RED);
  expect(diamondCard.color).toBe(Color.RED);
  expect(clubCard.color).toBe(Color.BLACK);
});
```

---

#### TC-CARD-003: 카드 불변성 테스트
**목적**: 카드가 생성된 후 속성이 변경되지 않는지 검증

**Given**: 하트 킹 카드가 생성되어 있음
**When**: 카드의 속성을 변경하려고 시도함
**Then**:
- 무늬, 랭크, 색상 속성을 변경할 수 없어야 함
- 또는 변경 시도 시 에러가 발생해야 함

**테스트 코드 예시**:
```javascript
test('카드의 속성은 불변이어야 한다', () => {
  const card = new Card(Suit.HEART, Rank.KING);

  expect(() => {
    card.suit = Suit.SPADE;
  }).toThrow();
});
```

---

#### TC-CARD-004: 카드 동등성 비교 테스트
**목적**: 동일한 무늬와 랭크를 가진 카드가 같은 카드로 인식되는지 검증

**Given**: 하트 에이스 카드 두 개를 각각 생성함
**When**: 두 카드를 비교함
**Then**:
- 두 카드는 동일한 것으로 판단되어야 함
- equals 또는 동등성 비교 메서드가 true를 반환해야 함

**테스트 코드 예시**:
```javascript
test('같은 무늬와 랭크를 가진 카드는 동등해야 한다', () => {
  const card1 = new Card(Suit.HEART, Rank.ACE);
  const card2 = new Card(Suit.HEART, Rank.ACE);

  expect(card1.equals(card2)).toBe(true);
});
```

---

#### TC-CARD-005: 카드 문자열 표현 테스트
**목적**: 카드가 사용자에게 보기 좋은 형태로 표시되는지 검증

**Given**: 다이아몬드 퀸 카드가 있음
**When**: 카드를 문자열로 변환함
**Then**:
- "♦ Q" 또는 "다이아몬드 Q" 형식으로 표시되어야 함

**테스트 코드 예시**:
```javascript
test('카드는 읽기 쉬운 문자열로 표현되어야 한다', () => {
  const card = new Card(Suit.DIAMOND, Rank.QUEEN);

  expect(card.toString()).toBe('♦ Q');
});
```

---

### 1.2 Suit & Rank Enumeration 테스트

#### TC-ENUM-001: 무늬 열거형 정의 테스트
**목적**: 4개의 무늬가 모두 정의되어 있는지 검증

**Given**: Suit 열거형이 정의되어 있음
**When**: 모든 무늬 값을 확인함
**Then**:
- SPADE, HEART, DIAMOND, CLUB 4개가 정의되어 있어야 함

**테스트 코드 예시**:
```javascript
test('4개의 무늬가 정의되어 있어야 한다', () => {
  const suits = Object.values(Suit);

  expect(suits).toHaveLength(4);
  expect(suits).toContain(Suit.SPADE);
  expect(suits).toContain(Suit.HEART);
  expect(suits).toContain(Suit.DIAMOND);
  expect(suits).toContain(Suit.CLUB);
});
```

---

#### TC-ENUM-002: 랭크 열거형 정의 테스트
**목적**: 13개의 랭크가 모두 정의되어 있는지 검증

**Given**: Rank 열거형이 정의되어 있음
**When**: 모든 랭크 값을 확인함
**Then**:
- ACE부터 KING까지 13개가 정의되어 있어야 함

**테스트 코드 예시**:
```javascript
test('13개의 랭크가 정의되어 있어야 한다', () => {
  const ranks = Object.values(Rank);

  expect(ranks).toHaveLength(13);
  expect(ranks).toContain(Rank.ACE);
  expect(ranks).toContain(Rank.KING);
});
```

---

## 2. 애플리케이션 계층 테스트

### 2.1 Card Factory 테스트

#### TC-FACTORY-001: 52장 카드 생성 테스트
**목적**: 표준 52장의 카드가 정확히 생성되는지 검증

**Given**: 카드 팩토리가 준비되어 있음
**When**: 전체 덱 생성을 요청함
**Then**:
- 정확히 52장의 카드가 생성되어야 함
- 4개 무늬 × 13개 랭크 조합이 모두 포함되어야 함

**테스트 코드 예시**:
```javascript
test('52장의 고유한 카드가 생성되어야 한다', () => {
  const cards = CardFactory.createDeck();

  expect(cards).toHaveLength(52);
});
```

---

#### TC-FACTORY-002: 카드 중복 없음 테스트
**목적**: 생성된 카드들 중 중복이 없는지 검증

**Given**: 카드 팩토리가 52장을 생성함
**When**: 생성된 카드들을 검사함
**Then**:
- 모든 카드가 고유해야 함
- 같은 (무늬, 랭크) 조합이 두 번 나타나지 않아야 함

**테스트 코드 예시**:
```javascript
test('생성된 카드들 중 중복이 없어야 한다', () => {
  const cards = CardFactory.createDeck();
  const uniqueCards = new Set(cards.map(c => `${c.suit}-${c.rank}`));

  expect(uniqueCards.size).toBe(52);
});
```

---

#### TC-FACTORY-003: 무늬별 카드 개수 테스트
**목적**: 각 무늬마다 정확히 13장씩 생성되는지 검증

**Given**: 카드 팩토리가 52장을 생성함
**When**: 무늬별로 카드를 분류함
**Then**:
- 각 무늬(SPADE, HEART, DIAMOND, CLUB)가 정확히 13장씩 있어야 함

**테스트 코드 예시**:
```javascript
test('각 무늬마다 13장씩 생성되어야 한다', () => {
  const cards = CardFactory.createDeck();

  const spades = cards.filter(c => c.suit === Suit.SPADE);
  const hearts = cards.filter(c => c.suit === Suit.HEART);
  const diamonds = cards.filter(c => c.suit === Suit.DIAMOND);
  const clubs = cards.filter(c => c.suit === Suit.CLUB);

  expect(spades).toHaveLength(13);
  expect(hearts).toHaveLength(13);
  expect(diamonds).toHaveLength(13);
  expect(clubs).toHaveLength(13);
});
```

---

### 2.2 Deck Manager 테스트

#### TC-DECK-001: 덱 초기화 테스트
**목적**: 덱이 52장의 카드로 올바르게 초기화되는지 검증

**Given**: 새로운 덱 매니저가 생성됨
**When**: 덱 초기화를 호출함
**Then**:
- 덱에 정확히 52장의 카드가 있어야 함
- 남은 카드 수가 52여야 함
- 덱이 비어있지 않아야 함

**테스트 코드 예시**:
```javascript
test('덱은 52장으로 초기화되어야 한다', () => {
  const deck = new DeckManager();
  deck.initialize();

  expect(deck.getRemainingCount()).toBe(52);
  expect(deck.isEmpty()).toBe(false);
});
```

---

#### TC-DECK-002: 카드 섞기 테스트
**목적**: 카드가 무작위로 섞이는지 검증

**Given**: 52장의 카드가 덱에 있음
**When**: 섞기를 호출함
**Then**:
- 카드의 순서가 변경되어야 함
- 여전히 52장이어야 함
- 카드 손실이 없어야 함

**테스트 코드 예시**:
```javascript
test('섞기 후에도 52장이 유지되어야 한다', () => {
  const deck = new DeckManager();
  deck.initialize();
  const beforeShuffle = [...deck.cards];

  deck.shuffle();

  expect(deck.getRemainingCount()).toBe(52);
  expect(deck.cards).not.toEqual(beforeShuffle); // 순서 변경
});
```

---

#### TC-DECK-003: 카드 한 장 뽑기 테스트
**목적**: 덱에서 카드를 한 장 뽑을 수 있는지 검증

**Given**: 52장의 카드가 덱에 있음
**When**: 카드 한 장을 뽑음
**Then**:
- Card 객체가 반환되어야 함
- 남은 카드 수가 51이 되어야 함
- 뽑은 카드는 덱에서 제거되어야 함

**테스트 코드 예시**:
```javascript
test('카드를 한 장 뽑으면 남은 개수가 감소해야 한다', () => {
  const deck = new DeckManager();
  deck.initialize();

  const drawnCard = deck.drawCard();

  expect(drawnCard).toBeInstanceOf(Card);
  expect(deck.getRemainingCount()).toBe(51);
});
```

---

#### TC-DECK-004: 여러 장 뽑기 테스트
**목적**: 한 번에 여러 장을 뽑을 수 있는지 검증

**Given**: 52장의 카드가 덱에 있음
**When**: 5장의 카드를 뽑음
**Then**:
- 5개의 Card 객체 배열이 반환되어야 함
- 남은 카드 수가 47이 되어야 함
- 뽑은 카드들은 모두 고유해야 함

**테스트 코드 예시**:
```javascript
test('여러 장을 뽑으면 요청한 개수만큼 반환되어야 한다', () => {
  const deck = new DeckManager();
  deck.initialize();

  const drawnCards = deck.drawMultiple(5);

  expect(drawnCards).toHaveLength(5);
  expect(deck.getRemainingCount()).toBe(47);
});
```

---

#### TC-DECK-005: 빈 덱에서 뽑기 시도 테스트
**목적**: 덱이 비어있을 때 에러 처리가 되는지 검증

**Given**: 덱에 카드가 하나도 없음
**When**: 카드 뽑기를 시도함
**Then**:
- 에러가 발생하거나 null이 반환되어야 함
- 적절한 에러 메시지가 제공되어야 함

**테스트 코드 예시**:
```javascript
test('빈 덱에서 카드를 뽑으면 에러가 발생해야 한다', () => {
  const deck = new DeckManager();
  deck.initialize();

  // 52장 모두 뽑기
  for (let i = 0; i < 52; i++) {
    deck.drawCard();
  }

  expect(() => deck.drawCard()).toThrow('덱이 비어있습니다');
  expect(deck.isEmpty()).toBe(true);
});
```

---

#### TC-DECK-006: 남은 카드보다 많이 뽑기 시도 테스트
**목적**: 남은 카드보다 많은 수를 요청할 때 에러 처리가 되는지 검증

**Given**: 덱에 5장의 카드가 남아있음
**When**: 10장을 뽑으려고 시도함
**Then**:
- 에러가 발생해야 함
- "요청한 개수보다 카드가 부족합니다" 메시지가 표시되어야 함

**테스트 코드 예시**:
```javascript
test('남은 카드보다 많이 뽑으려 하면 에러가 발생해야 한다', () => {
  const deck = new DeckManager();
  deck.initialize();

  deck.drawMultiple(50); // 50장 뽑아서 2장 남김

  expect(() => deck.drawMultiple(10)).toThrow('카드가 부족합니다');
});
```

---

#### TC-DECK-007: Fisher-Yates 알고리즘 검증 테스트
**목적**: 섞기가 통계적으로 균등한 무작위성을 가지는지 검증

**Given**: 덱이 초기화되어 있음
**When**: 여러 번 섞기를 수행함
**Then**:
- 매번 다른 순서로 섞여야 함
- 특정 패턴이 반복되지 않아야 함

**테스트 코드 예시**:
```javascript
test('섞기는 매번 다른 순서를 생성해야 한다', () => {
  const deck1 = new DeckManager();
  const deck2 = new DeckManager();

  deck1.initialize();
  deck2.initialize();

  deck1.shuffle();
  deck2.shuffle();

  expect(deck1.cards).not.toEqual(deck2.cards);
});
```

---

### 2.3 History Manager 테스트

#### TC-HISTORY-001: 이력 초기화 테스트
**목적**: 히스토리 매니저가 비어있는 상태로 시작하는지 검증

**Given**: 새로운 히스토리 매니저가 생성됨
**When**: 초기 상태를 확인함
**Then**:
- 뽑은 카드 수가 0이어야 함
- 이력이 비어있어야 함

**테스트 코드 예시**:
```javascript
test('히스토리는 비어있는 상태로 시작해야 한다', () => {
  const history = new HistoryManager();

  expect(history.getTotalDrawnCount()).toBe(0);
  expect(history.getHistory()).toHaveLength(0);
});
```

---

#### TC-HISTORY-002: 카드 추가 테스트
**목적**: 히스토리에 카드를 추가할 수 있는지 검증

**Given**: 빈 히스토리 매니저가 있음
**When**: 하트 킹 카드를 추가함
**Then**:
- 뽑은 카드 수가 1이 되어야 함
- 이력에 하트 킹이 포함되어야 함

**테스트 코드 예시**:
```javascript
test('카드를 추가하면 이력에 기록되어야 한다', () => {
  const history = new HistoryManager();
  const card = new Card(Suit.HEART, Rank.KING);

  history.addCard(card);

  expect(history.getTotalDrawnCount()).toBe(1);
  expect(history.getHistory()).toContain(card);
});
```

---

#### TC-HISTORY-003: 순서 보존 테스트
**목적**: 카드가 추가된 순서대로 저장되는지 검증

**Given**: 빈 히스토리 매니저가 있음
**When**: 세 장의 카드를 순서대로 추가함 (A, B, C)
**Then**:
- 이력의 첫 번째는 A여야 함
- 이력의 두 번째는 B여야 함
- 이력의 세 번째는 C여야 함

**테스트 코드 예시**:
```javascript
test('카드는 추가된 순서대로 저장되어야 한다', () => {
  const history = new HistoryManager();
  const card1 = new Card(Suit.SPADE, Rank.ACE);
  const card2 = new Card(Suit.HEART, Rank.TWO);
  const card3 = new Card(Suit.CLUB, Rank.THREE);

  history.addCard(card1);
  history.addCard(card2);
  history.addCard(card3);

  const historyList = history.getHistory();
  expect(historyList[0]).toBe(card1);
  expect(historyList[1]).toBe(card2);
  expect(historyList[2]).toBe(card3);
});
```

---

#### TC-HISTORY-004: 여러 장 추가 테스트
**목적**: 여러 장의 카드를 한 번에 추가할 수 있는지 검증

**Given**: 빈 히스토리 매니저가 있음
**When**: 5장의 카드를 한 번에 추가함
**Then**:
- 뽑은 카드 수가 5가 되어야 함
- 모든 카드가 순서대로 이력에 있어야 함

**테스트 코드 예시**:
```javascript
test('여러 장을 한 번에 추가할 수 있어야 한다', () => {
  const history = new HistoryManager();
  const cards = [
    new Card(Suit.SPADE, Rank.ACE),
    new Card(Suit.HEART, Rank.TWO),
    new Card(Suit.DIAMOND, Rank.THREE),
    new Card(Suit.CLUB, Rank.FOUR),
    new Card(Suit.SPADE, Rank.FIVE)
  ];

  history.addMultiple(cards);

  expect(history.getTotalDrawnCount()).toBe(5);
});
```

---

#### TC-HISTORY-005: 무늬별 필터링 테스트
**목적**: 특정 무늬의 카드만 필터링할 수 있는지 검증

**Given**: 여러 무늬의 카드가 이력에 있음
**When**: 하트 무늬로 필터링함
**Then**:
- 하트 카드만 반환되어야 함
- 다른 무늬는 포함되지 않아야 함

**테스트 코드 예시**:
```javascript
test('특정 무늬로 필터링할 수 있어야 한다', () => {
  const history = new HistoryManager();
  history.addCard(new Card(Suit.HEART, Rank.ACE));
  history.addCard(new Card(Suit.SPADE, Rank.TWO));
  history.addCard(new Card(Suit.HEART, Rank.THREE));

  const hearts = history.filterBySuit(Suit.HEART);

  expect(hearts).toHaveLength(2);
  expect(hearts.every(c => c.suit === Suit.HEART)).toBe(true);
});
```

---

#### TC-HISTORY-006: 랭크별 필터링 테스트
**목적**: 특정 랭크의 카드만 필터링할 수 있는지 검증

**Given**: 여러 랭크의 카드가 이력에 있음
**When**: 킹 랭크로 필터링함
**Then**:
- 킹 카드만 반환되어야 함
- 다른 랭크는 포함되지 않아야 함

**테스트 코드 예시**:
```javascript
test('특정 랭크로 필터링할 수 있어야 한다', () => {
  const history = new HistoryManager();
  history.addCard(new Card(Suit.HEART, Rank.KING));
  history.addCard(new Card(Suit.SPADE, Rank.ACE));
  history.addCard(new Card(Suit.CLUB, Rank.KING));

  const kings = history.filterByRank(Rank.KING);

  expect(kings).toHaveLength(2);
  expect(kings.every(c => c.rank === Rank.KING)).toBe(true);
});
```

---

#### TC-HISTORY-007: 이력 초기화(클리어) 테스트
**목적**: 이력을 초기화할 수 있는지 검증

**Given**: 10장의 카드가 이력에 있음
**When**: 이력 초기화를 호출함
**Then**:
- 뽑은 카드 수가 0이 되어야 함
- 이력이 비어있어야 함

**테스트 코드 예시**:
```javascript
test('이력을 초기화할 수 있어야 한다', () => {
  const history = new HistoryManager();

  // 10장 추가
  for (let i = 0; i < 10; i++) {
    history.addCard(new Card(Suit.HEART, Rank.ACE));
  }

  history.clear();

  expect(history.getTotalDrawnCount()).toBe(0);
  expect(history.getHistory()).toHaveLength(0);
});
```

---

#### TC-HISTORY-008: 무늬별 개수 계산 테스트
**목적**: 각 무늬별로 뽑은 카드 수를 계산할 수 있는지 검증

**Given**: 하트 3장, 스페이드 2장이 이력에 있음
**When**: 무늬별 개수를 조회함
**Then**:
- 하트는 3이어야 함
- 스페이드는 2여야 함
- 다이아몬드와 클로버는 0이어야 함

**테스트 코드 예시**:
```javascript
test('무늬별로 뽑은 카드 수를 계산할 수 있어야 한다', () => {
  const history = new HistoryManager();
  history.addCard(new Card(Suit.HEART, Rank.ACE));
  history.addCard(new Card(Suit.HEART, Rank.TWO));
  history.addCard(new Card(Suit.HEART, Rank.THREE));
  history.addCard(new Card(Suit.SPADE, Rank.KING));
  history.addCard(new Card(Suit.SPADE, Rank.QUEEN));

  const counts = history.getCountBySuit();

  expect(counts[Suit.HEART]).toBe(3);
  expect(counts[Suit.SPADE]).toBe(2);
  expect(counts[Suit.DIAMOND]).toBe(0);
  expect(counts[Suit.CLUB]).toBe(0);
});
```

---

### 2.4 Game Controller 테스트

#### TC-GAME-001: 게임 시작 테스트
**목적**: 게임이 올바르게 시작되는지 검증

**Given**: 새로운 게임 컨트롤러가 생성됨
**When**: 게임 시작을 호출함
**Then**:
- 덱이 52장으로 초기화되어야 함
- 카드가 섞여야 함
- 히스토리가 비어있어야 함
- 게임 상태가 PLAYING이어야 함

**테스트 코드 예시**:
```javascript
test('게임 시작 시 덱이 초기화되고 섞여야 한다', () => {
  const game = new Game();

  game.start();

  expect(game.deck.getRemainingCount()).toBe(52);
  expect(game.history.getTotalDrawnCount()).toBe(0);
  expect(game.currentState).toBe(GameState.PLAYING);
});
```

---

#### TC-GAME-002: 카드 뽑기 통합 테스트
**목적**: 카드를 뽑을 때 덱과 히스토리가 모두 업데이트되는지 검증

**Given**: 게임이 시작되어 52장이 준비됨
**When**: 카드를 한 장 뽑음
**Then**:
- 덱의 남은 카드 수가 51이 되어야 함
- 히스토리에 1장이 기록되어야 함
- 뽑은 카드가 반환되어야 함

**테스트 코드 예시**:
```javascript
test('카드를 뽑으면 덱과 히스토리가 모두 업데이트되어야 한다', () => {
  const game = new Game();
  game.start();

  const drawnCard = game.drawCard();

  expect(game.deck.getRemainingCount()).toBe(51);
  expect(game.history.getTotalDrawnCount()).toBe(1);
  expect(drawnCard).toBeInstanceOf(Card);
});
```

---

#### TC-GAME-003: 여러 장 뽑기 통합 테스트
**목적**: 여러 장을 뽑을 때 정확히 처리되는지 검증

**Given**: 게임이 시작되어 52장이 준비됨
**When**: 7장을 뽑음
**Then**:
- 덱의 남은 카드 수가 45가 되어야 함
- 히스토리에 7장이 기록되어야 함
- 7장의 카드 배열이 반환되어야 함

**테스트 코드 예시**:
```javascript
test('여러 장을 뽑으면 모두 히스토리에 기록되어야 한다', () => {
  const game = new Game();
  game.start();

  const drawnCards = game.drawMultipleCards(7);

  expect(game.deck.getRemainingCount()).toBe(45);
  expect(game.history.getTotalDrawnCount()).toBe(7);
  expect(drawnCards).toHaveLength(7);
});
```

---

#### TC-GAME-004: 덱 섞기 테스트
**목적**: 게임 중에 덱을 다시 섞을 수 있는지 검증

**Given**: 게임이 시작되어 일부 카드를 뽑음
**When**: 덱 섞기를 호출함
**Then**:
- 남은 카드들의 순서가 변경되어야 함
- 남은 카드 수는 유지되어야 함
- 뽑은 카드는 덱에 돌아가지 않아야 함

**테스트 코드 예시**:
```javascript
test('덱을 섞어도 남은 카드 수는 유지되어야 한다', () => {
  const game = new Game();
  game.start();

  game.drawCard(); // 1장 뽑기
  const remainingBefore = game.deck.getRemainingCount();

  game.shuffleDeck();

  expect(game.deck.getRemainingCount()).toBe(remainingBefore);
  expect(game.deck.getRemainingCount()).toBe(51);
});
```

---

#### TC-GAME-005: 게임 재시작 테스트
**목적**: 게임을 재시작할 수 있는지 검증

**Given**: 게임이 진행 중이고 일부 카드를 뽑음
**When**: 게임 재시작을 호출함
**Then**:
- 덱이 52장으로 복원되어야 함
- 히스토리가 초기화되어야 함
- 카드가 자동으로 섞여야 함
- 세션 카운트가 증가해야 함

**테스트 코드 예시**:
```javascript
test('게임 재시작 시 모든 상태가 초기화되어야 한다', () => {
  const game = new Game();
  game.start();

  game.drawMultipleCards(10); // 10장 뽑기

  game.restart();

  expect(game.deck.getRemainingCount()).toBe(52);
  expect(game.history.getTotalDrawnCount()).toBe(0);
  expect(game.sessionCount).toBe(2);
});
```

---

#### TC-GAME-006: 통계 조회 테스트
**목적**: 게임 통계를 올바르게 계산하는지 검증

**Given**: 게임이 진행 중이고 여러 장을 뽑음
**When**: 통계 조회를 호출함
**Then**:
- 총 뽑은 카드 수가 정확해야 함
- 무늬별 뽑은 카드 수가 정확해야 함
- 무늬별 남은 카드 수가 정확해야 함
- 세션 횟수가 정확해야 함

**테스트 코드 예시**:
```javascript
test('게임 통계가 정확하게 계산되어야 한다', () => {
  const game = new Game();
  game.start();

  game.drawMultipleCards(10);

  const stats = game.getStatistics();

  expect(stats.totalDrawnCount).toBe(10);
  expect(stats.sessionCount).toBe(1);
  expect(stats.drawnBySuit).toBeDefined();
  expect(stats.remainingBySuit).toBeDefined();
});
```

---

#### TC-GAME-007: 게임 상태 관리 테스트
**목적**: 게임 상태가 올바르게 전환되는지 검증

**Given**: 게임 컨트롤러가 생성됨
**When**: 게임을 시작, 진행, 종료함
**Then**:
- 초기 상태는 INITIALIZED여야 함
- 시작 후 상태는 PLAYING이어야 함
- 52장을 모두 뽑으면 FINISHED여야 함

**테스트 코드 예시**:
```javascript
test('게임 상태가 올바르게 전환되어야 한다', () => {
  const game = new Game();

  expect(game.currentState).toBe(GameState.INITIALIZED);

  game.start();
  expect(game.currentState).toBe(GameState.PLAYING);

  game.drawMultipleCards(52);
  expect(game.currentState).toBe(GameState.FINISHED);
});
```

---

## 3. 통합 테스트

### 3.1 전체 게임 시나리오 테스트

#### TC-INTEGRATION-001: 완전한 게임 플레이 테스트
**목적**: 게임 시작부터 종료까지 전체 흐름이 정상 작동하는지 검증

**Given**: 새로운 게임이 준비됨
**When**:
1. 게임을 시작함
2. 카드를 여러 번 뽑음
3. 통계를 확인함
4. 게임을 재시작함
**Then**:
- 모든 단계가 에러 없이 실행되어야 함
- 각 단계에서 상태가 정확해야 함

**테스트 코드 예시**:
```javascript
test('전체 게임 플레이가 정상 작동해야 한다', () => {
  const game = new Game();

  // 1. 게임 시작
  game.start();
  expect(game.deck.getRemainingCount()).toBe(52);

  // 2. 카드 뽑기
  game.drawCard();
  game.drawMultipleCards(10);
  expect(game.history.getTotalDrawnCount()).toBe(11);

  // 3. 통계 확인
  const stats = game.getStatistics();
  expect(stats.totalDrawnCount).toBe(11);

  // 4. 재시작
  game.restart();
  expect(game.deck.getRemainingCount()).toBe(52);
  expect(game.history.getTotalDrawnCount()).toBe(0);
});
```

---

#### TC-INTEGRATION-002: 52장 모두 뽑기 테스트
**목적**: 덱의 모든 카드를 뽑을 수 있는지 검증

**Given**: 게임이 시작됨
**When**: 52장을 모두 뽑음
**Then**:
- 52장이 모두 히스토리에 기록되어야 함
- 덱이 비어야 함
- 추가로 뽑으려 하면 에러가 발생해야 함

**테스트 코드 예시**:
```javascript
test('52장을 모두 뽑을 수 있어야 한다', () => {
  const game = new Game();
  game.start();

  const allCards = [];
  for (let i = 0; i < 52; i++) {
    allCards.push(game.drawCard());
  }

  expect(allCards).toHaveLength(52);
  expect(game.deck.isEmpty()).toBe(true);
  expect(game.history.getTotalDrawnCount()).toBe(52);
  expect(() => game.drawCard()).toThrow();
});
```

---

#### TC-INTEGRATION-003: 카드 보존 법칙 테스트
**목적**: 덱의 남은 카드 + 뽑은 카드 = 52 법칙이 항상 유지되는지 검증

**Given**: 게임이 시작됨
**When**: 임의의 횟수만큼 카드를 뽑음
**Then**:
- 항상 (남은 카드 수 + 뽑은 카드 수 = 52)가 성립해야 함

**테스트 코드 예시**:
```javascript
test('카드 보존 법칙이 항상 유지되어야 한다', () => {
  const game = new Game();
  game.start();

  // 랜덤하게 카드 뽑기
  const draws = [5, 10, 3, 7, 12];

  for (const count of draws) {
    game.drawMultipleCards(count);

    const remaining = game.deck.getRemainingCount();
    const drawn = game.history.getTotalDrawnCount();

    expect(remaining + drawn).toBe(52);
  }
});
```

---

### 3.2 필터링 및 통계 통합 테스트

#### TC-INTEGRATION-004: 무늬별 통계 정확성 테스트
**목적**: 무늬별 통계가 덱과 히스토리에서 일관되게 계산되는지 검증

**Given**: 게임이 진행되어 일부 카드를 뽑음
**When**: 무늬별 통계를 계산함
**Then**:
- 각 무늬의 (남은 카드 + 뽑은 카드 = 13)이 성립해야 함

**테스트 코드 예시**:
```javascript
test('무늬별 카드 보존 법칙이 유지되어야 한다', () => {
  const game = new Game();
  game.start();

  game.drawMultipleCards(20);

  const stats = game.getStatistics();

  // 각 무늬마다 남은 것 + 뽑은 것 = 13
  for (const suit of Object.values(Suit)) {
    const remaining = stats.remainingBySuit[suit] || 0;
    const drawn = stats.drawnBySuit[suit] || 0;

    expect(remaining + drawn).toBe(13);
  }
});
```

---

## 4. 엣지 케이스 및 예외 테스트

### 4.1 경계값 테스트

#### TC-EDGE-001: 0장 뽑기 시도 테스트
**목적**: 0장을 뽑으려 할 때 적절히 처리되는지 검증

**Given**: 게임이 시작됨
**When**: 0장을 뽑으려고 시도함
**Then**:
- 에러가 발생하거나 아무 작업도 수행되지 않아야 함
- 덱과 히스토리가 변경되지 않아야 함

**테스트 코드 예시**:
```javascript
test('0장을 뽑으려 하면 에러가 발생해야 한다', () => {
  const game = new Game();
  game.start();

  expect(() => game.drawMultipleCards(0)).toThrow('최소 1장 이상');
});
```

---

#### TC-EDGE-002: 음수 장 뽑기 시도 테스트
**목적**: 음수를 입력했을 때 적절히 처리되는지 검증

**Given**: 게임이 시작됨
**When**: -5장을 뽑으려고 시도함
**Then**:
- 에러가 발생해야 함
- 덱과 히스토리가 변경되지 않아야 함

**테스트 코드 예시**:
```javascript
test('음수 장을 뽑으려 하면 에러가 발생해야 한다', () => {
  const game = new Game();
  game.start();

  expect(() => game.drawMultipleCards(-5)).toThrow();
});
```

---

#### TC-EDGE-003: 정확히 남은 카드 수만큼 뽑기 테스트
**목적**: 남은 카드를 정확히 뽑을 때 정상 작동하는지 검증

**Given**: 덱에 5장이 남아있음
**When**: 정확히 5장을 뽑음
**Then**:
- 5장이 모두 반환되어야 함
- 덱이 비어야 함
- 에러가 발생하지 않아야 함

**테스트 코드 예시**:
```javascript
test('남은 카드를 정확히 뽑을 수 있어야 한다', () => {
  const game = new Game();
  game.start();

  game.drawMultipleCards(47); // 5장 남김

  const lastCards = game.drawMultipleCards(5);

  expect(lastCards).toHaveLength(5);
  expect(game.deck.isEmpty()).toBe(true);
});
```

---

### 4.2 동시성 및 상태 일관성 테스트

#### TC-EDGE-004: 게임 시작 전 뽑기 시도 테스트
**목적**: 게임을 시작하지 않고 카드를 뽑으려 할 때 에러 처리되는지 검증

**Given**: 게임 컨트롤러가 생성되었지만 시작하지 않음
**When**: 카드 뽑기를 시도함
**Then**:
- 에러가 발생해야 함
- "게임을 먼저 시작해주세요" 메시지가 표시되어야 함

**테스트 코드 예시**:
```javascript
test('게임 시작 전에는 카드를 뽑을 수 없어야 한다', () => {
  const game = new Game();

  expect(() => game.drawCard()).toThrow('게임을 먼저 시작');
});
```

---

#### TC-EDGE-005: 연속 재시작 테스트
**목적**: 게임을 여러 번 재시작해도 정상 작동하는지 검증

**Given**: 게임이 시작됨
**When**: 재시작을 5번 연속으로 호출함
**Then**:
- 매번 덱이 52장으로 복원되어야 함
- 세션 카운트가 정확히 증가해야 함
- 에러가 발생하지 않아야 함

**테스트 코드 예시**:
```javascript
test('연속으로 재시작해도 정상 작동해야 한다', () => {
  const game = new Game();
  game.start();

  for (let i = 0; i < 5; i++) {
    game.restart();

    expect(game.deck.getRemainingCount()).toBe(52);
    expect(game.sessionCount).toBe(i + 2);
  }
});
```

---

#### TC-EDGE-006: 중복 카드 생성 방지 테스트
**목적**: 어떤 상황에서도 중복 카드가 생성되지 않는지 검증

**Given**: 여러 덱을 생성함
**When**: 각 덱의 카드를 확인함
**Then**:
- 각 덱 내에서 중복이 없어야 함
- 모든 덱이 동일한 52장 구성을 가져야 함

**테스트 코드 예시**:
```javascript
test('어떤 덱에도 중복 카드가 없어야 한다', () => {
  const decks = [];

  for (let i = 0; i < 10; i++) {
    const deck = CardFactory.createDeck();

    const uniqueCards = new Set(deck.map(c => `${c.suit}-${c.rank}`));
    expect(uniqueCards.size).toBe(52);

    decks.push(deck);
  }
});
```

---

### 4.3 성능 및 안정성 테스트

#### TC-EDGE-007: 대량 섞기 테스트
**목적**: 많은 횟수의 섞기를 수행해도 안정적인지 검증

**Given**: 게임이 시작됨
**When**: 1000번 섞기를 수행함
**Then**:
- 에러가 발생하지 않아야 함
- 여전히 52장이 유지되어야 함
- 성능이 허용 범위 내여야 함

**테스트 코드 예시**:
```javascript
test('대량 섞기를 수행해도 안정적이어야 한다', () => {
  const game = new Game();
  game.start();

  for (let i = 0; i < 1000; i++) {
    game.shuffleDeck();
  }

  expect(game.deck.getRemainingCount()).toBe(52);
});
```

---

#### TC-EDGE-008: 빈 이력 필터링 테스트
**목적**: 이력이 비어있을 때 필터링이 정상 작동하는지 검증

**Given**: 빈 히스토리 매니저가 있음
**When**: 무늬별 또는 랭크별 필터링을 수행함
**Then**:
- 빈 배열이 반환되어야 함
- 에러가 발생하지 않아야 함

**테스트 코드 예시**:
```javascript
test('빈 이력에 필터링을 적용하면 빈 배열이 반환되어야 한다', () => {
  const history = new HistoryManager();

  const hearts = history.filterBySuit(Suit.HEART);
  const kings = history.filterByRank(Rank.KING);

  expect(hearts).toHaveLength(0);
  expect(kings).toHaveLength(0);
});
```

---

## 5. 테스트 실행 가이드

### 5.1 테스트 우선순위

**우선순위 1 (필수):**
- 모든 도메인 계층 테스트 (Card, Suit, Rank)
- 카드 팩토리 52장 생성 테스트
- 덱 초기화, 뽑기, 섞기 테스트
- 게임 시작, 뽑기, 재시작 테스트

**우선순위 2 (중요):**
- 히스토리 관리 테스트
- 통합 테스트
- 카드 보존 법칙 테스트

**우선순위 3 (권장):**
- 엣지 케이스 테스트
- 필터링 및 통계 테스트
- 성능 테스트

---

### 5.2 TDD 개발 순서 제안

1. **1단계**: Card, Suit, Rank 엔티티 테스트 작성 및 구현
2. **2단계**: CardFactory 테스트 작성 및 구현
3. **3단계**: DeckManager 테스트 작성 및 구현
4. **4단계**: HistoryManager 테스트 작성 및 구현
5. **5단계**: Game Controller 테스트 작성 및 구현
6. **6단계**: 통합 테스트 실행 및 검증
7. **7단계**: 엣지 케이스 테스트 추가 및 리팩토링

---

### 5.3 테스트 커버리지 목표

- **라인 커버리지**: 90% 이상
- **분기 커버리지**: 85% 이상
- **함수 커버리지**: 100%
- **중요 비즈니스 로직**: 100%

---

## 6. 테스트 네이밍 규칙

### 6.1 테스트 파일명
- `{컴포넌트명}.test.js` 또는 `{컴포넌트명}.spec.js`
- 예: `Card.test.js`, `DeckManager.test.js`

### 6.2 테스트 케이스명
- **Given-When-Then** 패턴 사용
- 명확하고 서술적인 이름 사용
- 한글 또는 영어 일관성 유지

**좋은 예**:
```javascript
test('덱이 비어있을 때 카드를 뽑으면 에러가 발생해야 한다', () => {})
test('should throw error when drawing from empty deck', () => {})
```

**나쁜 예**:
```javascript
test('test1', () => {})
test('draw', () => {})
```

---

## 7. 테스트 데이터 관리

### 7.1 테스트 픽스처
재사용 가능한 테스트 데이터를 별도 파일로 관리:

```javascript
// test/fixtures/cards.fixture.js
export const sampleCards = {
  heartAce: new Card(Suit.HEART, Rank.ACE),
  spadeKing: new Card(Suit.SPADE, Rank.KING),
  diamondQueen: new Card(Suit.DIAMOND, Rank.QUEEN)
};
```

### 7.2 테스트 헬퍼 함수
공통 로직을 헬퍼 함수로 추출:

```javascript
// test/helpers/game.helper.js
export function setupGameWithDrawnCards(count) {
  const game = new Game();
  game.start();
  game.drawMultipleCards(count);
  return game;
}
```

---

이 테스트 케이스 문서는 TDD 원칙에 따라 구현 전에 작성되었으며, 각 테스트는 명확한 목적과 검증 기준을 가지고 있습니다.