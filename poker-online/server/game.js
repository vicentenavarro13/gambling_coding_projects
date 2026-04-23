// ─── Game State Machine ───────────────────────────────────────────────────────
const { createDeck, shuffle, evaluateHand } = require("./deck");

const PHASES = { WAITING: "waiting", PREFLOP: "preflop",
                 FLOP: "flop", TURN: "turn", RIVER: "river", SHOWDOWN: "showdown" };

const BIG_BLIND  = 20;
const SMALL_BLIND = 10;

class PokerGame {
  constructor(roomId) {
    this.roomId   = roomId;
    this.players  = [];      // { id, name, chips, hand, bet, folded, allin }
    this.phase    = PHASES.WAITING;
    this.deck     = [];
    this.community= [];
    this.pot      = 0;
    this.currentBet = 0;
    this.dealerIdx  = 0;
    this.actionIdx  = 0;
  }

  // ── Gestión de jugadores ────────────────────────────────────────────────
  addPlayer(id, name) {
    if (this.players.length >= 6) return { error: "Sala llena" };
    if (this.phase !== PHASES.WAITING) return { error: "Partida en curso" };
    this.players.push({ id, name, chips: 1000, hand: [], bet: 0, folded: false, allin: false });
    return { ok: true };
  }

  removePlayer(id) {
    this.players = this.players.filter(p => p.id !== id);
    if (this.players.length < 2) this.phase = PHASES.WAITING;
  }

  canStart() { return this.players.length >= 2 && this.phase === PHASES.WAITING; }

  // ── Inicio de ronda ─────────────────────────────────────────────────────
  startRound() {
    this.deck      = shuffle(createDeck());
    this.community = [];
    this.pot       = 0;
    this.currentBet= BIG_BLIND;
    this.phase     = PHASES.PREFLOP;

    // reset jugadores
    for (const p of this.players) {
      p.hand   = [this.deck.pop(), this.deck.pop()];
      p.bet    = 0;
      p.folded = false;
      p.allin  = false;
    }

    // blinds
    const sbIdx = (this.dealerIdx + 1) % this.players.length;
    const bbIdx = (this.dealerIdx + 2) % this.players.length;
    this._forceBet(sbIdx, SMALL_BLIND);
    this._forceBet(bbIdx, BIG_BLIND);

    // primer turno: jugador después del BB
    this.actionIdx = (bbIdx + 1) % this.players.length;
    return this._state();
  }

  // ── Acciones del jugador ────────────────────────────────────────────────
  action(playerId, type, amount = 0) {
    const player = this.players[this.actionIdx];
    if (!player || player.id !== playerId) return { error: "No es tu turno" };

    switch (type) {
      case "fold":
        player.folded = true;
        break;
      case "call": {
        const toCall = this.currentBet - player.bet;
        this._forceBet(this.actionIdx, Math.min(toCall, player.chips));
        break;
      }
      case "raise":
        if (amount <= this.currentBet) return { error: "El raise debe ser mayor al bet actual" };
        this._forceBet(this.actionIdx, amount - player.bet);
        this.currentBet = amount;
        break;
      case "check":
        if (player.bet < this.currentBet) return { error: "No puedes hacer check, debes igualar" };
        break;
      default:
        return { error: "Acción desconocida" };
    }

    this._nextAction();
    return this._state();
  }

  // ── Avance de fase ──────────────────────────────────────────────────────
  _nextAction() {
    const active = this.players.filter(p => !p.folded && !p.allin);

    // ¿Solo queda un jugador activo?
    const notFolded = this.players.filter(p => !p.folded);
    if (notFolded.length === 1) {
      this._awardPot(notFolded);
      this.phase = PHASES.SHOWDOWN;
      return;
    }

    // ¿Todos igualaron?
    const allMatched = active.every(p => p.bet === this.currentBet);
    if (allMatched) {
      this._advancePhase();
      return;
    }

    // buscar siguiente jugador activo
    do {
      this.actionIdx = (this.actionIdx + 1) % this.players.length;
    } while (this.players[this.actionIdx].folded || this.players[this.actionIdx].allin);
  }

  _advancePhase() {
    // reset bets para nueva calle
    for (const p of this.players) p.bet = 0;
    this.currentBet = 0;
    this.actionIdx  = (this.dealerIdx + 1) % this.players.length;

    switch (this.phase) {
      case PHASES.PREFLOP:
        this.community.push(this.deck.pop(), this.deck.pop(), this.deck.pop());
        this.phase = PHASES.FLOP;
        break;
      case PHASES.FLOP:
        this.community.push(this.deck.pop());
        this.phase = PHASES.TURN;
        break;
      case PHASES.TURN:
        this.community.push(this.deck.pop());
        this.phase = PHASES.RIVER;
        break;
      case PHASES.RIVER:
        this._showdown();
        break;
    }
  }

  _showdown() {
    this.phase = PHASES.SHOWDOWN;
    const notFolded = this.players.filter(p => !p.folded);
    // evalúa manos y determina ganador
    const ranked = notFolded.map(p => ({
      player: p,
      result: evaluateHand([...p.hand, ...this.community]),
    })).sort((a, b) => b.result.rank - a.result.rank);

    this._awardPot(ranked.map(r => r.player));
  }

  _awardPot(winners) {
    // split pot si hay empate de rank
    const share = Math.floor(this.pot / winners.length);
    for (const w of winners) w.chips += share;
    this.pot = 0;
    this.dealerIdx = (this.dealerIdx + 1) % this.players.length;
  }

  _forceBet(idx, amount) {
    const p = this.players[idx];
    const actual = Math.min(amount, p.chips);
    p.chips -= actual;
    p.bet   += actual;
    this.pot += actual;
    if (p.chips === 0) p.allin = true;
  }

  // ── Estado público (se envía a clientes) ───────────────────────────────
  _state() {
    return {
      phase:      this.phase,
      pot:        this.pot,
      community:  this.community,
      currentBet: this.currentBet,
      actionPlayerId: this.players[this.actionIdx]?.id,
      players: this.players.map(p => ({
        id:     p.id,
        name:   p.name,
        chips:  p.chips,
        bet:    p.bet,
        folded: p.folded,
        allin:  p.allin,
        // la mano solo se revela en showdown
        hand: p.hand,
      })),
    };
  }

  publicState(forPlayerId) {
    const state = this._state();
    // oculta las manos de otros jugadores (excepto en showdown)
    if (this.phase !== PHASES.SHOWDOWN) {
      state.players = state.players.map(p =>
        p.id === forPlayerId ? p : { ...p, hand: p.hand.map(() => "??") }
      );
    }
    return state;
  }
}

module.exports = { PokerGame, PHASES };
