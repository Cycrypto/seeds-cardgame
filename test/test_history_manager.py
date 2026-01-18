"""
History Manager 테스트

TC-HISTORY-001 ~ TC-HISTORY-008: 이력 관리자의 추가, 순서, 필터링, 통계 테스트
"""

import pytest
from src.application.history_manager import HistoryManager
from src.domain.card import Card
from src.domain.suit import Suit
from src.domain.rank import Rank


class TestHistoryInitialization:
    """TC-HISTORY-001: 이력 초기화 테스트"""

    def test_history_should_start_empty(self):
        """
        Given: 새로운 히스토리 매니저가 생성됨
        When: 초기 상태를 확인함
        Then: 뽑은 카드 수가 0이고 이력이 비어있어야 함
        """
        # Given
        history = HistoryManager()

        # When & Then
        assert history.get_total_drawn_count() == 0
        assert len(history.get_history()) == 0


class TestAddCard:
    """TC-HISTORY-002: 카드 추가 테스트"""

    def test_should_add_card_to_history(self):
        """
        Given: 빈 히스토리 매니저가 있음
        When: 하트 킹 카드를 추가함
        Then: 뽑은 카드 수가 1이 되고 이력에 하트 킹이 포함되어야 함
        """
        # Given
        history = HistoryManager()
        card = Card(Suit.HEART, Rank.KING)

        # When
        history.add_card(card)

        # Then
        assert history.get_total_drawn_count() == 1
        assert card in history.get_history()

    def test_should_increment_count_when_adding_card(self):
        """
        Given: 히스토리 매니저가 있음
        When: 여러 카드를 순차적으로 추가함
        Then: 추가할 때마다 카운트가 증가해야 함
        """
        # Given
        history = HistoryManager()

        # When & Then
        assert history.get_total_drawn_count() == 0

        history.add_card(Card(Suit.HEART, Rank.ACE))
        assert history.get_total_drawn_count() == 1

        history.add_card(Card(Suit.SPADE, Rank.KING))
        assert history.get_total_drawn_count() == 2

        history.add_card(Card(Suit.DIAMOND, Rank.QUEEN))
        assert history.get_total_drawn_count() == 3


class TestOrderPreservation:
    """TC-HISTORY-003: 순서 보존 테스트"""

    def test_cards_should_be_stored_in_order_added(self):
        """
        Given: 빈 히스토리 매니저가 있음
        When: 세 장의 카드를 순서대로 추가함 (A, B, C)
        Then: 이력의 순서가 A, B, C여야 함
        """
        # Given
        history = HistoryManager()
        card1 = Card(Suit.SPADE, Rank.ACE)
        card2 = Card(Suit.HEART, Rank.TWO)
        card3 = Card(Suit.CLUB, Rank.THREE)

        # When
        history.add_card(card1)
        history.add_card(card2)
        history.add_card(card3)

        # Then
        history_list = history.get_history()
        assert history_list[0] == card1
        assert history_list[1] == card2
        assert history_list[2] == card3


class TestAddMultipleCards:
    """TC-HISTORY-004: 여러 장 추가 테스트"""

    def test_should_add_multiple_cards_at_once(self):
        """
        Given: 빈 히스토리 매니저가 있음
        When: 5장의 카드를 한 번에 추가함
        Then: 뽑은 카드 수가 5가 되고 모든 카드가 순서대로 이력에 있어야 함
        """
        # Given
        history = HistoryManager()
        cards = [
            Card(Suit.SPADE, Rank.ACE),
            Card(Suit.HEART, Rank.TWO),
            Card(Suit.DIAMOND, Rank.THREE),
            Card(Suit.CLUB, Rank.FOUR),
            Card(Suit.SPADE, Rank.FIVE)
        ]

        # When
        history.add_multiple(cards)

        # Then
        assert history.get_total_drawn_count() == 5
        assert history.get_history() == cards


class TestFilterBySuit:
    """TC-HISTORY-005: 무늬별 필터링 테스트"""

    def test_should_filter_cards_by_suit(self):
        """
        Given: 여러 무늬의 카드가 이력에 있음
        When: 하트 무늬로 필터링함
        Then: 하트 카드만 반환되고 다른 무늬는 포함되지 않아야 함
        """
        # Given
        history = HistoryManager()
        history.add_card(Card(Suit.HEART, Rank.ACE))
        history.add_card(Card(Suit.SPADE, Rank.TWO))
        history.add_card(Card(Suit.HEART, Rank.THREE))
        history.add_card(Card(Suit.DIAMOND, Rank.FOUR))

        # When
        hearts = history.filter_by_suit(Suit.HEART)

        # Then
        assert len(hearts) == 2
        assert all(card.suit == Suit.HEART for card in hearts)

    def test_filter_should_return_empty_list_if_no_match(self):
        """
        Given: 하트와 스페이드 카드만 이력에 있음
        When: 클로버 무늬로 필터링함
        Then: 빈 리스트가 반환되어야 함
        """
        # Given
        history = HistoryManager()
        history.add_card(Card(Suit.HEART, Rank.ACE))
        history.add_card(Card(Suit.SPADE, Rank.KING))

        # When
        clubs = history.filter_by_suit(Suit.CLUB)

        # Then
        assert len(clubs) == 0
        assert clubs == []


