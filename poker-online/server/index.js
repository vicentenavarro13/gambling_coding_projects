// ─── Servidor Express + Socket.io ────────────────────────────────────────────
const express = require("express");
const http    = require("http");
const { Server } = require("socket.io");
const path    = require("path");
const { PokerGame } = require("./game");

const app    = express();
const server = http.createServer(app);
const io     = new Server(server, { cors: { origin: "*" } });

app.use(express.static(path.join(__dirname, "../client")));

// ─── Salas activas: roomId → PokerGame ───────────────────────────────────────
const rooms = {};

function getOrCreateRoom(roomId) {
  if (!rooms[roomId]) rooms[roomId] = new PokerGame(roomId);
  return rooms[roomId];
}

// ─── WebSocket: eventos ───────────────────────────────────────────────────────
io.on("connection", (socket) => {
  console.log(`[+] Conectado: ${socket.id}`);

  // Unirse a una sala
  socket.on("join", ({ roomId, playerName }) => {
    const game   = getOrCreateRoom(roomId);
    const result = game.addPlayer(socket.id, playerName || "Anón");

    if (result.error) {
      socket.emit("error", result.error);
      return;
    }

    socket.join(roomId);
    socket.data.roomId = roomId;
    console.log(`  ${playerName} entró a sala ${roomId}`);

    // notifica a todos en la sala
    io.to(roomId).emit("lobby", {
      players: game.players.map(p => ({ id: p.id, name: p.name, chips: p.chips })),
      canStart: game.canStart(),
    });
  });

  // Iniciar partida
  socket.on("start", () => {
    const roomId = socket.data.roomId;
    const game   = rooms[roomId];
    if (!game || !game.canStart()) return;

    const state = game.startRound();
    // cada jugador recibe su estado personalizado (manos ocultas)
    for (const player of game.players) {
      io.to(player.id).emit("gameState", game.publicState(player.id));
    }
    console.log(`  Partida iniciada en sala ${roomId}`);
  });

  // Acción del jugador (fold, call, raise, check)
  socket.on("action", ({ type, amount }) => {
    const roomId = socket.data.roomId;
    const game   = rooms[roomId];
    if (!game) return;

    const result = game.action(socket.id, type, amount);
    if (result.error) {
      socket.emit("error", result.error);
      return;
    }

    console.log(`  ${socket.id} → ${type} ${amount || ""} (sala ${roomId})`);

    // envía estado actualizado a cada jugador
    for (const player of game.players) {
      io.to(player.id).emit("gameState", game.publicState(player.id));
    }

    // si terminó la ronda, espera 3s y empieza otra
    if (game.phase === "showdown") {
      setTimeout(() => {
        if (game.canStart()) {
          game.startRound();
          for (const player of game.players) {
            io.to(player.id).emit("gameState", game.publicState(player.id));
          }
        }
      }, 3000);
    }
  });

  // Desconexión
  socket.on("disconnect", () => {
    const roomId = socket.data.roomId;
    if (roomId && rooms[roomId]) {
      rooms[roomId].removePlayer(socket.id);
      io.to(roomId).emit("lobby", {
        players: rooms[roomId].players.map(p => ({ id: p.id, name: p.name, chips: p.chips })),
        canStart: rooms[roomId].canStart(),
      });
      if (rooms[roomId].players.length === 0) delete rooms[roomId];
    }
    console.log(`[-] Desconectado: ${socket.id}`);
  });
});

const PORT = process.env.PORT || 3000;
server.listen(PORT, () => console.log(`\n  🃏 Poker server corriendo en http://localhost:${PORT}\n`));
