"""
Card (카드) 엔티티

개별 트럼프 카드를 나타내는 도메인 객체
"""

from src.domain.suit import Suit
from src.domain.rank import Rank
from src.domain.color import Color


class Card:
    """
    카드 엔티티

    Attributes:
        suit (Suit): 카드 무늬
        rank (Rank): 카드 랭크
        color (Color): 카드 색상 (무늬에 따라 자동 할당)
    """

    def __init__(self, suit: Suit, rank: Rank):
        """
        카드 생성

        Args:
            suit (Suit): 카드 무늬
            rank (Rank): 카드 랭크
        """
        self._suit = suit
        self._rank = rank
        self._color = self._determine_color(suit)

    @staticmethod
    def _determine_color(suit: Suit) -> Color:
        """
        무늬에 따라 색상을 결정합니다.

        Args:
            suit (Suit): 카드 무늬

        Returns:
            Color: RED (하트, 다이아몬드) 또는 BLACK (스페이드, 클로버)
        """
        if suit in (Suit.HEART, Suit.DIAMOND):
            return Color.RED
        else:
            return Color.BLACK

    @property
    def suit(self) -> Suit:
        """카드 무늬 반환"""
        return self._suit

    @suit.setter
    def suit(self, value):
        """카드 무늬는 불변이므로 변경 불가"""
        raise AttributeError("카드의 무늬는 변경할 수 없습니다")

    @property
    def rank(self) -> Rank:
        """카드 랭크 반환"""
        return self._rank

    @rank.setter
    def rank(self, value):
        """카드 랭크는 불변이므로 변경 불가"""
        raise AttributeError("카드의 랭크는 변경할 수 없습니다")

    @property
    def color(self) -> Color:
        """카드 색상 반환"""
        return self._color

    @color.setter
    def color(self, value):
        """카드 색상은 불변이므로 변경 불가"""
        raise AttributeError("카드의 색상은 변경할 수 없습니다")

    def equals(self, other) -> bool:
        """
        다른 카드와 동등성을 비교합니다.

        Args:
            other (Card): 비교할 카드

        Returns:
            bool: 무늬와 랭크가 같으면 True
        """
        if not isinstance(other, Card):
            return False
        return self.suit == other.suit and self.rank == other.rank

    def __eq__(self, other) -> bool:
        """동등성 비교 연산자"""
        return self.equals(other)

    def __ne__(self, other) -> bool:
        """부등성 비교 연산자"""
        return not self.equals(other)

    def __hash__(self):
        """해시 값 반환 (set, dict에서 사용)"""
        return hash((self.suit, self.rank))

    def __str__(self) -> str:
        """
        카드를 읽기 쉬운 문자열로 반환합니다.

        Returns:
            str: "무늬 랭크" 형식 (예: "♥ A", "♠ K")
        """
        return f"{self.suit.symbol} {self.rank.display}"

    def __repr__(self) -> str:
        """카드의 표현 문자열"""
        return f"Card({self.suit.name}, {self.rank.name})"