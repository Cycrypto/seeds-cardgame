"""
Card Entity 테스트

TC-CARD-001 ~ TC-CARD-005: 카드 엔티티의 생성, 색상, 불변성, 동등성, 문자열 표현 테스트
"""

import pytest
from src.domain.card import Card
from src.domain.suit import Suit
from src.domain.rank import Rank
from src.domain.color import Color


class TestCardCreation:
    """TC-CARD-001: 카드 생성 테스트"""

    def test_card_should_have_suit_rank_and_color(self):
        """
        Given: 무늬가 "HEART"이고 랭크가 "ACE"인 카드를 생성하려고 함
        When: 새로운 카드 객체를 생성함
        Then: 카드의 무늬는 "HEART", 랭크는 "ACE", 색상은 "RED"여야 함
        """
        # Given & When
        card = Card(Suit.HEART, Rank.ACE)

        # Then
        assert card.suit == Suit.HEART
        assert card.rank == Rank.ACE
        assert card.color == Color.RED


class TestCardColorAssignment:
    """TC-CARD-002: 카드 색상 자동 할당 테스트"""

    def test_color_should_be_assigned_based_on_suit(self):
        """
        Given: 각 무늬의 카드를 생성하려고 함
        When: SPADE, HEART, DIAMOND, CLUB 카드를 각각 생성함
        Then: 무늬에 따라 색상이 자동으로 할당되어야 함
        """
        # Given & When
        spade_card = Card(Suit.SPADE, Rank.ACE)
        heart_card = Card(Suit.HEART, Rank.ACE)
        diamond_card = Card(Suit.DIAMOND, Rank.ACE)
        club_card = Card(Suit.CLUB, Rank.ACE)

        # Then
        assert spade_card.color == Color.BLACK
        assert heart_card.color == Color.RED
        assert diamond_card.color == Color.RED
        assert club_card.color == Color.BLACK


class TestCardImmutability:
    """TC-CARD-003: 카드 불변성 테스트"""

    def test_card_properties_should_be_immutable(self):
        """
        Given: 하트 킹 카드가 생성되어 있음
        When: 카드의 속성을 변경하려고 시도함
        Then: 무늬, 랭크, 색상 속성을 변경할 수 없어야 함
        """
        # Given
        card = Card(Suit.HEART, Rank.KING)

        # When & Then
        with pytest.raises(AttributeError):
            card.suit = Suit.SPADE

        with pytest.raises(AttributeError):
            card.rank = Rank.ACE

        with pytest.raises(AttributeError):
            card.color = Color.BLACK


class TestCardEquality:
    """TC-CARD-004: 카드 동등성 비교 테스트"""

    def test_cards_with_same_suit_and_rank_should_be_equal(self):
        """
        Given: 하트 에이스 카드 두 개를 각각 생성함
        When: 두 카드를 비교함
        Then: 두 카드는 동일한 것으로 판단되어야 함
        """
        # Given
        card1 = Card(Suit.HEART, Rank.ACE)
        card2 = Card(Suit.HEART, Rank.ACE)

        # When & Then
        assert card1 == card2
        assert card1.equals(card2)

    def test_cards_with_different_properties_should_not_be_equal(self):
        """
        Given: 서로 다른 카드 두 개를 생성함
        When: 두 카드를 비교함
        Then: 두 카드는 다른 것으로 판단되어야 함
        """
        # Given
        card1 = Card(Suit.HEART, Rank.ACE)
        card2 = Card(Suit.SPADE, Rank.ACE)

        # When & Then
        assert card1 != card2


class TestCardStringRepresentation:
    """TC-CARD-005: 카드 문자열 표현 테스트"""

    def test_card_should_have_readable_string_representation(self):
        """
        Given: 다이아몬드 퀸 카드가 있음
        When: 카드를 문자열로 변환함
        Then: "♦ Q" 형식으로 표시되어야 함
        """
        # Given
        card = Card(Suit.DIAMOND, Rank.QUEEN)

        # When
        card_str = str(card)

        # Then
        assert card_str == "♦ Q"

    def test_different_suits_should_have_correct_symbols(self):
        """
        Given: 각 무늬의 에이스 카드가 있음
        When: 각 카드를 문자열로 변환함
        Then: 올바른 무늬 심볼이 표시되어야 함
        """
        # Given
        spade_ace = Card(Suit.SPADE, Rank.ACE)
        heart_ace = Card(Suit.HEART, Rank.ACE)
        diamond_ace = Card(Suit.DIAMOND, Rank.ACE)
        club_ace = Card(Suit.CLUB, Rank.ACE)

        # When & Then
        assert str(spade_ace) == "♠ A"
        assert str(heart_ace) == "♥ A"
        assert str(diamond_ace) == "♦ A"
        assert str(club_ace) == "♣ A"

    def test_number_ranks_should_display_correctly(self):
        """
        Given: 숫자 랭크 카드들이 있음
        When: 카드를 문자열로 변환함
        Then: 올바른 숫자가 표시되어야 함
        """
        # Given
        two_hearts = Card(Suit.HEART, Rank.TWO)
        ten_spades = Card(Suit.SPADE, Rank.TEN)

        # When & Then
        assert str(two_hearts) == "♥ 2"
        assert str(ten_spades) == "♠ 10"