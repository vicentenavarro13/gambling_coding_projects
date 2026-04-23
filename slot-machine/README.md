# 🎰 Slot Machine — Números Aleatorios y Probabilidad

Proyecto educativo de máquina tragaperras en Python puro. Enseña cómo funcionan los números aleatorios con pesos y cómo verificar probabilidades empíricamente.

## Conceptos que aprenderás

| Concepto | Dónde se aplica |
|----------|----------------|
| `random.choices()` con pesos | Clase `Reel.spin()` |
| Probabilidad teórica | `Symbol.probability` → `p^3` para tres iguales |
| Ley de los Grandes Números | Modo `simulate(10_000)` |
| RTP (Return to Player) | `Statistics.rtp` — RTP real vs teórico |
| `@dataclass` | Clase `Symbol` |

## Estructura de clases

```
Symbol      — define cada símbolo (peso, multiplicador, probabilidad)
Reel        — un carrete que gira con random.choices ponderado
SlotMachine — 3 carretes, calcula pagos, modo simulación
Statistics  — acumula datos de sesión para análisis
```

## Ejecutar

```bash
python slot_machine.py
```

Requiere Python 3.10+. Sin dependencias externas.

## La parte más interesante: Simulación

Elige la opción `[2]` para simular **10,000 tiradas** y ver cómo el RTP real converge al RTP teórico. Esto demuestra la **Ley de los Grandes Números** en tiempo real.
