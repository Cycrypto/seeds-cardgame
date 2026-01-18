"""
Deck Manager 테스트

TC-DECK-001 ~ TC-DECK-007: 덱 관리자의 초기화, 섞기, 뽑기, 예외 처리 테스트
"""

import pytest
from src.application.deck_manager import DeckManager
from src.domain.card import Card
from src.domain.suit import Suit
from src.domain.rank import Rank


class TestDeckInitialization:
    """TC-DECK-001: 덱 초기화 테스트"""

    def test_deck_should_be_initialized_with_52_cards(self):
        """
        Given: 새로운 덱 매니저가 생성됨
        When: 덱 초기화를 호출함
        Then: 덱에 정확히 52장의 카드가 있어야 함
        """
        # Given
        deck = DeckManager()

        # When
        deck.initialize()

        # Then
        assert deck.get_remaining_count() == 52
        assert not deck.is_empty()

    def test_initialized_deck_should_not_be_empty(self):
        """
        Given: 덱 매니저가 생성됨
        When: 덱을 초기화함
        Then: 덱이 비어있지 않아야 함
        """
        # Given
        deck = DeckManager()

        # When
        deck.initialize()

        # Then
        assert not deck.is_empty()
        assert deck.get_remaining_count() > 0


class TestDeckShuffle:
    """TC-DECK-002: 카드 섞기 테스트"""

    def test_shuffled_deck_should_maintain_52_cards(self):
        """
        Given: 52장의 카드가 덱에 있음
        When: 섞기를 호출함
        Then: 여전히 52장이어야 하고 카드 손실이 없어야 함
        """
        # Given
        deck = DeckManager()
        deck.initialize()
        original_count = deck.get_remaining_count()

        # When
        deck.shuffle()

        # Then
        assert deck.get_remaining_count() == original_count
        assert deck.get_remaining_count() == 52

    def test_shuffle_should_change_card_order(self):
        """
        Given: 52장의 카드가 덱에 있음
        When: 섞기를 호출함
        Then: 카드의 순서가 변경되어야 함 (통계적으로)
        """
        # Given
        deck = DeckManager()
        deck.initialize()

        # 처음 몇 장의 카드 저장
        first_cards_before = [deck.cards[i] for i in range(min(10, len(deck.cards)))]

        # When
        deck.shuffle()

        # Then
        first_cards_after = [deck.cards[i] for i in range(min(10, len(deck.cards)))]

        # 적어도 하나는 달라야 함 (통계적으로 거의 확실)
        assert first_cards_before != first_cards_after


class TestDrawSingleCard:
    """TC-DECK-003: 카드 한 장 뽑기 테스트"""

    def test_should_return_card_and_decrease_count(self):
        """
        Given: 52장의 카드가 덱에 있음
        When: 카드 한 장을 뽑음
        Then: Card 객체가 반환되고 남은 카드 수가 51이 되어야 함
        """
        # Given
        deck = DeckManager()
        deck.initialize()

        # When
        drawn_card = deck.draw_card()

        # Then
        assert isinstance(drawn_card, Card)
        assert deck.get_remaining_count() == 51

    def test_drawn_card_should_be_removed_from_deck(self):
        """
        Given: 52장의 카드가 덱에 있음
        When: 카드 한 장을 뽑음
        Then: 뽑은 카드는 덱에서 제거되어야 함
        """
        # Given
        deck = DeckManager()
        deck.initialize()
        initial_cards = len(deck.cards)

        # When
        drawn_card = deck.draw_card()

        # Then
        assert len(deck.cards) == initial_cards - 1
        assert drawn_card not in deck.cards


class TestDrawMultipleCards:
    """TC-DECK-004: 여러 장 뽑기 테스트"""

    def test_should_draw_requested_number_of_cards(self):
        """
        Given: 52장의 카드가 덱에 있음
        When: 5장의 카드를 뽑음
        Then: 5개의 Card 객체 배열이 반환되고 남은 카드 수가 47이 되어야 함
        """
        # Given
        deck = DeckManager()
        deck.initialize()

        # When
        drawn_cards = deck.draw_multiple(5)

        # Then
        assert len(drawn_cards) == 5
        assert all(isinstance(card, Card) for card in drawn_cards)
        assert deck.get_remaining_count() == 47

    def test_drawn_multiple_cards_should_be_unique(self):
        """
        Given: 52장의 카드가 덱에 있음
        When: 10장의 카드를 뽑음
        Then: 뽑은 카드들은 모두 고유해야 함
        """
        # Given
        deck = DeckManager()
        deck.initialize()

        # When
        drawn_cards = deck.draw_multiple(10)

        # Then
        card_signatures = [f"{card.suit}-{card.rank}" for card in drawn_cards]
        assert len(card_signatures) == len(set(card_signatures))


