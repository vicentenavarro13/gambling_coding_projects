import sys
sys.stdout.reconfigure(encoding="utf-8")
import random
import time
import os
from dataclasses import dataclass, field
from typing import ClassVar

# ─── COLORES ────────────────────────────────────────────────────────────────
RED    = "\033[91m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
CYAN   = "\033[96m"
MAGENTA= "\033[95m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

# ════════════════════════════════════════════════════════
#  DATACLASS: Symbol
#  Cada símbolo tiene probabilidad y multiplicador de pago
# ════════════════════════════════════════════════════════
@dataclass
class Symbol:
    name:        str
    emoji:       str
    weight:      int    # peso relativo para random.choices
    multiplier:  float  # paga X veces la apuesta si 3 iguales

    # tabla estática compartida por todos los símbolos
    ALL: ClassVar[list["Symbol"]] = []

    def __post_init__(self):
        Symbol.ALL.append(self)

    @property
    def probability(self) -> float:
        total = sum(s.weight for s in Symbol.ALL)
        return self.weight / total

    def __str__(self) -> str:
        return self.emoji


# Definición de símbolos (de más común a más raro)
CEREZA  = Symbol("Cereza",   "🍒", weight=40, multiplier=1.5)
LIMON   = Symbol("Limón",    "🍋", weight=30, multiplier=2.0)
UVA     = Symbol("Uva",      "🍇", weight=20, multiplier=3.0)
CAMPANA = Symbol("Campana",  "🔔", weight=8,  multiplier=5.0)
SIETE   = Symbol("Siete",    "7️⃣",  weight=2,  multiplier=10.0)


# ════════════════════════════════════════════════════════
#  CLASE: Reel
#  Un carrete que gira y produce un símbolo aleatorio
# ════════════════════════════════════════════════════════
class Reel:
    def __init__(self, symbols: list[Symbol]):
        self.symbols = symbols
        self._weights = [s.weight for s in symbols]
        self.current: Symbol = random.choices(symbols, weights=self._weights)[0]

    def spin(self) -> Symbol:
        self.current = random.choices(self.symbols, weights=self._weights)[0]
        return self.current

    def animate(self, duration: float = 0.6, steps: int = 8) -> Symbol:
        interval = duration / steps
        for _ in range(steps):
            temp = random.choices(self.symbols, weights=self._weights)[0]
            print(f"\r  [ {temp} ]", end="", flush=True)
            time.sleep(interval)
        self.spin()
        return self.current


# ════════════════════════════════════════════════════════
#  CLASE: Statistics
#  Lleva el registro de todas las tiradas para análisis
# ════════════════════════════════════════════════════════
class Statistics:
    def __init__(self):
        self.total_spins:  int   = 0
        self.total_wins:   int   = 0
        self.total_wagered: float = 0.0
        self.total_payout:  float = 0.0
        self.symbol_counts: dict[str, int] = {s.name: 0 for s in Symbol.ALL}

    def record(self, result: list[Symbol], bet: float, payout: float) -> None:
        self.total_spins   += 1
        self.total_wagered += bet
        self.total_payout  += payout
        if payout > 0:
            self.total_wins += 1
        for s in result:
            self.symbol_counts[s.name] += 1

    @property
    def win_rate(self) -> float:
        return (self.total_wins / self.total_spins * 100) if self.total_spins else 0

    @property
    def rtp(self) -> float:
        """Return to Player — porcentaje devuelto al jugador."""
        return (self.total_payout / self.total_wagered * 100) if self.total_wagered else 0

    def show(self) -> None:
        print(f"\n{BOLD}{'═'*48}")
        print(f"   ESTADÍSTICAS DE SESIÓN")
        print(f"{'═'*48}{RESET}")
        print(f"  Tiradas totales : {CYAN}{self.total_spins}{RESET}")
        print(f"  Victorias       : {GREEN}{self.total_wins}{RESET}  ({self.win_rate:.1f}%)")
        print(f"  Total apostado  : {YELLOW}${self.total_wagered:.2f}{RESET}")
        print(f"  Total cobrado   : {YELLOW}${self.total_payout:.2f}{RESET}")
        print(f"  RTP (real)      : {MAGENTA}{self.rtp:.1f}%{RESET}")
        print(f"\n  Frecuencia de símbolos:")
        for name, count in self.symbol_counts.items():
            freq = (count / (self.total_spins * 3) * 100) if self.total_spins else 0
            bar  = "█" * int(freq / 2)
            print(f"  {name:<10} {bar:<20} {freq:.1f}%")
        print(f"{BOLD}{'═'*48}{RESET}\n")


