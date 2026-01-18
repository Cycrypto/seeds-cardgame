"""
Color (색상) 열거형

카드의 색상을 정의합니다.
"""

from enum import Enum


class Color(Enum):
    """카드 색상 열거형"""

    RED = "RED"
    BLACK = "BLACK"

    def __str__(self):
        return self.value