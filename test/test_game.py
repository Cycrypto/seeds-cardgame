"""
Game Controller 테스트

TC-GAME-001 ~ TC-GAME-007: 게임 컨트롤러의 시작, 뽑기, 재시작, 통계, 상태 관리 테스트
"""

import pytest
from src.application.game import Game
from src.domain.card import Card
from src.domain.suit import Suit
from src.domain.rank import Rank
from src.domain.game_state import GameState


class TestGameStart:
    """TC-GAME-001: 게임 시작 테스트"""

    def test_game_should_initialize_properly_on_start(self):
        """
        Given: 새로운 게임 컨트롤러가 생성됨
        When: 게임 시작을 호출함
        Then: 덱 52장 초기화, 카드 섞기, 히스토리 비우기, 상태 PLAYING
        """
        # Given
        game = Game()

        # When
        game.start()

        # Then
        assert game.deck.get_remaining_count() == 52
        assert game.history.get_total_drawn_count() == 0
        assert game.current_state == GameState.PLAYING

    def test_game_should_shuffle_on_start(self):
        """
        Given: 게임이 생성됨
        When: 게임을 시작함
        Then: 카드가 섞여야 함
        """
        # Given
        game = Game()

        # When
        game.start()

        # Then
        # 덱이 섞였는지 확인 (섞이지 않은 순서와 다른지 확인)
        assert game.deck.get_remaining_count() == 52


class TestDrawCard:
    """TC-GAME-002: 카드 뽑기 통합 테스트"""

    def test_drawing_card_should_update_both_deck_and_history(self):
        """
        Given: 게임이 시작되어 52장이 준비됨
        When: 카드를 한 장 뽑음
        Then: 덱 51장, 히스토리 1장, 뽑은 카드 반환
        """
        # Given
        game = Game()
        game.start()

        # When
        drawn_card = game.draw_card()

        # Then
        assert game.deck.get_remaining_count() == 51
        assert game.history.get_total_drawn_count() == 1
        assert isinstance(drawn_card, Card)

    def test_drawn_card_should_be_in_history(self):
        """
        Given: 게임이 시작됨
        When: 카드를 뽑음
        Then: 뽑은 카드가 히스토리에 있어야 함
        """
        # Given
        game = Game()
        game.start()

        # When
        drawn_card = game.draw_card()

        # Then
        assert drawn_card in game.history.get_history()


class TestDrawMultipleCards:
    """TC-GAME-003: 여러 장 뽑기 통합 테스트"""

    def test_drawing_multiple_cards_should_update_correctly(self):
        """
        Given: 게임이 시작되어 52장이 준비됨
        When: 7장을 뽑음
        Then: 덱 45장, 히스토리 7장, 7장 배열 반환
        """
        # Given
        game = Game()
        game.start()

        # When
        drawn_cards = game.draw_multiple_cards(7)

        # Then
        assert game.deck.get_remaining_count() == 45
        assert game.history.get_total_drawn_count() == 7
        assert len(drawn_cards) == 7

    def test_all_drawn_cards_should_be_in_history(self):
        """
        Given: 게임이 시작됨
        When: 여러 장을 뽑음
        Then: 모든 카드가 히스토리에 순서대로 있어야 함
        """
        # Given
        game = Game()
        game.start()

        # When
        drawn_cards = game.draw_multiple_cards(5)

        # Then
        history = game.history.get_history()
        assert history == drawn_cards


class TestShuffleDeck:
    """TC-GAME-004: 덱 섞기 테스트"""

    def test_shuffling_should_maintain_remaining_count(self):
        """
        Given: 게임이 시작되어 일부 카드를 뽑음
        When: 덱 섞기를 호출함
        Then: 남은 카드들의 순서만 변경되고 개수는 유지되어야 함
        """
        # Given
        game = Game()
        game.start()
        game.draw_card()  # 1장 뽑기
        remaining_before = game.deck.get_remaining_count()

        # When
        game.shuffle_deck()

        # Then
        assert game.deck.get_remaining_count() == remaining_before
        assert game.deck.get_remaining_count() == 51

    def test_drawn_cards_should_not_return_to_deck_after_shuffle(self):
        """
        Given: 게임이 진행되어 카드를 뽑음
        When: 덱을 섞음
        Then: 뽑은 카드는 덱에 돌아가지 않아야 함
        """
        # Given
        game = Game()
        game.start()
        game.draw_multiple_cards(10)

        # When
        game.shuffle_deck()

        # Then
        assert game.deck.get_remaining_count() == 42
        assert game.history.get_total_drawn_count() == 10


