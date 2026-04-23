import sys
sys.stdout.reconfigure(encoding="utf-8")
import os
import time

# ─── COLORES DE TERMINAL ────────────────────────────────────────────────────
RED    = "\033[91m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
CYAN   = "\033[96m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

# ════════════════════════════════════════════════════════
#  CLASE: Card
# ════════════════════════════════════════════════════════
class Card:
    SUITS   = {"♠": "black", "♥": "red", "♦": "red", "♣": "black"}
    RANKS   = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
    VALUES  = {"A": 11, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6,
               "7": 7,  "8": 8, "9": 9, "10": 10, "J": 10, "Q": 10, "K": 10}

    def __init__(self, rank: str, suit: str):
        self.rank  = rank
        self.suit  = suit
        self.value = self.VALUES[rank]
        self.color = RED if self.SUITS[suit] == "red" else RESET

    def __str__(self) -> str:
        return f"{self.color}{self.rank}{self.suit}{RESET}"

    def __repr__(self) -> str:
        return f"Card({self.rank}{self.suit})"


# ════════════════════════════════════════════════════════
#  CLASE: Deck
# ════════════════════════════════════════════════════════
import random

class Deck:
    def __init__(self):
        self.cards: list[Card] = [
            Card(rank, suit)
            for suit in Card.SUITS
            for rank in Card.RANKS
        ]
        self.shuffle()

    def shuffle(self) -> None:
        random.shuffle(self.cards)

    def deal(self) -> Card:
        if not self.cards:
            self.__init__()          # baraja nueva si se acaba
        return self.cards.pop()

    def __len__(self) -> int:
        return len(self.cards)


# ════════════════════════════════════════════════════════
#  CLASE: Hand
# ════════════════════════════════════════════════════════
class Hand:
    def __init__(self):
        self.cards: list[Card] = []

    def add_card(self, card: Card) -> None:
        self.cards.append(card)

    @property
    def value(self) -> int:
        total = sum(c.value for c in self.cards)
        aces  = sum(1 for c in self.cards if c.rank == "A")
        while total > 21 and aces:
            total -= 10
            aces  -= 1
        return total

    @property
    def is_bust(self) -> bool:
        return self.value > 21

    @property
    def is_blackjack(self) -> bool:
        return len(self.cards) == 2 and self.value == 21

    def __str__(self) -> str:
        cards_str = "  ".join(str(c) for c in self.cards)
        return f"{cards_str}  {BOLD}[{self.value}]{RESET}"


# ════════════════════════════════════════════════════════
#  CLASE: Player
# ════════════════════════════════════════════════════════
class Player:
    def __init__(self, name: str, chips: int = 1000):
        self.name   = name
        self.chips  = chips
        self.hand   = Hand()
        self.bet    = 0

    def place_bet(self, amount: int) -> bool:
        if amount <= 0 or amount > self.chips:
            return False
        self.bet    = amount
        self.chips -= amount
        return True

    def win(self, blackjack: bool = False) -> None:
        multiplier  = 2.5 if blackjack else 2
        self.chips += int(self.bet * multiplier)

    def push(self) -> None:
        self.chips += self.bet          # devuelve la apuesta

    def reset_hand(self) -> None:
        self.hand = Hand()
        self.bet  = 0

    def __str__(self) -> str:
        return f"{CYAN}{BOLD}{self.name}{RESET} (fichas: {YELLOW}{self.chips}{RESET})"


# ════════════════════════════════════════════════════════
#  CLASE: Dealer
# ════════════════════════════════════════════════════════
class Dealer:
    STAND_VALUE = 17

    def __init__(self):
        self.hand = Hand()

    def show_partial(self) -> str:
        hidden = f"{BOLD}[?]{RESET}"
        return f"{str(self.hand.cards[0])}  {hidden}"

    def should_hit(self) -> bool:
        return self.hand.value < self.STAND_VALUE

    def reset_hand(self) -> None:
        self.hand = Hand()


