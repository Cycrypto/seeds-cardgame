"""
History Manager (이력 관리자)

뽑은 카드들의 순서와 이력을 기록하고 관리합니다.
"""

from typing import List, Dict
from src.domain.card import Card
from src.domain.suit import Suit
from src.domain.rank import Rank


class HistoryManager:
    """
    이력 관리자

    뽑은 카드들을 순서대로 기록하고, 필터링, 통계 등의 기능을 제공합니다.
    """

    def __init__(self):
        """히스토리 매니저를 초기화합니다."""
        self._drawn_cards: List[Card] = []

    def add_card(self, card: Card):
        """
        뽑은 카드를 이력에 추가합니다.

        Args:
            card (Card): 추가할 카드

        Examples:
            >>> history = HistoryManager()
            >>> card = Card(Suit.HEART, Rank.ACE)
            >>> history.add_card(card)
            >>> history.get_total_drawn_count()
            1
        """
        self._drawn_cards.append(card)

    def add_multiple(self, cards: List[Card]):
        """
        여러 장의 카드를 이력에 추가합니다.

        Args:
            cards (List[Card]): 추가할 카드들의 리스트

        Examples:
            >>> history = HistoryManager()
            >>> cards = [Card(Suit.HEART, Rank.ACE), Card(Suit.SPADE, Rank.KING)]
            >>> history.add_multiple(cards)
            >>> history.get_total_drawn_count()
            2
        """
        self._drawn_cards.extend(cards)

    def get_history(self) -> List[Card]:
        """
        전체 이력을 반환합니다.

        Returns:
            List[Card]: 뽑은 카드들의 리스트 (순서 보존)

        Examples:
            >>> history = HistoryManager()
            >>> history.add_card(Card(Suit.HEART, Rank.ACE))
            >>> len(history.get_history())
            1
        """
        return self._drawn_cards.copy()

    def get_total_drawn_count(self) -> int:
        """
        총 뽑은 카드 수를 반환합니다.

        Returns:
            int: 뽑은 카드의 총 개수

        Examples:
            >>> history = HistoryManager()
            >>> history.get_total_drawn_count()
            0
        """
        return len(self._drawn_cards)

    def filter_by_suit(self, suit: Suit) -> List[Card]:
        """
        특정 무늬의 카드만 필터링하여 반환합니다.

        Args:
            suit (Suit): 필터링할 무늬

        Returns:
            List[Card]: 해당 무늬의 카드들

        Examples:
            >>> history = HistoryManager()
            >>> history.add_card(Card(Suit.HEART, Rank.ACE))
            >>> history.add_card(Card(Suit.SPADE, Rank.KING))
            >>> hearts = history.filter_by_suit(Suit.HEART)
            >>> len(hearts)
            1
        """
        return [card for card in self._drawn_cards if card.suit == suit]

    def filter_by_rank(self, rank: Rank) -> List[Card]:
        """
        특정 랭크의 카드만 필터링하여 반환합니다.

        Args:
            rank (Rank): 필터링할 랭크

        Returns:
            List[Card]: 해당 랭크의 카드들

        Examples:
            >>> history = HistoryManager()
            >>> history.add_card(Card(Suit.HEART, Rank.ACE))
            >>> history.add_card(Card(Suit.SPADE, Rank.ACE))
            >>> aces = history.filter_by_rank(Rank.ACE)
            >>> len(aces)
            2
        """
        return [card for card in self._drawn_cards if card.rank == rank]

    def clear(self):
        """
        모든 이력을 초기화합니다.

        Examples:
            >>> history = HistoryManager()
            >>> history.add_card(Card(Suit.HEART, Rank.ACE))
            >>> history.clear()
            >>> history.get_total_drawn_count()
            0
        """
        self._drawn_cards.clear()

    def get_count_by_suit(self) -> Dict[Suit, int]:
        """
        무늬별로 뽑은 카드 수를 계산하여 반환합니다.

        Returns:
            Dict[Suit, int]: 각 무늬별 뽑은 카드 수

        Examples:
            >>> history = HistoryManager()
            >>> history.add_card(Card(Suit.HEART, Rank.ACE))
            >>> history.add_card(Card(Suit.HEART, Rank.TWO))
            >>> counts = history.get_count_by_suit()
            >>> counts[Suit.HEART]
            2
        """
        counts = {suit: 0 for suit in Suit}

        for card in self._drawn_cards:
            counts[card.suit] += 1

        return counts

    def get_count_by_rank(self) -> Dict[Rank, int]:
        """
        랭크별로 뽑은 카드 수를 계산하여 반환합니다.

        Returns:
            Dict[Rank, int]: 각 랭크별 뽑은 카드 수

        Examples:
            >>> history = HistoryManager()
            >>> history.add_card(Card(Suit.HEART, Rank.ACE))
            >>> history.add_card(Card(Suit.SPADE, Rank.ACE))
            >>> counts = history.get_count_by_rank()
            >>> counts[Rank.ACE]
            2
        """
        counts = {rank: 0 for rank in Rank}

        for card in self._drawn_cards:
            counts[card.rank] += 1

        return counts