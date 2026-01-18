"""
Rank (랭크) 열거형

13개의 카드 랭크를 정의합니다.
"""

from enum import Enum


class Rank(Enum):
    """카드 랭크 열거형"""

    ACE = ("A", 1)
    TWO = ("2", 2)
    THREE = ("3", 3)
    FOUR = ("4", 4)
    FIVE = ("5", 5)
    SIX = ("6", 6)
    SEVEN = ("7", 7)
    EIGHT = ("8", 8)
    NINE = ("9", 9)
    TEN = ("10", 10)
    JACK = ("J", 11)
    QUEEN = ("Q", 12)
    KING = ("K", 13)

    def __init__(self, display, value):
        self._display = display
        self._value = value

    @property
    def display(self):
        """표시값 반환 (예: A, 2, J, Q, K)"""
        return self._display

    @property
    def value(self):
        """숫자값 반환 (1-13)"""
        return self._value

    def __str__(self):
        return self._display