class TestFilterByRank:
    """TC-HISTORY-006: 랭크별 필터링 테스트"""

    def test_should_filter_cards_by_rank(self):
        """
        Given: 여러 랭크의 카드가 이력에 있음
        When: 킹 랭크로 필터링함
        Then: 킹 카드만 반환되고 다른 랭크는 포함되지 않아야 함
        """
        # Given
        history = HistoryManager()
        history.add_card(Card(Suit.HEART, Rank.KING))
        history.add_card(Card(Suit.SPADE, Rank.ACE))
        history.add_card(Card(Suit.CLUB, Rank.KING))
        history.add_card(Card(Suit.DIAMOND, Rank.QUEEN))

        # When
        kings = history.filter_by_rank(Rank.KING)

        # Then
        assert len(kings) == 2
        assert all(card.rank == Rank.KING for card in kings)


class TestClearHistory:
    """TC-HISTORY-007: 이력 초기화(클리어) 테스트"""

    def test_should_clear_all_history(self):
        """
        Given: 10장의 카드가 이력에 있음
        When: 이력 초기화를 호출함
        Then: 뽑은 카드 수가 0이 되고 이력이 비어야 함
        """
        # Given
        history = HistoryManager()

        # 10장 추가
        for i in range(10):
            history.add_card(Card(Suit.HEART, Rank.ACE))

        assert history.get_total_drawn_count() == 10

        # When
        history.clear()

        # Then
        assert history.get_total_drawn_count() == 0
        assert len(history.get_history()) == 0


class TestCountBySuit:
    """TC-HISTORY-008: 무늬별 개수 계산 테스트"""

    def test_should_calculate_count_by_suit(self):
        """
        Given: 하트 3장, 스페이드 2장이 이력에 있음
        When: 무늬별 개수를 조회함
        Then: 하트는 3, 스페이드는 2, 다이아몬드와 클로버는 0이어야 함
        """
        # Given
        history = HistoryManager()
        history.add_card(Card(Suit.HEART, Rank.ACE))
        history.add_card(Card(Suit.HEART, Rank.TWO))
        history.add_card(Card(Suit.HEART, Rank.THREE))
        history.add_card(Card(Suit.SPADE, Rank.KING))
        history.add_card(Card(Suit.SPADE, Rank.QUEEN))

        # When
        counts = history.get_count_by_suit()

        # Then
        assert counts[Suit.HEART] == 3
        assert counts[Suit.SPADE] == 2
        assert counts.get(Suit.DIAMOND, 0) == 0
        assert counts.get(Suit.CLUB, 0) == 0

    def test_count_by_suit_should_return_dict(self):
        """
        Given: 히스토리에 카드가 있음
        When: 무늬별 개수를 조회함
        Then: 딕셔너리 형태로 반환되어야 함
        """
        # Given
        history = HistoryManager()
        history.add_card(Card(Suit.HEART, Rank.ACE))
        history.add_card(Card(Suit.SPADE, Rank.KING))

        # When
        counts = history.get_count_by_suit()

        # Then
        assert isinstance(counts, dict)
        assert sum(counts.values()) == 2


class TestCountByRank:
    """랭크별 개수 계산 테스트"""

    def test_should_calculate_count_by_rank(self):
        """
        Given: ACE 3장, KING 2장이 이력에 있음
        When: 랭크별 개수를 조회함
        Then: ACE는 3, KING은 2를 반환해야 함
        """
        # Given
        history = HistoryManager()
        history.add_card(Card(Suit.HEART, Rank.ACE))
        history.add_card(Card(Suit.SPADE, Rank.ACE))
        history.add_card(Card(Suit.DIAMOND, Rank.ACE))
        history.add_card(Card(Suit.HEART, Rank.KING))
        history.add_card(Card(Suit.CLUB, Rank.KING))

        # When
        counts = history.get_count_by_rank()

        # Then
        assert counts[Rank.ACE] == 3
        assert counts[Rank.KING] == 2


class TestEmptyHistoryFiltering:
    """빈 이력 필터링 테스트"""

    def test_filtering_empty_history_should_return_empty_list(self):
        """
        Given: 빈 히스토리 매니저가 있음
        When: 무늬별 또는 랭크별 필터링을 수행함
        Then: 빈 배열이 반환되고 에러가 발생하지 않아야 함
        """
        # Given
        history = HistoryManager()

        # When
        hearts = history.filter_by_suit(Suit.HEART)
        kings = history.filter_by_rank(Rank.KING)

        # Then
        assert hearts == []
        assert kings == []
        assert len(hearts) == 0
        assert len(kings) == 0


class TestHistoryCapacity:
    """이력 용량 테스트"""

    def test_should_handle_maximum_52_cards(self):
        """
        Given: 히스토리 매니저가 있음
        When: 52장의 카드를 모두 추가함
        Then: 52장이 모두 정확히 기록되어야 함
        """
        # Given
        history = HistoryManager()
        cards = []

        for suit in Suit:
            for rank in Rank:
                cards.append(Card(suit, rank))

        # When
        history.add_multiple(cards)

        # Then
        assert history.get_total_drawn_count() == 52
        assert len(history.get_history()) == 52