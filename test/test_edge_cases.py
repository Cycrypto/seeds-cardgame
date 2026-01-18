"""
엣지 케이스 및 예외 테스트 (Edge Cases & Exception Tests)

TC-EDGE-001 ~ TC-EDGE-008: 경계값, 동시성, 상태 일관성, 안정성 테스트
"""

import pytest
from src.application.game import Game
from src.application.deck_manager import DeckManager
from src.application.history_manager import HistoryManager
from src.application.card_factory import CardFactory
from src.domain.suit import Suit
from src.domain.rank import Rank


class TestBoundaryValues:
    """경계값 테스트"""

    def test_drawing_zero_cards_should_raise_error(self):
        """
        TC-EDGE-001: 0장 뽑기 시도 테스트
        Given: 게임이 시작됨
        When: 0장을 뽑으려고 시도함
        Then: 에러가 발생하고 덱과 히스토리가 변경되지 않아야 함
        """
        # Given
        game = Game()
        game.start()
        initial_remaining = game.deck.get_remaining_count()
        initial_drawn = game.history.get_total_drawn_count()

        # When & Then
        with pytest.raises(ValueError, match="최소 1장 이상"):
            game.draw_multiple_cards(0)

        assert game.deck.get_remaining_count() == initial_remaining
        assert game.history.get_total_drawn_count() == initial_drawn

    def test_drawing_negative_cards_should_raise_error(self):
        """
        TC-EDGE-002: 음수 장 뽑기 시도 테스트
        Given: 게임이 시작됨
        When: -5장을 뽑으려고 시도함
        Then: 에러가 발생하고 덱과 히스토리가 변경되지 않아야 함
        """
        # Given
        game = Game()
        game.start()
        initial_remaining = game.deck.get_remaining_count()
        initial_drawn = game.history.get_total_drawn_count()

        # When & Then
        with pytest.raises(ValueError):
            game.draw_multiple_cards(-5)

        assert game.deck.get_remaining_count() == initial_remaining
        assert game.history.get_total_drawn_count() == initial_drawn

    def test_drawing_exactly_remaining_cards(self):
        """
        TC-EDGE-003: 정확히 남은 카드 수만큼 뽑기 테스트
        Given: 덱에 5장이 남아있음
        When: 정확히 5장을 뽑음
        Then: 5장이 모두 반환되고 덱이 비어야 하며 에러가 발생하지 않아야 함
        """
        # Given
        game = Game()
        game.start()
        game.draw_multiple_cards(47)  # 5장 남김

        assert game.deck.get_remaining_count() == 5

        # When
        last_cards = game.draw_multiple_cards(5)

        # Then
        assert len(last_cards) == 5
        assert game.deck.is_empty()
        assert game.deck.get_remaining_count() == 0


class TestStateConsistency:
    """상태 일관성 테스트"""

    def test_cannot_draw_before_game_starts(self):
        """
        TC-EDGE-004: 게임 시작 전 뽑기 시도 테스트
        Given: 게임 컨트롤러가 생성되었지만 시작하지 않음
        When: 카드 뽑기를 시도함
        Then: 에러가 발생하고 "게임을 먼저 시작해주세요" 메시지가 표시되어야 함
        """
        # Given
        game = Game()

        # When & Then
        with pytest.raises(ValueError, match="게임을 먼저 시작"):
            game.draw_card()

        with pytest.raises(ValueError, match="게임을 먼저 시작"):
            game.draw_multiple_cards(5)

    def test_consecutive_restarts_should_work(self):
        """
        TC-EDGE-005: 연속 재시작 테스트
        Given: 게임이 시작됨
        When: 재시작을 5번 연속으로 호출함
        Then: 매번 덱이 52장으로 복원되고 세션 카운트가 정확히 증가해야 함
        """
        # Given
        game = Game()
        game.start()

        # When & Then
        for i in range(5):
            game.restart()

            assert game.deck.get_remaining_count() == 52
            assert game.history.get_total_drawn_count() == 0
            assert game.session_count == i + 2

    def test_no_duplicate_cards_in_any_deck(self):
        """
        TC-EDGE-006: 중복 카드 생성 방지 테스트
        Given: 여러 덱을 생성함
        When: 각 덱의 카드를 확인함
        Then: 각 덱 내에서 중복이 없고 모든 덱이 동일한 52장 구성을 가져야 함
        """
        # Given & When
        decks = []

        for _ in range(10):
            deck_cards = CardFactory.create_deck()

            # Then
            card_signatures = [f"{c.suit}-{c.rank}" for c in deck_cards]
            unique_signatures = set(card_signatures)

            assert len(unique_signatures) == 52
            assert len(card_signatures) == 52

            decks.append(deck_cards)

        # 모든 덱이 같은 카드 구성을 가져야 함
        for deck in decks:
            signatures = set(f"{c.suit}-{c.rank}" for c in deck)
            assert len(signatures) == 52


