"""
Card Factory (카드 팩토리)

표준 52장의 트럼프 카드를 생성하는 팩토리 클래스
"""

from typing import List
from src.domain.card import Card
from src.domain.suit import Suit
from src.domain.rank import Rank


class CardFactory:
    """
    카드 생성 팩토리

    표준 52장(4개 무늬 × 13개 랭크)의 트럼프 카드를 생성합니다.
    """

    @staticmethod
    def create_deck() -> List[Card]:
        """
        표준 52장의 카드 덱을 생성합니다.

        Returns:
            List[Card]: 52장의 고유한 카드 리스트

        Examples:
            >>> cards = CardFactory.create_deck()
            >>> len(cards)
            52
        """
        cards = []

        # 4개 무늬를 순회
        for suit in Suit:
            # 각 무늬마다 13개 랭크를 순회
            for rank in Rank:
                card = Card(suit, rank)
                cards.append(card)

        return cards

    @staticmethod
    def create_card(suit: Suit, rank: Rank) -> Card:
        """
        특정 무늬와 랭크의 카드를 생성합니다.

        Args:
            suit (Suit): 카드 무늬
            rank (Rank): 카드 랭크

        Returns:
            Card: 생성된 카드

        Examples:
            >>> card = CardFactory.create_card(Suit.HEART, Rank.ACE)
            >>> str(card)
            '♥ A'
        """
        return Card(suit, rank)

    @staticmethod
    def create_suit_cards(suit: Suit) -> List[Card]:
        """
        특정 무늬의 모든 카드(13장)를 생성합니다.

        Args:
            suit (Suit): 카드 무늬

        Returns:
            List[Card]: 해당 무늬의 13장 카드

        Examples:
            >>> hearts = CardFactory.create_suit_cards(Suit.HEART)
            >>> len(hearts)
            13
        """
        return [Card(suit, rank) for rank in Rank]