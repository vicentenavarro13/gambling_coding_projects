"""Demo no interactivo del Blackjack — muestra las clases en acción."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import random
random.seed(42)

from blackjack import Card, Deck, Hand, Player, Dealer, BOLD, GREEN, RED, YELLOW, CYAN, RESET

print(f"\n{BOLD}{'═'*50}")
print(f"   ♠ ♥  BLACKJACK — Demo de Clases POO  ♦ ♣")
print(f"{'═'*50}{RESET}\n")

# ── Clase Card ───────────────────────────────────────
print(f"{BOLD}[ Clase Card ]{RESET}")
c1 = Card("A", "♠")
c2 = Card("K", "♥")
c3 = Card("7", "♦")
print(f"  Cartas: {c1}  {c2}  {c3}")
print(f"  Valores: {c1.value}  {c2.value}  {c3.value}\n")

# ── Clase Deck ───────────────────────────────────────
print(f"{BOLD}[ Clase Deck ]{RESET}")
deck = Deck()
print(f"  Cartas en la baraja: {len(deck)}")
dealt = [deck.deal() for _ in range(5)]
print(f"  5 cartas repartidas: {'  '.join(str(c) for c in dealt)}")
print(f"  Cartas restantes: {len(deck)}\n")

# ── Clase Hand con Ases ──────────────────────────────
print(f"{BOLD}[ Clase Hand — lógica de Ases ]{RESET}")
hand = Hand()
hand.add_card(Card("A", "♠"))
hand.add_card(Card("A", "♥"))
hand.add_card(Card("9", "♦"))
print(f"  Mano: {hand}")
print(f"  A+A+9 = {hand.value} (un As vale 1 para no pasarse)\n")

# ── Clase Player ─────────────────────────────────────
print(f"{BOLD}[ Clase Player ]{RESET}")
player = Player("Alice", chips=500)
player.place_bet(100)
print(f"  {player}")
print(f"  Apuesta: ${player.bet}  |  Fichas restantes: ${player.chips}")
player.win()
print(f"  Tras ganar x2: ${player.chips}\n")

# ── Partida completa simulada ────────────────────────
print(f"{BOLD}[ Partida Simulada ]{RESET}")
print(f"{'─'*50}")

deck2   = Deck()
player2 = Player("Bob", chips=300)
dealer  = Dealer()
player2.place_bet(50)

for _ in range(2):
    player2.hand.add_card(deck2.deal())
    dealer.hand.add_card(deck2.deal())

print(f"  Dealer muestra: {dealer.show_partial()}")
print(f"  Tu mano:        {player2.hand}")

# jugador pide carta si tiene < 17
while player2.hand.value < 17:
    player2.hand.add_card(deck2.deal())
    print(f"  Hit → {player2.hand}")

# dealer juega
while dealer.should_hit():
    dealer.hand.add_card(deck2.deal())

print(f"\n  Dealer revela: {dealer.hand}")
print(f"  Tu mano final: {player2.hand}")
print()

p, d = player2.hand.value, dealer.hand.value
if player2.hand.is_bust:
    print(f"  {RED}{BOLD}Te pasaste ({p}). Pierdes.{RESET}")
elif dealer.hand.is_bust:
    player2.win()
    print(f"  {GREEN}{BOLD}Dealer se pasó ({d}). ¡Ganas! → ${player2.chips}{RESET}")
elif p > d:
    player2.win()
    print(f"  {GREEN}{BOLD}¡Ganaste! {p} vs {d} → ${player2.chips}{RESET}")
elif p < d:
    print(f"  {RED}{BOLD}Perdiste. {p} vs {d}{RESET}")
else:
    player2.push()
    print(f"  {YELLOW}{BOLD}Empate. {p} vs {d}{RESET}")

print(f"\n{BOLD}{'═'*50}{RESET}\n")
