# 🃏 Poker Online — Backend + WebSockets en tiempo real

Juego de póker multijugador con **Node.js + Socket.io**. Enseña cómo construir aplicaciones en tiempo real donde múltiples usuarios interactúan simultáneamente.

## Arquitectura

```
client/index.html    — UI en el navegador (HTML + JS vanilla)
server/index.js      — Servidor Express + Socket.io
server/game.js       — Lógica del juego (state machine)
server/deck.js       — Baraja, evaluador de manos
```

## Flujo de WebSockets

```
Cliente  ──emit("join")──►  Servidor  ──emit("lobby")──►  Todos en la sala
Cliente  ──emit("start")─►  Servidor  ──emit("gameState")► Cada jugador
Cliente  ──emit("action")─► Servidor  ──emit("gameState")► Todos actualizado
```

## Conceptos que aprenderás

| Concepto | Dónde se aplica |
|----------|----------------|
| WebSockets | `socket.io` — conexión bidireccional en tiempo real |
| Salas (rooms) | `socket.join(roomId)` — grupos de jugadores |
| State machine | `PokerGame` con fases: waiting → preflop → flop → turn → river → showdown |
| Broadcast selectivo | Cada jugador ve su mano, las demás están ocultas |
| Servidor HTTP + WS | Express + `http.createServer` + `new Server(io)` |

## Ejecutar

```bash
npm install
npm start
```

Abre **http://localhost:3000** en **dos pestañas o navegadores distintos**, escribe el mismo código de sala, y juega en tiempo real.

## Desarrollo

```bash
npm run dev   # usa nodemon para auto-reload
```