# ════════════════════════════════════════════════════════
#  CLASE: SlotMachine
# ════════════════════════════════════════════════════════
class SlotMachine:
    NUM_REELS = 3

    def __init__(self, balance: float = 100.0):
        self.balance = balance
        self.reels   = [Reel(Symbol.ALL) for _ in range(self.NUM_REELS)]
        self.stats   = Statistics()

    # ── tabla de probabilidades teóricas ────────────────
    def show_paytable(self) -> None:
        print(f"\n{BOLD}  TABLA DE PAGOS{RESET}")
        print(f"  {'Símbolo':<12} {'Prob/reel':>9}  {'Prob 3x':>9}  {'Pago':>6}")
        print(f"  {'─'*42}")
        for s in Symbol.ALL:
            p1  = s.probability
            p3  = p1 ** 3
            pay = s.multiplier
            print(f"  {s.emoji} {s.name:<10} {p1*100:>8.2f}%  {p3*100:>8.4f}%  x{pay:>5.1f}")
        print()

    # ── animación de giro ────────────────────────────────
    def _spin_animation(self) -> list[Symbol]:
        results = []
        for i, reel in enumerate(self.reels):
            print(f"\n  Carrete {i+1}  ", end="")
            result = reel.animate(duration=0.5 + i * 0.2)
            print(f"\r  Carrete {i+1}  {BOLD}[ {result} ]{RESET}", flush=True)
            results.append(result)
        return results

    def _display_result(self, result: list[Symbol], bet: float, payout: float) -> None:
        print(f"\n  {'─'*30}")
        line = "  ".join(f"{BOLD}[ {s} ]{RESET}" for s in result)
        print(f"\n     {line}\n")
        if payout > 0:
            print(f"  {GREEN}{BOLD}¡GANASTE! +${payout:.2f}{RESET}")
        else:
            print(f"  {RED}Sin suerte esta vez.{RESET}")
        print(f"  Saldo: {YELLOW}{BOLD}${self.balance:.2f}{RESET}")

    def _calculate_payout(self, result: list[Symbol], bet: float) -> float:
        if result[0].name == result[1].name == result[2].name:
            return bet * result[0].multiplier
        return 0.0

    def spin(self, bet: float) -> float:
        if bet <= 0 or bet > self.balance:
            print(f"  {RED}Apuesta inválida.{RESET}")
            return 0.0

        self.balance -= bet
        result  = self._spin_animation()
        payout  = self._calculate_payout(result, bet)
        self.balance += payout

        self.stats.record(result, bet, payout)
        self._display_result(result, bet, payout)
        return payout

    # ── modo simulación masiva ───────────────────────────
    def simulate(self, spins: int, bet: float) -> None:
        print(f"\n  Simulando {CYAN}{spins:,}{RESET} tiradas con apuesta ${bet}...")
        sim_stats = Statistics()
        balance   = spins * bet

        for _ in range(spins):
            result  = [reel.spin() for reel in self.reels]
            payout  = self._calculate_payout(result, bet)
            sim_stats.record(result, bet, payout)

        print(f"  Tiradas    : {sim_stats.total_spins:>10,}")
        print(f"  Victorias  : {sim_stats.total_wins:>10,}  ({sim_stats.win_rate:.2f}%)")
        print(f"  RTP real   : {MAGENTA}{sim_stats.rtp:.2f}%{RESET}")
        expected_rtp = sum((s.probability**3) * s.multiplier for s in Symbol.ALL) * 100
        print(f"  RTP teórico: {MAGENTA}{expected_rtp:.2f}%{RESET}  (converge con N grande)")
        print()


# ════════════════════════════════════════════════════════
#  MAIN
# ════════════════════════════════════════════════════════
def main():
    os.system("cls" if os.name == "nt" else "clear")
    print(f"\n{BOLD}{'═'*48}")
    print(f"   🎰  SLOT MACHINE — Números Aleatorios  🎰")
    print(f"{'═'*48}{RESET}\n")

    machine = SlotMachine(balance=200.0)
    machine.show_paytable()

    while True:
        print(f"\n  {BOLD}Opciones:{RESET}")
        print(f"  [1] Girar")
        print(f"  [2] Simular 10,000 tiradas")
        print(f"  [3] Ver estadísticas de sesión")
        print(f"  [4] Salir")

        choice = input("\n  Elige: ").strip()

        if choice == "1":
            try:
                bet = float(input(f"  Apuesta (saldo: ${machine.balance:.2f}): $"))
            except ValueError:
                continue
            machine.spin(bet)

        elif choice == "2":
            machine.simulate(spins=10_000, bet=1.0)

        elif choice == "3":
            machine.stats.show()

        elif choice == "4":
            machine.stats.show()
            print("  ¡Hasta la próxima!\n")
            break


if __name__ == "__main__":
    main()
