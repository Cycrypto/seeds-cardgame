"""
통합 테스트 (Integration Tests)

TC-INTEGRATION-001 ~ TC-INTEGRATION-004: 전체 게임 시나리오, 52장 뽑기, 카드 보존, 통계 정확성 테스트
"""

import pytest
from src.application.game import Game
from src.domain.suit import Suit
from src.domain.rank import Rank
from src.domain.game_state import GameState


class TestCompleteGamePlay:
    """TC-INTEGRATION-001: 완전한 게임 플레이 테스트"""

    def test_full_game_scenario_should_work_without_errors(self):
        """
        Given: 새로운 게임이 준비됨
        When: 게임 시작 → 카드 뽑기 → 통계 확인 → 재시작
        Then: 모든 단계가 에러 없이 실행되고 각 단계에서 상태가 정확해야 함
        """
        # Given
        game = Game()

        # 1. 게임 시작
        game.start()
        assert game.deck.get_remaining_count() == 52
        assert game.current_state == GameState.PLAYING

        # 2. 카드 뽑기
        game.draw_card()
        assert game.history.get_total_drawn_count() == 1

        game.draw_multiple_cards(10)
        assert game.history.get_total_drawn_count() == 11
        assert game.deck.get_remaining_count() == 41

        # 3. 통계 확인
        stats = game.get_statistics()
        assert stats['total_drawn_count'] == 11
        assert stats['session_count'] == 1

        # 각 무늬별 뽑은 카드 + 남은 카드 = 13 확인
        for suit in Suit:
            drawn = stats['drawn_by_suit'][suit]
            remaining = stats['remaining_by_suit'][suit]
            assert drawn + remaining == 13

        # 4. 재시작
        game.restart()
        assert game.deck.get_remaining_count() == 52
        assert game.history.get_total_drawn_count() == 0
        assert game.session_count == 2

    def test_complete_game_with_shuffle(self):
        """
        Given: 게임이 시작됨
        When: 카드 뽑기 → 섞기 → 더 뽑기
        Then: 모든 작업이 정상 수행되어야 함
        """
        # Given
        game = Game()
        game.start()

        # When
        game.draw_multiple_cards(20)
        assert game.deck.get_remaining_count() == 32

        game.shuffle_deck()
        assert game.deck.get_remaining_count() == 32  # 섞어도 개수 유지

        game.draw_multiple_cards(15)

        # Then
        assert game.deck.get_remaining_count() == 17
        assert game.history.get_total_drawn_count() == 35


class TestDrawAll52Cards:
    """TC-INTEGRATION-002: 52장 모두 뽑기 테스트"""

    def test_should_be_able_to_draw_all_52_cards(self):
        """
        Given: 게임이 시작됨
        When: 52장을 모두 뽑음
        Then: 52장이 모두 히스토리에 기록되고 덱이 비어야 함
        """
        # Given
        game = Game()
        game.start()

        # When
        all_cards = []
        for _ in range(52):
            all_cards.append(game.draw_card())

        # Then
        assert len(all_cards) == 52
        assert game.deck.is_empty()
        assert game.history.get_total_drawn_count() == 52
        assert game.current_state == GameState.FINISHED

    def test_cannot_draw_after_all_cards_are_drawn(self):
        """
        Given: 52장을 모두 뽑음
        When: 추가로 뽑으려 시도함
        Then: 에러가 발생해야 함
        """
        # Given
        game = Game()
        game.start()

        for _ in range(52):
            game.draw_card()

        # When & Then
        with pytest.raises(ValueError):
            game.draw_card()

    def test_all_drawn_cards_should_be_unique(self):
        """
        Given: 게임이 시작됨
        When: 52장을 모두 뽑음
        Then: 모든 카드가 고유해야 함 (중복 없음)
        """
        # Given
        game = Game()
        game.start()

        # When
        all_cards = []
        for _ in range(52):
            all_cards.append(game.draw_card())

        # Then
        card_signatures = [f"{card.suit}-{card.rank}" for card in all_cards]
        unique_signatures = set(card_signatures)

        assert len(unique_signatures) == 52
        assert len(card_signatures) == 52