# ════════════════════════════════════════════════════════
#  CLASE: Game  (orquesta todo)
# ════════════════════════════════════════════════════════
class Game:
    def __init__(self):
        self.deck   = Deck()
        self.dealer = Dealer()
        self.player = Player(name=self._ask_name())

    # ── helpers de UI ───────────────────────────────────
    @staticmethod
    def _ask_name() -> str:
        os.system("cls" if os.name == "nt" else "clear")
        print(f"\n{BOLD}{'═'*45}")
        print(f"   ♠ ♥  BLACKJACK - Aprende POO  ♦ ♣")
        print(f"{'═'*45}{RESET}\n")
        return input("  Tu nombre: ").strip() or "Jugador"

    def _clear(self) -> None:
        os.system("cls" if os.name == "nt" else "clear")

    def _header(self) -> None:
        print(f"\n{BOLD}{'─'*45}{RESET}")
        print(f"  {self.player}")
        print(f"{BOLD}{'─'*45}{RESET}\n")

    def _show_table(self, hide_dealer: bool = True) -> None:
        self._clear()
        self._header()
        if hide_dealer:
            print(f"  {BOLD}Dealer:{RESET}  {self.dealer.show_partial()}")
        else:
            print(f"  {BOLD}Dealer:{RESET}  {self.dealer.hand}")
        print()
        print(f"  {BOLD}Tu mano:{RESET} {self.player.hand}")
        print()

    # ── flujo principal ──────────────────────────────────
    def _deal_initial(self) -> None:
        for _ in range(2):
            self.player.hand.add_card(self.deck.deal())
            self.dealer.hand.add_card(self.deck.deal())

    def _player_turn(self) -> None:
        while True:
            self._show_table()
            if self.player.hand.is_bust:
                break
            if self.player.hand.value == 21:
                break
            action = input("  [H] Hit   [S] Stand: ").strip().upper()
            if action == "H":
                self.player.hand.add_card(self.deck.deal())
            elif action == "S":
                break

    def _dealer_turn(self) -> None:
        self._show_table(hide_dealer=False)
        time.sleep(1)
        while self.dealer.should_hit():
            self.dealer.hand.add_card(self.deck.deal())
            self._show_table(hide_dealer=False)
            time.sleep(0.8)

    def _resolve(self) -> None:
        p = self.player.hand.value
        d = self.dealer.hand.value

        self._show_table(hide_dealer=False)
        print()

        if self.player.hand.is_bust:
            print(f"  {RED}{BOLD}¡Te pasaste! Pierdes.{RESET}")
        elif self.player.hand.is_blackjack and not self.dealer.hand.is_blackjack:
            self.player.win(blackjack=True)
            print(f"  {GREEN}{BOLD}¡BLACKJACK! Ganas x2.5{RESET}")
        elif self.dealer.hand.is_bust:
            self.player.win()
            print(f"  {GREEN}{BOLD}El dealer se pasó. ¡Ganas!{RESET}")
        elif p > d:
            self.player.win()
            print(f"  {GREEN}{BOLD}¡Ganaste! {p} vs {d}{RESET}")
        elif p < d:
            print(f"  {RED}{BOLD}Perdiste. {p} vs {d}{RESET}")
        else:
            self.player.push()
            print(f"  {YELLOW}{BOLD}Empate. Te devolvemos la apuesta.{RESET}")

    def _ask_bet(self) -> bool:
        self._clear()
        self._header()
        if self.player.chips <= 0:
            print(f"  {RED}Sin fichas. ¡Juego terminado!{RESET}")
            return False
        try:
            amount = int(input(f"  Apuesta (fichas disponibles: {self.player.chips}): "))
        except ValueError:
            return self._ask_bet()
        if not self.player.place_bet(amount):
            print(f"  {RED}Apuesta inválida.{RESET}")
            time.sleep(1)
            return self._ask_bet()
        return True

    def play(self) -> None:
        while True:
            if not self._ask_bet():
                break
            self._deal_initial()
            self._player_turn()
            if not self.player.hand.is_bust:
                self._dealer_turn()
            self._resolve()
            self.player.reset_hand()
            self.dealer.reset_hand()
            print()
            again = input("  ¿Otra ronda? [S/N]: ").strip().upper()
            if again != "S":
                break
        print(f"\n  Fichas finales: {YELLOW}{BOLD}{self.player.chips}{RESET}\n  ¡Hasta pronto!\n")


# ════════════════════════════════════════════════════════
if __name__ == "__main__":
    Game().play()
