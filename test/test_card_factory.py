"""
Card Factory 테스트

TC-FACTORY-001 ~ TC-FACTORY-003: 카드 팩토리의 52장 생성, 중복 없음, 무늬별 개수 테스트
"""

import pytest
from src.application.card_factory import CardFactory
from src.domain.card import Card
from src.domain.suit import Suit
from src.domain.rank import Rank


class TestCardFactoryCreation:
    """TC-FACTORY-001: 52장 카드 생성 테스트"""

    def test_should_create_52_unique_cards(self):
        """
        Given: 카드 팩토리가 준비되어 있음
        When: 전체 덱 생성을 요청함
        Then: 정확히 52장의 카드가 생성되어야 함
        """
        # Given & When
        cards = CardFactory.create_deck()

        # Then
        assert len(cards) == 52
        assert all(isinstance(card, Card) for card in cards)

    def test_should_create_all_suit_rank_combinations(self):
        """
        Given: 카드 팩토리가 준비되어 있음
        When: 전체 덱을 생성함
        Then: 4개 무늬 × 13개 랭크 조합이 모두 포함되어야 함
        """
        # Given & When
        cards = CardFactory.create_deck()

        # Then
        suits = list(Suit)
        ranks = list(Rank)

        for suit in suits:
            for rank in ranks:
                assert any(
                    card.suit == suit and card.rank == rank
                    for card in cards
                ), f"{suit} {rank} 조합이 없습니다"


class TestCardFactoryNoDuplicates:
    """TC-FACTORY-002: 카드 중복 없음 테스트"""

    def test_generated_cards_should_have_no_duplicates(self):
        """
        Given: 카드 팩토리가 52장을 생성함
        When: 생성된 카드들을 검사함
        Then: 모든 카드가 고유해야 함
        """
        # Given
        cards = CardFactory.create_deck()

        # When
        card_signatures = [f"{card.suit}-{card.rank}" for card in cards]
        unique_signatures = set(card_signatures)

        # Then
        assert len(unique_signatures) == 52
        assert len(card_signatures) == len(unique_signatures)

    def test_no_card_should_appear_twice(self):
        """
        Given: 카드 팩토리가 52장을 생성함
        When: 각 카드를 비교함
        Then: 같은 (무늬, 랭크) 조합이 두 번 나타나지 않아야 함
        """
        # Given
        cards = CardFactory.create_deck()

        # When & Then
        for i, card1 in enumerate(cards):
            for j, card2 in enumerate(cards):
                if i != j:
                    assert not (
                        card1.suit == card2.suit and card1.rank == card2.rank
                    ), f"중복 카드 발견: {card1}"


class TestCardFactoryBySuit:
    """TC-FACTORY-003: 무늬별 카드 개수 테스트"""

    def test_each_suit_should_have_13_cards(self):
        """
        Given: 카드 팩토리가 52장을 생성함
        When: 무늬별로 카드를 분류함
        Then: 각 무늬가 정확히 13장씩 있어야 함
        """
        # Given
        cards = CardFactory.create_deck()

        # When
        spades = [card for card in cards if card.suit == Suit.SPADE]
        hearts = [card for card in cards if card.suit == Suit.HEART]
        diamonds = [card for card in cards if card.suit == Suit.DIAMOND]
        clubs = [card for card in cards if card.suit == Suit.CLUB]

        # Then
        assert len(spades) == 13
        assert len(hearts) == 13
        assert len(diamonds) == 13
        assert len(clubs) == 13

    def test_each_suit_should_have_all_ranks(self):
        """
        Given: 카드 팩토리가 52장을 생성함
        When: 각 무늬별로 랭크를 확인함
        Then: 각 무늬마다 A부터 K까지 모든 랭크가 있어야 함
        """
        # Given
        cards = CardFactory.create_deck()
        all_ranks = set(Rank)

        # When & Then
        for suit in Suit:
            suit_cards = [card for card in cards if card.suit == suit]
            suit_ranks = set(card.rank for card in suit_cards)

            assert suit_ranks == all_ranks, f"{suit} 무늬에 모든 랭크가 없습니다"


class TestCardFactoryConsistency:
    """카드 팩토리 일관성 테스트"""

    def test_multiple_deck_creations_should_have_same_structure(self):
        """
        Given: 카드 팩토리가 준비되어 있음
        When: 여러 번 덱을 생성함
        Then: 매번 동일한 구조(52장, 4무늬, 13랭크)를 가져야 함
        """
        # Given & When
        deck1 = CardFactory.create_deck()
        deck2 = CardFactory.create_deck()
        deck3 = CardFactory.create_deck()

        # Then
        assert len(deck1) == len(deck2) == len(deck3) == 52

        for deck in [deck1, deck2, deck3]:
            signatures = set(f"{card.suit}-{card.rank}" for card in deck)
            assert len(signatures) == 52