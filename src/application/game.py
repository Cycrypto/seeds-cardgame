"""
Game (게임 컨트롤러)

전체 게임 세션을 관리하고 각 컴포넌트 간의 조정을 담당합니다.
"""

from typing import List, Dict
from src.domain.card import Card
from src.domain.suit import Suit
from src.domain.game_state import GameState
from src.application.deck_manager import DeckManager
from src.application.history_manager import HistoryManager


class Game:
    """
    게임 컨트롤러

    게임의 전체 흐름을 제어하고, 덱 매니저와 히스토리 매니저를 조율합니다.
    """

    def __init__(self):
        """게임 컨트롤러를 초기화합니다."""
        self.deck = DeckManager()
        self.history = HistoryManager()
        self.session_count = 0
        self.current_state = GameState.INITIALIZED

    def start(self):
        """
        게임을 시작합니다.

        - 덱을 52장으로 초기화
        - 카드를 섞음
        - 히스토리를 초기화
        - 게임 상태를 PLAYING으로 변경
        - 세션 카운트 증가

        Examples:
            >>> game = Game()
            >>> game.start()
            >>> game.current_state == GameState.PLAYING
            True
            >>> game.deck.get_remaining_count()
            52
        """
        self.deck.initialize()
        self.deck.shuffle()
        self.history.clear()
        self.session_count += 1
        self.current_state = GameState.PLAYING

    def restart(self):
        """
        게임을 재시작합니다.

        - 덱을 52장으로 복원
        - 카드를 다시 섞음
        - 히스토리를 초기화
        - 세션 카운트 증가

        Examples:
            >>> game = Game()
            >>> game.start()
            >>> game.draw_multiple_cards(10)
            >>> game.restart()
            >>> game.deck.get_remaining_count()
            52
        """
        self.deck.initialize()
        self.deck.shuffle()
        self.history.clear()
        self.session_count += 1
        self.current_state = GameState.PLAYING

    def draw_card(self) -> Card:
        """
        카드 한 장을 뽑습니다.

        - 덱에서 카드를 뽑음
        - 히스토리에 기록
        - 덱이 비면 게임 상태를 FINISHED로 변경

        Returns:
            Card: 뽑은 카드

        Raises:
            ValueError: 게임이 시작되지 않았을 때
            ValueError: 덱이 비어있을 때

        Examples:
            >>> game = Game()
            >>> game.start()
            >>> card = game.draw_card()
            >>> game.history.get_total_drawn_count()
            1
        """
        if self.current_state == GameState.INITIALIZED:
            raise ValueError("게임을 먼저 시작해주세요")

        # 덱에서 카드 뽑기
        drawn_card = self.deck.draw_card()

        # 히스토리에 기록
        self.history.add_card(drawn_card)

        # 덱이 비었으면 게임 종료 상태로 변경
        if self.deck.is_empty():
            self.current_state = GameState.FINISHED

        return drawn_card

    def draw_multiple_cards(self, count: int) -> List[Card]:
        """
        여러 장의 카드를 뽑습니다.

        Args:
            count (int): 뽑을 카드의 수

        Returns:
            List[Card]: 뽑은 카드들의 리스트

        Raises:
            ValueError: 게임이 시작되지 않았을 때
            ValueError: count가 0 이하일 때
            ValueError: 남은 카드보다 많이 요청했을 때

        Examples:
            >>> game = Game()
            >>> game.start()
            >>> cards = game.draw_multiple_cards(5)
            >>> len(cards)
            5
        """
        if self.current_state == GameState.INITIALIZED:
            raise ValueError("게임을 먼저 시작해주세요")

        # 덱에서 여러 장 뽑기
        drawn_cards = self.deck.draw_multiple(count)

        # 히스토리에 기록
        self.history.add_multiple(drawn_cards)

        # 덱이 비었으면 게임 종료 상태로 변경
        if self.deck.is_empty():
            self.current_state = GameState.FINISHED

        return drawn_cards

    def shuffle_deck(self):
        """
        현재 덱의 카드들을 섞습니다.

        뽑은 카드는 덱에 돌아가지 않고, 남은 카드들만 섞입니다.

        Examples:
            >>> game = Game()
            >>> game.start()
            >>> game.draw_card()
            >>> remaining_before = game.deck.get_remaining_count()
            >>> game.shuffle_deck()
            >>> game.deck.get_remaining_count() == remaining_before
            True
        """
        self.deck.shuffle()

    def get_statistics(self) -> Dict:
        """
        게임 통계를 계산하여 반환합니다.

        Returns:
            Dict: 통계 정보
                - total_drawn_count: 총 뽑은 카드 수
                - drawn_by_suit: 무늬별 뽑은 카드 수
                - remaining_by_suit: 무늬별 남은 카드 수
                - session_count: 세션 횟수

        Examples:
            >>> game = Game()
            >>> game.start()
            >>> game.draw_multiple_cards(10)
            >>> stats = game.get_statistics()
            >>> stats['total_drawn_count']
            10
        """
        return {
            'total_drawn_count': self.history.get_total_drawn_count(),
            'drawn_by_suit': self.history.get_count_by_suit(),
            'remaining_by_suit': self.deck.get_remaining_by_suit(),
            'session_count': self.session_count
        }