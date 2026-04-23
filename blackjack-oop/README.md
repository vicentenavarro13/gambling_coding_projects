# ♠ Blackjack — Aprende Programación Orientada a Objetos

Proyecto educativo de Blackjack en Python puro. Cada concepto del juego se mapea a una **clase**:

| Clase | Responsabilidad |
|-------|----------------|
| `Card` | Representa una carta (palo, valor, color) |
| `Deck` | Baraja de 52 cartas, mezcla y reparte |
| `Hand` | Mano de cartas, calcula el valor con ases |
| `Player` | Jugador, fichas, apuesta |
| `Dealer` | Crupier con regla de plantarse en 17 |
| `Game` | Orquesta el flujo completo del juego |

## Conceptos de POO que aprenderás

- **Encapsulación** — cada clase gestiona su propio estado
- **Propiedades** (`@property`) — `hand.value`, `hand.is_bust`
- **Composición** — `Player` tiene una `Hand`, que tiene `Card`s
- **Dunder methods** — `__str__`, `__repr__`, `__len__`

## Ejecutar

```bash
python blackjack.py
```

Requiere Python 3.10+. Sin dependencias externas.
