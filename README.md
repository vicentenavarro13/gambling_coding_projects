# Aprende a Programar con Gambling

> Repositorio de ejemplo para el vídeo **"3 Juegos de Gambling para Aprender a Programar"**.

Tres proyectos completos, cada uno diseñado para enseñar un conjunto distinto de conceptos de programación usando juegos de casino como excusa.

---

## Proyectos de un vistazo

| # | Proyecto | Lenguaje | Concepto clave |
|---|----------|----------|----------------|
| 1 | [Blackjack](./blackjack-oop/) | Python | Programación Orientada a Objetos |
| 2 | [Tragaperras](./slot-machine/) | Python | Aleatoriedad, probabilidad y estadística |
| 3 | [Poker Online](./poker-online/) | Node.js | Backend + WebSockets en tiempo real |

---

## 1. Blackjack — Programación Orientada a Objetos

El Blackjack es el juego perfecto para aprender **OOP** porque obliga a modelar entidades del mundo real como clases independientes: una `Carta`, una `Baraja`, una `Mano`, un `Jugador` y un `Crupier`, cada uno con su propio estado y comportamiento.

**Qué aprenderás:**
- Clases, atributos y métodos
- Encapsulación del estado
- Propiedades con `@property` (lógica del As que vale 1 u 11)
- Composición de objetos: `Jugador` → `Mano` → `Carta`
- Métodos especiales `__str__` y `__repr__`
- Bucles de juego y gestión de estado

**Requisitos:** Python 3.10+ · Sin dependencias externas

**Cómo ejecutarlo:**
```bash
cd blackjack-oop

python blackjack.py   # juego interactivo completo
python demo.py        # demo sin interacción (seed determinista)
```

---

## 2. Tragaperras — Aleatoriedad y Probabilidad

La tragaperras es la excusa perfecta para entender cómo funcionan los **números aleatorios con pesos**, calcular probabilidades teóricas y después validarlas empíricamente simulando decenas de miles de tiradas.

**Qué aprenderás:**
- `random.choices()` con pesos — distribución no uniforme
- Cálculo de probabilidades (p³ para tres símbolos iguales)
- RTP *(Return to Player)* — la rentabilidad de la máquina para el casino
- Ley de los Grandes Números demostrada con simulación masiva
- `@dataclass` para estructurar datos de forma limpia
- Estadísticas de sesión acumuladas en tiempo real

**Requisitos:** Python 3.10+ · Sin dependencias externas

**Cómo ejecutarlo:**
```bash
cd slot-machine

python slot_machine.py   # menú interactivo: jugar, simular, ver stats
python demo.py           # demo con seed=7 + 50.000 tiradas automáticas
```

---

## 3. Poker Online — Backend y WebSockets

El más completo de los tres. Un juego de poker multijugador en tiempo real que enseña **desarrollo backend** con Node.js, comunicación bidireccional con **Socket.io** y sincronización de estado entre múltiples clientes simultáneos.

**Qué aprenderás:**
- Servidor HTTP con Express
- WebSockets con Socket.io: conexiones, salas y broadcasting selectivo
- Máquina de estados de juego: `preflop → flop → turn → river → showdown`
- Privacidad de datos por jugador (cada cliente solo ve su propia mano)
- Evaluación de manos de poker (mejor mano de 5 entre 7 cartas)
- Sincronización cliente-servidor en tiempo real
- Frontend reactivo con Vanilla JS (sin frameworks)

**Requisitos:** Node.js 18+ · npm

**Cómo ejecutarlo:**
```bash
cd poker-online

npm install          # instalar dependencias (solo la primera vez)
npm start            # servidor en http://localhost:3000

# modo desarrollo con recarga automática:
npm run dev
```

Abre `http://localhost:3000` en **dos o más pestañas o ventanas** del navegador, únete a la misma sala con distintos nombres y pulsa *Iniciar Partida*.

---

## Estructura del repositorio

```
gambling_coding_projects/
│
├── README.md                  ← estás aquí
│
├── blackjack-oop/
│   ├── blackjack.py           # juego interactivo completo
│   ├── demo.py                # demo no interactivo
│   └── README.md              # explicación detallada del código
│
├── slot-machine/
│   ├── slot_machine.py        # juego con menú y simulación
│   ├── demo.py                # demo no interactivo
│   └── README.md              # explicación de probabilidades y RTP
│
└── poker-online/
    ├── package.json
    ├── server/
    │   ├── index.js           # Express + Socket.io
    │   ├── game.js            # máquina de estados del juego
    │   └── deck.js            # baraja y evaluador de manos
    └── client/
        └── index.html         # SPA completa (sin frameworks)
```
