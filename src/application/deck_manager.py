"""
Deck Manager (덱 관리자)

52장의 카드 덱을 생성, 관리, 섞기, 뽑기 등의 작업을 담당합니다.
"""

import random
from typing import List, Dict
from src.domain.card import Card
from src.domain.suit import Suit
from src.application.card_factory import CardFactory


class DeckManager:
    """
    덱 관리자

    카드 덱의 초기화, 섞기, 뽑기, 남은 카드 수 확인 등을 관리합니다.
    """

    def __init__(self):
        """덱 매니저를 초기화합니다."""
        self.cards: List[Card] = []

    def initialize(self):
        """
        52장의 카드로 덱을 초기화합니다.

        카드 팩토리를 사용하여 표준 52장 덱을 생성합니다.
        """
        self.cards = CardFactory.create_deck()

    def shuffle(self):
        """
        Fisher-Yates 알고리즘을 사용하여 카드를 무작위로 섞습니다.

        덱이 비어있을 때는 섞기를 수행하지 않습니다.
        """
        if len(self.cards) > 0:
            random.shuffle(self.cards)

    def draw_card(self) -> Card:
        """
        덱 맨 위에서 카드 한 장을 뽑습니다.

        Returns:
            Card: 뽑은 카드

        Raises:
            ValueError: 덱이 비어있을 때

        Examples:
            >>> deck = DeckManager()
            >>> deck.initialize()
            >>> card = deck.draw_card()
            >>> deck.get_remaining_count()
            51
        """
        if self.is_empty():
            raise ValueError("덱이 비어있습니다")

        return self.cards.pop(0)

    def draw_multiple(self, count: int) -> List[Card]:
        """
        덱에서 여러 장의 카드를 뽑습니다.

        Args:
            count (int): 뽑을 카드의 수

        Returns:
            List[Card]: 뽑은 카드들의 리스트

        Raises:
            ValueError: count가 0 이하일 때
            ValueError: 남은 카드보다 많이 요청했을 때

        Examples:
            >>> deck = DeckManager()
            >>> deck.initialize()
            >>> cards = deck.draw_multiple(5)
            >>> len(cards)
            5
        """
        if count <= 0:
            raise ValueError("최소 1장 이상 뽑아야 합니다")

        if count > self.get_remaining_count():
            raise ValueError("카드가 부족합니다")

        drawn_cards = []
        for _ in range(count):
            drawn_cards.append(self.draw_card())

        return drawn_cards

    def get_remaining_count(self) -> int:
        """
        덱에 남아있는 카드 수를 반환합니다.

        Returns:
            int: 남은 카드 수 (0-52)

        Examples:
            >>> deck = DeckManager()
            >>> deck.initialize()
            >>> deck.get_remaining_count()
            52
        """
        return len(self.cards)

    def is_empty(self) -> bool:
        """
        덱이 비어있는지 확인합니다.

        Returns:
            bool: 덱이 비어있으면 True, 아니면 False

        Examples:
            >>> deck = DeckManager()
            >>> deck.is_empty()
            True
            >>> deck.initialize()
            >>> deck.is_empty()
            False
        """
        return len(self.cards) == 0

    def get_remaining_by_suit(self) -> Dict[Suit, int]:
        """
        무늬별 남은 카드 수를 반환합니다.

        Returns:
            Dict[Suit, int]: 각 무늬별 남은 카드 수

        Examples:
            >>> deck = DeckManager()
            >>> deck.initialize()
            >>> counts = deck.get_remaining_by_suit()
            >>> counts[Suit.HEART]
            13
        """
        counts = {suit: 0 for suit in Suit}

        for card in self.cards:
            counts[card.suit] += 1

        return counts