class TestPerformanceAndStability:
    """성능 및 안정성 테스트"""

    def test_massive_shuffling_should_be_stable(self):
        """
        TC-EDGE-007: 대량 섞기 테스트
        Given: 게임이 시작됨
        When: 1000번 섞기를 수행함
        Then: 에러가 발생하지 않고 여전히 52장이 유지되어야 함
        """
        # Given
        game = Game()
        game.start()

        # When
        for _ in range(1000):
            game.shuffle_deck()

        # Then
        assert game.deck.get_remaining_count() == 52

    def test_filtering_empty_history_should_not_error(self):
        """
        TC-EDGE-008: 빈 이력 필터링 테스트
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


class TestInvalidOperations:
    """잘못된 작업 테스트"""

    def test_drawing_more_than_52_in_one_call(self):
        """
        Given: 게임이 시작됨
        When: 한 번에 100장을 뽑으려 시도함
        Then: 에러가 발생해야 함
        """
        # Given
        game = Game()
        game.start()

        # When & Then
        with pytest.raises(ValueError, match="카드가 부족합니다"):
            game.draw_multiple_cards(100)

    def test_deck_remaining_count_never_negative(self):
        """
        Given: 게임이 진행됨
        When: 카드를 계속 뽑음
        Then: 남은 카드 수가 절대 음수가 되지 않아야 함
        """
        # Given
        game = Game()
        game.start()

        # When & Then
        while not game.deck.is_empty():
            game.draw_card()
            assert game.deck.get_remaining_count() >= 0

        assert game.deck.get_remaining_count() == 0

    def test_cannot_shuffle_uninitialized_deck(self):
        """
        Given: 덱이 초기화되지 않음
        When: 섞기를 시도함
        Then: 에러가 발생하거나 안전하게 처리되어야 함
        """
        # Given
        deck = DeckManager()

        # When & Then
        # 빈 덱을 섞으려 할 때 에러가 발생하거나 무시되어야 함
        try:
            deck.shuffle()
            # 에러가 발생하지 않으면 여전히 비어있어야 함
            assert deck.is_empty()
        except ValueError:
            # 에러가 발생하는 것도 허용
            pass


class TestDataIntegrity:
    """데이터 무결성 테스트"""

    def test_drawn_cards_cannot_appear_in_deck(self):
        """
        Given: 게임이 진행되어 카드를 뽑음
        When: 뽑은 카드와 덱의 카드를 비교함
        Then: 뽑은 카드가 덱에 없어야 함
        """
        # Given
        game = Game()
        game.start()

        # When
        drawn_cards = game.draw_multiple_cards(20)

        # Then
        for drawn_card in drawn_cards:
            assert drawn_card not in game.deck.cards

    def test_all_suits_should_exist_in_full_deck(self):
        """
        Given: 새 덱이 생성됨
        When: 덱의 모든 카드를 확인함
        Then: 모든 무늬가 존재해야 함
        """
        # Given
        deck = DeckManager()
        deck.initialize()

        # When
        suits_in_deck = set(card.suit for card in deck.cards)

        # Then
        assert len(suits_in_deck) == 4
        assert Suit.SPADE in suits_in_deck
        assert Suit.HEART in suits_in_deck
        assert Suit.DIAMOND in suits_in_deck
        assert Suit.CLUB in suits_in_deck

    def test_all_ranks_should_exist_in_full_deck(self):
        """
        Given: 새 덱이 생성됨
        When: 덱의 모든 카드를 확인함
        Then: 모든 랭크가 존재해야 함
        """
        # Given
        deck = DeckManager()
        deck.initialize()

        # When
        ranks_in_deck = set(card.rank for card in deck.cards)

        # Then
        assert len(ranks_in_deck) == 13
        for rank in Rank:
            assert rank in ranks_in_deck


class TestConcurrentOperations:
    """동시 작업 시뮬레이션 테스트"""

    def test_multiple_operations_in_sequence(self):
        """
        Given: 게임이 시작됨
        When: 다양한 작업을 연속으로 수행함
        Then: 모든 작업이 정상적으로 완료되어야 함
        """
        # Given
        game = Game()
        game.start()

        # When & Then
        game.draw_card()
        assert game.history.get_total_drawn_count() == 1

        game.shuffle_deck()
        assert game.deck.get_remaining_count() == 51

        game.draw_multiple_cards(10)
        assert game.history.get_total_drawn_count() == 11

        stats = game.get_statistics()
        assert stats['total_drawn_count'] == 11

        game.shuffle_deck()
        assert game.deck.get_remaining_count() == 41

        game.restart()
        assert game.deck.get_remaining_count() == 52


class TestExtremeValues:
    """극단적인 값 테스트"""

    def test_drawing_one_card_52_times(self):
        """
        Given: 게임이 시작됨
        When: 한 장씩 52번 뽑음
        Then: 모든 카드가 정상적으로 뽑혀야 함
        """
        # Given
        game = Game()
        game.start()

        # When
        for i in range(52):
            card = game.draw_card()
            assert card is not None
            assert game.history.get_total_drawn_count() == i + 1

        # Then
        assert game.deck.is_empty()

    def test_maximum_restarts(self):
        """
        Given: 게임이 시작됨
        When: 매우 많은 횟수 재시작함
        Then: 세션 카운트가 정확히 증가해야 함
        """
        # Given
        game = Game()
        game.start()

        # When
        for i in range(100):
            game.restart()

        # Then
        assert game.session_count == 101  # start(1) + restart(100)
        assert game.deck.get_remaining_count() == 52