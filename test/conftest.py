"""
Pytest 설정 및 픽스처 (Fixtures)

공통으로 사용되는 테스트 데이터와 헬퍼 함수를 정의합니다.
"""

import pytest
from src.application.game import Game
from src.application.deck_manager import DeckManager
from src.application.history_manager import HistoryManager
from src.domain.card import Card
from src.domain.suit import Suit
from src.domain.rank import Rank


# ==================== 기본 픽스처 ====================

@pytest.fixture
def fresh_game():
    """
    새로운 게임 인스턴스를 반환합니다.
    게임은 시작되지 않은 상태입니다.
    """
    return Game()


@pytest.fixture
def started_game():
    """
    시작된 게임 인스턴스를 반환합니다.
    52장의 카드가 섞여서 준비된 상태입니다.
    """
    game = Game()
    game.start()
    return game


@pytest.fixture
def initialized_deck():
    """
    초기화된 덱 매니저를 반환합니다.
    52장의 카드가 들어있습니다.
    """
    deck = DeckManager()
    deck.initialize()
    return deck


@pytest.fixture
def empty_history():
    """
    비어있는 히스토리 매니저를 반환합니다.
    """
    return HistoryManager()


# ==================== 샘플 카드 픽스처 ====================

@pytest.fixture
def sample_cards():
    """
    테스트에 사용할 샘플 카드들을 반환합니다.
    """
    return {
        'heart_ace': Card(Suit.HEART, Rank.ACE),
        'spade_king': Card(Suit.SPADE, Rank.KING),
        'diamond_queen': Card(Suit.DIAMOND, Rank.QUEEN),
        'club_jack': Card(Suit.CLUB, Rank.JACK),
        'heart_ten': Card(Suit.HEART, Rank.TEN),
        'spade_two': Card(Suit.SPADE, Rank.TWO),
    }


@pytest.fixture
def all_hearts():
    """
    하트 무늬의 모든 카드(13장)를 반환합니다.
    """
    return [Card(Suit.HEART, rank) for rank in Rank]


@pytest.fixture
def all_aces():
    """
    모든 무늬의 에이스(4장)를 반환합니다.
    """
    return [Card(suit, Rank.ACE) for suit in Suit]


# ==================== 게임 상태 픽스처 ====================

@pytest.fixture
def game_with_10_drawn():
    """
    10장의 카드를 이미 뽑은 게임을 반환합니다.
    덱: 42장, 히스토리: 10장
    """
    game = Game()
    game.start()
    game.draw_multiple_cards(10)
    return game


@pytest.fixture
def game_with_half_drawn():
    """
    절반(26장)의 카드를 이미 뽑은 게임을 반환합니다.
    덱: 26장, 히스토리: 26장
    """
    game = Game()
    game.start()
    game.draw_multiple_cards(26)
    return game


@pytest.fixture
def nearly_empty_game():
    """
    거의 빈 게임(5장만 남음)을 반환합니다.
    덱: 5장, 히스토리: 47장
    """
    game = Game()
    game.start()
    game.draw_multiple_cards(47)
    return game


# ==================== 히스토리 픽스처 ====================

@pytest.fixture
def history_with_mixed_cards():
    """
    다양한 무늬와 랭크의 카드가 있는 히스토리를 반환합니다.
    총 10장: 하트 3장, 스페이드 3장, 다이아몬드 2장, 클로버 2장
    """
    history = HistoryManager()
    cards = [
        Card(Suit.HEART, Rank.ACE),
        Card(Suit.SPADE, Rank.KING),
        Card(Suit.HEART, Rank.QUEEN),
        Card(Suit.DIAMOND, Rank.JACK),
        Card(Suit.CLUB, Rank.TEN),
        Card(Suit.SPADE, Rank.NINE),
        Card(Suit.HEART, Rank.EIGHT),
        Card(Suit.DIAMOND, Rank.SEVEN),
        Card(Suit.SPADE, Rank.SIX),
        Card(Suit.CLUB, Rank.FIVE),
    ]
    history.add_multiple(cards)
    return history


# ==================== 헬퍼 함수 ====================

def create_game_with_n_cards_drawn(n):
    """
    n장의 카드를 뽑은 게임을 생성합니다.

    Args:
        n (int): 뽑을 카드의 수 (0~52)

    Returns:
        Game: n장을 뽑은 게임 인스턴스
    """
    if not 0 <= n <= 52:
        raise ValueError("n must be between 0 and 52")

    game = Game()
    game.start()

    if n > 0:
        game.draw_multiple_cards(n)

    return game


