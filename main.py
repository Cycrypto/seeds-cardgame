#!/usr/bin/env python
"""
트럼프카드 셔플 & 뽑기 프로그램 - 메인 엔트리 포인트

사용자가 카드를 섞고, 뽑고, 통계를 확인할 수 있는 인터랙티브 CLI 프로그램입니다.
"""

import sys
from src.application.game import Game
from src.domain.suit import Suit
from src.domain.rank import Rank


class CardGameCLI:
    """카드 게임 CLI 인터페이스"""

    def __init__(self):
        """CLI 초기화"""
        self.game = Game()
        self.running = False

    def clear_screen(self):
        """화면 클리어 (선택적)"""
        print("\n" * 2)

    def print_header(self):
        """헤더 출력"""
        print("=" * 60)
        print("🎴  트럼프카드 셔플 & 뽑기 프로그램  🎴".center(60))
        print("=" * 60)

    def print_menu(self):
        """메뉴 출력"""
        print("\n" + "-" * 60)
        print("📋 메뉴:")
        print("  1. 게임 시작 (Start Game)")
        print("  2. 카드 1장 뽑기 (Draw 1 Card)")
        print("  3. 카드 여러 장 뽑기 (Draw Multiple Cards)")
        print("  4. 덱 섞기 (Shuffle Deck)")
        print("  5. 뽑은 카드 이력 보기 (View History)")
        print("  6. 게임 통계 보기 (View Statistics)")
        print("  7. 게임 재시작 (Restart Game)")
        print("  8. 도움말 (Help)")
        print("  0. 종료 (Exit)")
        print("-" * 60)

    def print_game_status(self):
        """현재 게임 상태 출력"""
        print(f"\n📊 게임 상태: {self.game.current_state.value}")
        print(f"🎲 세션 횟수: {self.game.session_count}")
        print(f"🃏 덱에 남은 카드: {self.game.deck.get_remaining_count()}장")
        print(f"📝 뽑은 카드: {self.game.history.get_total_drawn_count()}장")

    def start_game(self):
        """게임 시작"""
        print("\n🎮 게임을 시작합니다...")
        self.game.start()
        print("✅ 52장의 카드가 섞였습니다!")
        self.print_game_status()

    def draw_single_card(self):
        """카드 한 장 뽑기"""
        try:
            card = self.game.draw_card()
            print(f"\n🎴 뽑은 카드: {card}")
            print(f"   무늬: {card.suit.korean_name}")
            print(f"   랭크: {card.rank.display}")
            print(f"   색상: {'빨강' if card.color.value == 'RED' else '검정'}")
            self.print_game_status()
        except ValueError as e:
            print(f"\n❌ 오류: {e}")

    def draw_multiple_cards(self):
        """여러 장 뽑기"""
        try:
            count = int(input("\n뽑을 카드 수를 입력하세요: "))
            cards = self.game.draw_multiple_cards(count)

            print(f"\n🎴 {count}장의 카드를 뽑았습니다:")
            for i, card in enumerate(cards, 1):
                print(f"   {i}. {card}")

            self.print_game_status()
        except ValueError as e:
            print(f"\n❌ 오류: {e}")
        except Exception as e:
            print(f"\n❌ 입력 오류: 숫자를 입력해주세요")

    def shuffle_deck(self):
        """덱 섞기"""
        remaining = self.game.deck.get_remaining_count()
        if remaining == 0:
            print("\n⚠️  덱이 비어있어 섞을 카드가 없습니다.")
            return

        self.game.shuffle_deck()
        print(f"\n🔀 덱의 {remaining}장 카드를 섞었습니다!")
        self.print_game_status()

    def view_history(self):
        """이력 보기"""
        history = self.game.history.get_history()

        if not history:
            print("\n📝 아직 뽑은 카드가 없습니다.")
            return

        print(f"\n📝 뽑은 카드 이력 (총 {len(history)}장):")
        print("-" * 60)

        # 최근 20장만 표시
        display_count = min(20, len(history))
        start_idx = len(history) - display_count

        for i, card in enumerate(history[start_idx:], start_idx + 1):
            print(f"   {i:2d}. {card}")

        if len(history) > 20:
            print(f"   ... (이전 {len(history) - 20}장 생략)")

        print("-" * 60)

        # 추가 옵션
        print("\n추가 옵션:")
        print("  1. 무늬별 필터링")
        print("  2. 랭크별 필터링")
        print("  0. 메인 메뉴로")

        choice = input("\n선택 (0-2): ").strip()

        if choice == "1":
            self.filter_by_suit()
        elif choice == "2":
            self.filter_by_rank()

    def filter_by_suit(self):
        """무늬별 필터링"""
        print("\n무늬를 선택하세요:")
        print("  1. ♠ 스페이드")
        print("  2. ♥ 하트")
        print("  3. ♦ 다이아몬드")
        print("  4. ♣ 클로버")

        choice = input("\n선택 (1-4): ").strip()

        suit_map = {
            "1": Suit.SPADE,
            "2": Suit.HEART,
            "3": Suit.DIAMOND,
            "4": Suit.CLUB
        }

        if choice in suit_map:
            suit = suit_map[choice]
            cards = self.game.history.filter_by_suit(suit)
            print(f"\n{suit.symbol} {suit.korean_name} 카드 (총 {len(cards)}장):")
            for i, card in enumerate(cards, 1):
                print(f"   {i}. {card}")
        else:
            print("\n❌ 잘못된 선택입니다.")

    def filter_by_rank(self):
        """랭크별 필터링"""
        print("\n랭크를 입력하세요 (A, 2-10, J, Q, K): ", end="")
        rank_input = input().strip().upper()

        # 랭크 매핑
        rank_map = {
            "A": Rank.ACE,
            "2": Rank.TWO,
            "3": Rank.THREE,
            "4": Rank.FOUR,
            "5": Rank.FIVE,
            "6": Rank.SIX,
            "7": Rank.SEVEN,
            "8": Rank.EIGHT,
            "9": Rank.NINE,
            "10": Rank.TEN,
            "J": Rank.JACK,
            "Q": Rank.QUEEN,
            "K": Rank.KING
        }

        if rank_input in rank_map:
            rank = rank_map[rank_input]
            cards = self.game.history.filter_by_rank(rank)
            print(f"\n{rank.display} 랭크 카드 (총 {len(cards)}장):")
            for i, card in enumerate(cards, 1):
                print(f"   {i}. {card}")
        else:
            print("\n❌ 잘못된 입력입니다.")

    def view_statistics(self):
        """통계 보기"""
        stats = self.game.get_statistics()

        print("\n📊 게임 통계")
        print("=" * 60)

        print(f"\n🎲 세션 정보:")
        print(f"   세션 횟수: {stats['session_count']}")
        print(f"   총 뽑은 카드: {stats['total_drawn_count']}장")
        print(f"   남은 카드: {self.game.deck.get_remaining_count()}장")

        print(f"\n🃏 무늬별 뽑은 카드:")
        for suit in Suit:
            count = stats['drawn_by_suit'][suit]
            bar = "█" * count + "░" * (13 - count)
            print(f"   {suit.symbol} {suit.korean_name:8s}: {bar} {count:2d}/13")

        print(f"\n🎴 무늬별 남은 카드:")
        for suit in Suit:
            count = stats['remaining_by_suit'][suit]
            bar = "█" * count + "░" * (13 - count)
            print(f"   {suit.symbol} {suit.korean_name:8s}: {bar} {count:2d}/13")

        # 카드 보존 법칙 검증
        total_drawn = stats['total_drawn_count']
        total_remaining = self.game.deck.get_remaining_count()
        print(f"\n✅ 카드 보존 법칙: {total_remaining} + {total_drawn} = {total_remaining + total_drawn}")

        print("=" * 60)

    def restart_game(self):
        """게임 재시작"""
        confirm = input("\n⚠️  게임을 재시작하시겠습니까? (y/n): ").strip().lower()

        if confirm == 'y':
            self.game.restart()
            print("\n✅ 게임이 재시작되었습니다!")
            print("   52장의 카드가 다시 섞였습니다.")
            self.print_game_status()
        else:
            print("\n❌ 재시작이 취소되었습니다.")

    def show_help(self):
        """도움말 표시"""
        print("\n📖 도움말")
        print("=" * 60)
        print("""
🎮 게임 방법:

1. 먼저 '게임 시작'을 선택하여 52장의 카드를 준비하세요.
2. '카드 뽑기'로 원하는 만큼 카드를 뽑을 수 있습니다.
3. '이력 보기'로 지금까지 뽑은 카드를 확인하세요.
4. '통계 보기'로 무늬별 카드 분포를 확인할 수 있습니다.
5. '덱 섞기'로 남은 카드를 다시 섞을 수 있습니다.
6. '재시작'으로 새로운 게임을 시작할 수 있습니다.

📝 주요 규칙:

- 총 52장의 카드 (4개 무늬 × 13개 랭크)
- 뽑은 카드는 덱에서 제거됩니다
- 덱이 비면 더 이상 뽑을 수 없습니다
- 카드 보존 법칙: 덱 + 이력 = 52 (항상)

🎴 카드 구성:

- ♠ 스페이드 (검정): A, 2-10, J, Q, K
- ♥ 하트 (빨강): A, 2-10, J, Q, K
- ♦ 다이아몬드 (빨강): A, 2-10, J, Q, K
- ♣ 클로버 (검정): A, 2-10, J, Q, K
        """)
        print("=" * 60)

    def run(self):
        """메인 루프 실행"""
        self.running = True
        self.clear_screen()
        self.print_header()

        print("\n환영합니다! 트럼프카드 게임을 시작하세요.")
        print("먼저 '1. 게임 시작'을 선택해주세요.\n")

        while self.running:
            self.print_menu()
            choice = input("\n선택 (0-8): ").strip()

            if choice == "1":
                self.start_game()
            elif choice == "2":
                self.draw_single_card()
            elif choice == "3":
                self.draw_multiple_cards()
            elif choice == "4":
                self.shuffle_deck()
            elif choice == "5":
                self.view_history()
            elif choice == "6":
                self.view_statistics()
            elif choice == "7":
                self.restart_game()
            elif choice == "8":
                self.show_help()
            elif choice == "0":
                self.exit_game()
            else:
                print("\n❌ 잘못된 선택입니다. 0-8 사이의 숫자를 입력하세요.")

    def exit_game(self):
        """게임 종료"""
        print("\n" + "=" * 60)
        print("게임을 종료합니다. 감사합니다! 👋".center(60))
        print("=" * 60)
        self.running = False


def main():
    """메인 함수"""
    try:
        cli = CardGameCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\n\n프로그램이 사용자에 의해 중단되었습니다.")
        sys.exit(0)
    except Exception as e:
        print(f"\n예상치 못한 오류가 발생했습니다: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()