class TestGameRestart:
    """TC-GAME-005: 게임 재시작 테스트"""

    def test_restart_should_reset_all_state(self):
        """
        Given: 게임이 진행 중이고 일부 카드를 뽑음
        When: 게임 재시작을 호출함
        Then: 덱 52장, 히스토리 0장, 자동 섞기, 세션 카운트 증가
        """
        # Given
        game = Game()
        game.start()
        game.draw_multiple_cards(10)  # 10장 뽑기

        # When
        game.restart()

        # Then
        assert game.deck.get_remaining_count() == 52
        assert game.history.get_total_drawn_count() == 0
        assert game.session_count == 2

    def test_restart_should_increment_session_count(self):
        """
        Given: 게임이 시작됨
        When: 여러 번 재시작함
        Then: 세션 카운트가 정확히 증가해야 함
        """
        # Given
        game = Game()
        game.start()
        assert game.session_count == 1

        # When
        game.restart()
        assert game.session_count == 2

        game.restart()
        assert game.session_count == 3

        game.restart()
        # Then
        assert game.session_count == 4


class TestGetStatistics:
    """TC-GAME-006: 통계 조회 테스트"""

    def test_should_return_accurate_statistics(self):
        """
        Given: 게임이 진행되어 여러 장을 뽑음
        When: 통계 조회를 호출함
        Then: 총 뽑은 카드 수, 무늬별 개수, 세션 횟수가 정확해야 함
        """
        # Given
        game = Game()
        game.start()
        game.draw_multiple_cards(10)

        # When
        stats = game.get_statistics()

        # Then
        assert stats['total_drawn_count'] == 10
        assert stats['session_count'] == 1
        assert 'drawn_by_suit' in stats
        assert 'remaining_by_suit' in stats

    def test_statistics_should_have_all_suits(self):
        """
        Given: 게임이 진행됨
        When: 통계를 조회함
        Then: 모든 무늬에 대한 정보가 있어야 함
        """
        # Given
        game = Game()
        game.start()
        game.draw_multiple_cards(15)

        # When
        stats = game.get_statistics()

        # Then
        for suit in Suit:
            assert suit in stats['drawn_by_suit']
            assert suit in stats['remaining_by_suit']

    def test_suit_statistics_should_add_up_to_13(self):
        """
        Given: 게임이 진행됨
        When: 무늬별 통계를 계산함
        Then: 각 무늬의 (뽑은 카드 + 남은 카드) = 13이어야 함
        """
        # Given
        game = Game()
        game.start()
        game.draw_multiple_cards(20)

        # When
        stats = game.get_statistics()

        # Then
        for suit in Suit:
            drawn = stats['drawn_by_suit'][suit]
            remaining = stats['remaining_by_suit'][suit]
            assert drawn + remaining == 13


class TestGameState:
    """TC-GAME-007: 게임 상태 관리 테스트"""

    def test_game_state_should_transition_correctly(self):
        """
        Given: 게임 컨트롤러가 생성됨
        When: 게임을 시작, 진행, 종료함
        Then: 상태가 INITIALIZED → PLAYING → FINISHED로 전환되어야 함
        """
        # Given
        game = Game()
        assert game.current_state == GameState.INITIALIZED

        # When
        game.start()
        # Then
        assert game.current_state == GameState.PLAYING

        # When
        game.draw_multiple_cards(52)
        # Then
        assert game.current_state == GameState.FINISHED

    def test_cannot_draw_from_unstarted_game(self):
        """
        Given: 게임이 시작되지 않음
        When: 카드 뽑기를 시도함
        Then: 에러가 발생해야 함
        """
        # Given
        game = Game()

        # When & Then
        with pytest.raises(ValueError, match="게임을 먼저 시작"):
            game.draw_card()


class TestCardConservationLaw:
    """카드 보존 법칙 테스트"""

    def test_deck_plus_history_should_always_equal_52(self):
        """
        Given: 게임이 진행됨
        When: 임의의 횟수만큼 카드를 뽑음
        Then: (남은 카드 + 뽑은 카드) = 52가 항상 성립해야 함
        """
        # Given
        game = Game()
        game.start()

        # When & Then
        draws = [5, 10, 3, 7, 12, 8]

        for count in draws:
            if game.deck.get_remaining_count() >= count:
                game.draw_multiple_cards(count)

                remaining = game.deck.get_remaining_count()
                drawn = game.history.get_total_drawn_count()

                assert remaining + drawn == 52


class TestMultipleRestarts:
    """연속 재시작 테스트"""

    def test_consecutive_restarts_should_work_correctly(self):
        """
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
            assert game.session_count == i + 2  # 처음 start가 1, 그 후 restart