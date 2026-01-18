"""
Suit (무늬) 열거형

4개의 트럼프 카드 무늬를 정의합니다.
"""

from enum import Enum


class Suit(Enum):
    """카드 무늬 열거형"""

    SPADE = ("♠", "스페이드", "BLACK")
    HEART = ("♥", "하트", "RED")
    DIAMOND = ("♦", "다이아몬드", "RED")
    CLUB = ("♣", "클로버", "BLACK")

    def __init__(self, symbol, korean_name, color):
        self._symbol = symbol
        self._korean_name = korean_name
        self._color = color

    @property
    def symbol(self):
        """무늬 심볼 반환 (예: ♠, ♥)"""
        return self._symbol

    @property
    def korean_name(self):
        """한글 이름 반환 (예: 스페이드, 하트)"""
        return self._korean_name

    @property
    def color_name(self):
        """색상 이름 반환 (RED 또는 BLACK)"""
        return self._color

    def __str__(self):
        return self._symbol