class TestEmptyDeck:
    """TC-DECK-005: 빈 덱에서 뽑기 시도 테스트"""

    def test_should_raise_error_when_drawing_from_empty_deck(self):
        """
        Given: 덱에 카드가 하나도 없음
        When: 카드 뽑기를 시도함
        Then: 에러가 발생하고 적절한 에러 메시지가 제공되어야 함
        """
        # Given
        deck = DeckManager()
        deck.initialize()

        # 52장 모두 뽑기
        for _ in range(52):
            deck.draw_card()

        # When & Then
        with pytest.raises(ValueError, match="덱이 비어있습니다"):
            deck.draw_card()

        assert deck.is_empty()

    def test_is_empty_should_return_true_when_no_cards_left(self):
        """
        Given: 덱에서 모든 카드를 뽑음
        When: is_empty를 호출함
        Then: True를 반환해야 함
        """
        # Given
        deck = DeckManager()
        deck.initialize()

        for _ in range(52):
            deck.draw_card()

        # When & Then
        assert deck.is_empty()
        assert deck.get_remaining_count() == 0


class TestInsufficientCards:
    """TC-DECK-006: 남은 카드보다 많이 뽑기 시도 테스트"""

    def test_should_raise_error_when_requesting_more_than_remaining(self):
        """
        Given: 덱에 5장의 카드가 남아있음
        When: 10장을 뽑으려고 시도함
        Then: 에러가 발생하고 "카드가 부족합니다" 메시지가 표시되어야 함
        """
        # Given
        deck = DeckManager()
        deck.initialize()
        deck.draw_multiple(50)  # 2장 남김

        # When & Then
        with pytest.raises(ValueError, match="카드가 부족합니다"):
            deck.draw_multiple(10)

    def test_remaining_count_should_not_go_negative(self):
        """
        Given: 덱에 카드가 있음
        When: 남은 카드를 확인함
        Then: 남은 카드 수가 절대 음수가 되지 않아야 함
        """
        # Given
        deck = DeckManager()
        deck.initialize()

        # When & Then
        while not deck.is_empty():
            deck.draw_card()
            assert deck.get_remaining_count() >= 0


class TestFisherYatesShuffle:
    """TC-DECK-007: Fisher-Yates 알고리즘 검증 테스트"""

    def test_shuffle_should_produce_different_orders(self):
        """
        Given: 덱이 초기화되어 있음
        When: 여러 번 섞기를 수행함
        Then: 매번 다른 순서로 섞여야 함
        """
        # Given
        deck1 = DeckManager()
        deck2 = DeckManager()

        deck1.initialize()
        deck2.initialize()

        # When
        deck1.shuffle()
        deck2.shuffle()

        # Then
        # 두 덱의 순서가 다를 확률이 매우 높음
        cards1_signatures = [f"{c.suit}-{c.rank}" for c in deck1.cards]
        cards2_signatures = [f"{c.suit}-{c.rank}" for c in deck2.cards]

        assert cards1_signatures != cards2_signatures

    def test_shuffle_multiple_times_should_not_show_pattern(self):
        """
        Given: 덱이 초기화되어 있음
        When: 연속으로 여러 번 섞기를 수행함
        Then: 특정 패턴이 반복되지 않아야 함
        """
        # Given
        deck = DeckManager()
        deck.initialize()

        # When
        orders = []
        for _ in range(5):
            deck.shuffle()
            order = [f"{c.suit}-{c.rank}" for c in deck.cards[:5]]  # 처음 5장만 확인
            orders.append(tuple(order))

        # Then
        # 5번 섞었을 때 적어도 4번은 다른 순서여야 함 (통계적으로)
        unique_orders = set(orders)
        assert len(unique_orders) >= 4


class TestRemainingCardsBySuit:
    """남은 카드 무늬별 확인 테스트"""

    def test_should_return_remaining_cards_by_suit(self):
        """
        Given: 덱에서 일부 카드를 뽑음
        When: 무늬별 남은 카드 수를 조회함
        Then: 각 무늬별로 정확한 개수를 반환해야 함
        """
        # Given
        deck = DeckManager()
        deck.initialize()

        # 10장 뽑기
        deck.draw_multiple(10)

        # When
        remaining_by_suit = deck.get_remaining_by_suit()

        # Then
        assert isinstance(remaining_by_suit, dict)
        total = sum(remaining_by_suit.values())
        assert total == 42  # 52 - 10

        # 각 무늬는 0~13 사이여야 함
        for suit in Suit:
            assert 0 <= remaining_by_suit.get(suit, 0) <= 13