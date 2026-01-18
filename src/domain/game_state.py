"""
GameState (게임 상태) 열거형

게임의 현재 상태를 정의합니다.
"""

from enum import Enum


class GameState(Enum):
    """게임 상태 열거형"""

    INITIALIZED = "INITIALIZED"  # 초기화됨
    PLAYING = "PLAYING"          # 진행 중
    FINISHED = "FINISHED"        # 종료됨

    def __str__(self):
        return self.value