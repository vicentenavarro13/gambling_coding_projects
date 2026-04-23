"""Demo no interactivo del Slot Machine — tabla de pagos + simulación."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import random
random.seed(7)

from slot_machine import SlotMachine, Symbol, BOLD, CYAN, MAGENTA, YELLOW, GREEN, RED, RESET

print(f"\n{BOLD}{'═'*50}")
print(f"   🎰  SLOT MACHINE — Demo de Probabilidad")
print(f"{'═'*50}{RESET}\n")

machine = SlotMachine(balance=200.0)

# ── Tabla de pagos ────────────────────────────────────
machine.show_paytable()

# ── 5 tiradas rápidas sin animación ──────────────────
print(f"{BOLD}[ 5 Tiradas de ejemplo ]{RESET}\n")
import time
for i in range(5):
    bet    = 10.0
    machine.balance -= bet
    result = [reel.spin() for reel in machine.reels]
    payout = machine._calculate_payout(result, bet)
    machine.balance += payout
    machine.stats.record(result, bet, payout)
    line   = "  ".join(f"[ {s} ]" for s in result)
    status = f"{GREEN}+${payout:.0f}{RESET}" if payout > 0 else f"{RED}-${bet:.0f}{RESET}"
    print(f"  Tirada {i+1}: {line}  {status}")

print()

# ── Simulación masiva ─────────────────────────────────
machine.simulate(spins=50_000, bet=1.0)

# ── Estadísticas de las 5 tiradas manuales ───────────
machine.stats.show()