def create_history_with_specific_suits(suit_counts):
    """
    특정 무늬별 개수를 가진 히스토리를 생성합니다.

    Args:
        suit_counts (dict): {Suit: count} 형태의 딕셔너리

    Returns:
        HistoryManager: 지정된 무늬별 카드가 있는 히스토리

    Example:
        history = create_history_with_specific_suits({
            Suit.HEART: 5,
            Suit.SPADE: 3
        })
    """
    history = HistoryManager()
    cards = []

    for suit, count in suit_counts.items():
        ranks = list(Rank)[:count]  # 필요한 만큼의 랭크 사용
        for rank in ranks:
            cards.append(Card(suit, rank))

    history.add_multiple(cards)
    return history


def assert_card_conservation(game):
    """
    카드 보존 법칙을 검증합니다.
    (덱의 남은 카드 + 히스토리의 뽑은 카드) = 52

    Args:
        game (Game): 검증할 게임 인스턴스

    Raises:
        AssertionError: 보존 법칙이 위배되면 발생
    """
    remaining = game.deck.get_remaining_count()
    drawn = game.history.get_total_drawn_count()

    assert remaining + drawn == 52, \
        f"카드 보존 법칙 위배: {remaining} + {drawn} != 52"


def assert_suit_conservation(game):
    """
    무늬별 카드 보존 법칙을 검증합니다.
    각 무늬마다 (덱의 남은 카드 + 히스토리의 뽑은 카드) = 13

    Args:
        game (Game): 검증할 게임 인스턴스

    Raises:
        AssertionError: 보존 법칙이 위배되면 발생
    """
    stats = game.get_statistics()

    for suit in Suit:
        remaining = stats['remaining_by_suit'][suit]
        drawn = stats['drawn_by_suit'][suit]

        assert remaining + drawn == 13, \
            f"{suit} 보존 법칙 위배: {remaining} + {drawn} != 13"


def get_card_signature(card):
    """
    카드의 고유 시그니처를 반환합니다.

    Args:
        card (Card): 카드 인스턴스

    Returns:
        str: "무늬-랭크" 형태의 문자열
    """
    return f"{card.suit}-{card.rank}"


def get_unique_card_count(cards):
    """
    카드 리스트에서 고유한 카드의 개수를 반환합니다.

    Args:
        cards (list): Card 인스턴스들의 리스트

    Returns:
        int: 고유한 카드의 개수
    """
    signatures = set(get_card_signature(card) for card in cards)
    return len(signatures)


# ==================== Pytest 설정 ====================

def pytest_configure(config):
    """
    Pytest 설정을 구성합니다.
    """
    config.addinivalue_line(
        "markers",
        "slow: marks tests as slow (deselect with '-m \"not slow\"')"
    )
    config.addinivalue_line(
        "markers",
        "integration: marks tests as integration tests"
    )
    config.addinivalue_line(
        "markers",
        "edge_case: marks tests as edge case tests"
    )


# ==================== 출력 헬퍼 ====================

def print_game_state(game):
    """
    디버깅을 위한 게임 상태 출력 헬퍼 함수

    Args:
        game (Game): 출력할 게임 인스턴스
    """
    print(f"\n{'='*50}")
    print(f"게임 상태: {game.current_state}")
    print(f"세션 횟수: {game.session_count}")
    print(f"덱 남은 카드: {game.deck.get_remaining_count()}")
    print(f"뽑은 카드: {game.history.get_total_drawn_count()}")
    print(f"{'='*50}\n")


def print_statistics(stats):
    """
    디버깅을 위한 통계 출력 헬퍼 함수

    Args:
        stats (dict): 통계 딕셔너리
    """
    print(f"\n{'='*50}")
    print(f"총 뽑은 카드: {stats['total_drawn_count']}")
    print(f"세션 횟수: {stats['session_count']}")
    print("\n무늬별 뽑은 카드:")
    for suit, count in stats['drawn_by_suit'].items():
        print(f"  {suit}: {count}")
    print("\n무늬별 남은 카드:")
    for suit, count in stats['remaining_by_suit'].items():
        print(f"  {suit}: {count}")
    print(f"{'='*50}\n")