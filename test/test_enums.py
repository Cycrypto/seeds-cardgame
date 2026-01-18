"""
Suit & Rank Enumeration 테스트

TC-ENUM-001 ~ TC-ENUM-002: 무늬와 랭크 열거형 정의 테스트
"""

import pytest
from src.domain.suit import Suit
from src.domain.rank import Rank


class TestSuitEnumeration:
    """TC-ENUM-001: 무늬 열거형 정의 테스트"""

    def test_four_suits_should_be_defined(self):
        """
        Given: Suit 열거형이 정의되어 있음
        When: 모든 무늬 값을 확인함
        Then: SPADE, HEART, DIAMOND, CLUB 4개가 정의되어 있어야 함
        """
        # Given & When
        suits = list(Suit)

        # Then
        assert len(suits) == 4
        assert Suit.SPADE in suits
        assert Suit.HEART in suits
        assert Suit.DIAMOND in suits
        assert Suit.CLUB in suits

    def test_suits_should_have_correct_symbols(self):
        """
        Given: 각 무늬가 정의되어 있음
        When: 무늬의 심볼을 확인함
        Then: 올바른 유니코드 심볼을 가져야 함
        """
        # Given & When & Then
        assert Suit.SPADE.symbol == "♠"
        assert Suit.HEART.symbol == "♥"
        assert Suit.DIAMOND.symbol == "♦"
        assert Suit.CLUB.symbol == "♣"

    def test_suits_should_have_correct_names(self):
        """
        Given: 각 무늬가 정의되어 있음
        When: 무늬의 한글 이름을 확인함
        Then: 올바른 한글 이름을 가져야 함
        """
        # Given & When & Then
        assert Suit.SPADE.korean_name == "스페이드"
        assert Suit.HEART.korean_name == "하트"
        assert Suit.DIAMOND.korean_name == "다이아몬드"
        assert Suit.CLUB.korean_name == "클로버"


class TestRankEnumeration:
    """TC-ENUM-002: 랭크 열거형 정의 테스트"""

    def test_thirteen_ranks_should_be_defined(self):
        """
        Given: Rank 열거형이 정의되어 있음
        When: 모든 랭크 값을 확인함
        Then: ACE부터 KING까지 13개가 정의되어 있어야 함
        """
        # Given & When
        ranks = list(Rank)

        # Then
        assert len(ranks) == 13
        assert Rank.ACE in ranks
        assert Rank.TWO in ranks
        assert Rank.THREE in ranks
        assert Rank.FOUR in ranks
        assert Rank.FIVE in ranks
        assert Rank.SIX in ranks
        assert Rank.SEVEN in ranks
        assert Rank.EIGHT in ranks
        assert Rank.NINE in ranks
        assert Rank.TEN in ranks
        assert Rank.JACK in ranks
        assert Rank.QUEEN in ranks
        assert Rank.KING in ranks

    def test_ranks_should_have_correct_display_values(self):
        """
        Given: 각 랭크가 정의되어 있음
        When: 랭크의 표시값을 확인함
        Then: 올바른 표시값을 가져야 함
        """
        # Given & When & Then
        assert Rank.ACE.display == "A"
        assert Rank.TWO.display == "2"
        assert Rank.THREE.display == "3"
        assert Rank.TEN.display == "10"
        assert Rank.JACK.display == "J"
        assert Rank.QUEEN.display == "Q"
        assert Rank.KING.display == "K"

    def test_ranks_should_be_in_correct_order(self):
        """
        Given: Rank 열거형이 정의되어 있음
        When: 랭크의 순서를 확인함
        Then: ACE부터 KING까지 올바른 순서여야 함
        """
        # Given
        ranks = list(Rank)

        # When & Then
        assert ranks[0] == Rank.ACE
        assert ranks[1] == Rank.TWO
        assert ranks[12] == Rank.KING