class TestCardConservationLaw:
    """TC-INTEGRATION-003: 카드 보존 법칙 테스트"""

    def test_conservation_law_always_holds(self):
        """
        Given: 게임이 시작됨
        When: 임의의 횟수만큼 카드를 뽑음
        Then: 항상 (남은 카드 수 + 뽑은 카드 수 = 52)가 성립해야 함
        """
        # Given
        game = Game()
        game.start()

        # When & Then
        draws = [5, 10, 3, 7, 12, 8, 5]

        for count in draws:
            if game.deck.get_remaining_count() >= count:
                game.draw_multiple_cards(count)

            remaining = game.deck.get_remaining_count()
            drawn = game.history.get_total_drawn_count()

            # 카드 보존 법칙 확인
            assert remaining + drawn == 52

    def test_conservation_law_after_restart(self):
        """
        Given: 게임이 진행되어 일부 카드를 뽑음
        When: 게임을 재시작함
        Then: 재시작 후에도 보존 법칙이 성립해야 함
        """
        # Given
        game = Game()
        game.start()
        game.draw_multiple_cards(25)

        # When
        game.restart()

        # Then
        remaining = game.deck.get_remaining_count()
        drawn = game.history.get_total_drawn_count()
        assert remaining + drawn == 52
        assert remaining == 52
        assert drawn == 0


class TestSuitStatisticsAccuracy:
    """TC-INTEGRATION-004: 무늬별 통계 정확성 테스트"""

    def test_suit_statistics_should_be_consistent(self):
        """
        Given: 게임이 진행되어 일부 카드를 뽑음
        When: 무늬별 통계를 계산함
        Then: 각 무늬의 (남은 카드 + 뽑은 카드 = 13)이 성립해야 함
        """
        # Given
        game = Game()
        game.start()
        game.draw_multiple_cards(20)

        # When
        stats = game.get_statistics()

        # Then
        for suit in Suit:
            remaining = stats['remaining_by_suit'][suit]
            drawn = stats['drawn_by_suit'][suit]

            # 각 무늬마다 총 13장
            assert remaining + drawn == 13

    def test_total_drawn_should_match_sum_of_suits(self):
        """
        Given: 게임이 진행됨
        When: 통계를 계산함
        Then: 총 뽑은 카드 수 = 무늬별 뽑은 카드 수의 합
        """
        # Given
        game = Game()
        game.start()
        game.draw_multiple_cards(30)

        # When
        stats = game.get_statistics()

        # Then
        total_drawn = stats['total_drawn_count']
        sum_by_suits = sum(stats['drawn_by_suit'].values())

        assert total_drawn == sum_by_suits
        assert total_drawn == 30

    def test_total_remaining_should_match_sum_of_suits(self):
        """
        Given: 게임이 진행됨
        When: 통계를 계산함
        Then: 총 남은 카드 수 = 무늬별 남은 카드 수의 합
        """
        # Given
        game = Game()
        game.start()
        game.draw_multiple_cards(18)

        # When
        stats = game.get_statistics()
        remaining = game.deck.get_remaining_count()

        # Then
        sum_remaining_by_suits = sum(stats['remaining_by_suit'].values())

        assert remaining == sum_remaining_by_suits
        assert remaining == 34


class TestComplexScenarios:
    """복잡한 시나리오 테스트"""

    def test_multiple_sessions_with_different_draws(self):
        """
        Given: 게임이 준비됨
        When: 여러 세션에서 다른 패턴으로 카드를 뽑음
        Then: 각 세션이 독립적으로 정확히 작동해야 함
        """
        # Given
        game = Game()

        # 세션 1
        game.start()
        game.draw_multiple_cards(10)
        assert game.history.get_total_drawn_count() == 10

        # 세션 2
        game.restart()
        game.draw_multiple_cards(25)
        assert game.history.get_total_drawn_count() == 25
        assert game.session_count == 2

        # 세션 3
        game.restart()
        game.draw_card()
        game.draw_card()
        game.draw_card()
        assert game.history.get_total_drawn_count() == 3
        assert game.session_count == 3

    def test_filter_and_statistics_consistency(self):
        """
        Given: 게임이 진행되어 카드를 뽑음
        When: 필터링과 통계를 모두 확인함
        Then: 필터링 결과와 통계가 일치해야 함
        """
        # Given
        game = Game()
        game.start()
        game.draw_multiple_cards(40)

        # When
        stats = game.get_statistics()
        heart_cards = game.history.filter_by_suit(Suit.HEART)

        # Then
        assert len(heart_cards) == stats['drawn_by_suit'][Suit.HEART]

        # 모든 무늬에 대해 확인
        for suit in Suit:
            filtered_cards = game.history.filter_by_suit(suit)
            assert len(filtered_cards) == stats['drawn_by_suit'][suit]

    def test_shuffle_does_not_affect_card_conservation(self):
        """
        Given: 게임이 진행됨
        When: 카드 뽑기와 섞기를 반복함
        Then: 보존 법칙이 항상 유지되어야 함
        """
        # Given
        game = Game()
        game.start()

        # When & Then
        for _ in range(5):
            if game.deck.get_remaining_count() >= 5:
                game.draw_multiple_cards(5)
                game.shuffle_deck()

                remaining = game.deck.get_remaining_count()
                drawn = game.history.get_total_drawn_count()

                assert remaining + drawn == 52