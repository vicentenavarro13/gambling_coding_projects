// ─── Deck & Card logic ───────────────────────────────────────────────────────

const SUITS  = ["♠", "♥", "♦", "♣"];
const RANKS  = ["2","3","4","5","6","7","8","9","10","J","Q","K","A"];
const VALUES = { "2":2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9,
                 "10":10,"J":11,"Q":12,"K":13,"A":14 };

function createDeck() {
  const deck = [];
  for (const suit of SUITS)
    for (const rank of RANKS)
      deck.push({ suit, rank, value: VALUES[rank] });
  return deck;
}

function shuffle(deck) {
  for (let i = deck.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [deck[i], deck[j]] = [deck[j], deck[i]];
  }
  return deck;
}

// ─── Evaluador de manos ──────────────────────────────────────────────────────

const HAND_RANK = {
  HIGH_CARD:       1,
  ONE_PAIR:        2,
  TWO_PAIR:        3,
  THREE_OF_A_KIND: 4,
  STRAIGHT:        5,
  FLUSH:           6,
  FULL_HOUSE:      7,
  FOUR_OF_A_KIND:  8,
  STRAIGHT_FLUSH:  9,
  ROYAL_FLUSH:     10,
};

function evaluateHand(cards) {
  // cards: array de 5–7 cartas, devuelve la mejor mano de 5
  const best = bestFiveFromSeven(cards);
  return classifyFive(best);
}

function bestFiveFromSeven(cards) {
  if (cards.length <= 5) return cards;
  let best = null;
  // combinaciones C(7,5) = 21
  for (let i = 0; i < cards.length - 1; i++)
    for (let j = i + 1; j < cards.length; j++) {
      const five = cards.filter((_, idx) => idx !== i && idx !== j);
      const rank = classifyFive(five).rank;
      if (!best || rank > best.rank) best = { cards: five, rank };
    }
  return best.cards;
}

function classifyFive(cards) {
  const values  = cards.map(c => c.value).sort((a, b) => b - a);
  const suits   = cards.map(c => c.suit);
  const isFlush = suits.every(s => s === suits[0]);
  const isStraight = checkStraight(values);

  const counts = {};
  for (const v of values) counts[v] = (counts[v] || 0) + 1;
  const freq = Object.values(counts).sort((a, b) => b - a);

  if (isFlush && isStraight && values[0] === 14) return { name: "Royal Flush",       rank: HAND_RANK.ROYAL_FLUSH };
  if (isFlush && isStraight)                     return { name: "Straight Flush",     rank: HAND_RANK.STRAIGHT_FLUSH };
  if (freq[0] === 4)                             return { name: "Four of a Kind",     rank: HAND_RANK.FOUR_OF_A_KIND };
  if (freq[0] === 3 && freq[1] === 2)            return { name: "Full House",         rank: HAND_RANK.FULL_HOUSE };
  if (isFlush)                                   return { name: "Flush",              rank: HAND_RANK.FLUSH };
  if (isStraight)                                return { name: "Straight",           rank: HAND_RANK.STRAIGHT };
  if (freq[0] === 3)                             return { name: "Three of a Kind",    rank: HAND_RANK.THREE_OF_A_KIND };
  if (freq[0] === 2 && freq[1] === 2)            return { name: "Two Pair",           rank: HAND_RANK.TWO_PAIR };
  if (freq[0] === 2)                             return { name: "One Pair",           rank: HAND_RANK.ONE_PAIR };
  return { name: "High Card", rank: HAND_RANK.HIGH_CARD };
}

function checkStraight(sortedValues) {
  for (let i = 0; i < sortedValues.length - 1; i++)
    if (sortedValues[i] - sortedValues[i + 1] !== 1) return false;
  return true;
}

module.exports = { createDeck, shuffle, evaluateHand };
