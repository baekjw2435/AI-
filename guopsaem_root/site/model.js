// Game model for the 구없샘 engine page: a line-by-line port of ModelV3 in verifier_v3/verify_v3.py
// (vertices, word groups, positions, pair cancellation, static labels, canonical core, solver input text).
// The solver input it writes must be byte-identical to ModelV3.numeric_input (checked by test_model.mjs).
'use strict';

function conv(s) {
  const off = s.codePointAt(0) - 0xAC00;
  if (!(off >= 0 && off < 11172)) throw new Error('only precomposed Korean syllables are supported');
  const ini = Math.floor(off / 588), rem = off % 588, vow = Math.floor(rem / 28);
  if (ini === 5 && [2, 6, 7, 12, 17, 20].includes(vow)) return String.fromCharCode(0xAC00 + 11 * 588 + rem);
  if (ini === 5 && [0, 1, 8, 11, 13, 18].includes(vow)) return String.fromCharCode(0xAC00 + 2 * 588 + rem);
  if (ini === 2 && [6, 12, 17, 20].includes(vow)) return String.fromCharCode(0xAC00 + 11 * 588 + rem);
  return null;
}

// Python's ordering of tuples: element by element, a shorter prefix first.
function cmpTuple(a, b) {
  const n = Math.min(a.length, b.length);
  for (let i = 0; i < n; i++) { if (a[i] < b[i]) return -1; if (a[i] > b[i]) return 1; }
  return a.length - b.length;
}

class Model {
  constructor(text) {
    const words = text.replace(/^\uFEFF/, '').split(/\s+/).filter(Boolean);
    if (!words.length) throw new Error('empty dictionary');
    if (new Set(words).size !== words.length) throw new Error('duplicate dictionary word');
    for (const w of words) for (const c of w) {
      const o = c.codePointAt(0);
      if (o < 0xAC00 || o > 0xD7A3) throw new Error('dictionary contains a non-Hangul token');
    }
    this.words = words;
    this.starts = new Set(words.map(w => w[0]));
    const raw = new Set([...this.starts, ...words.map(w => w[w.length - 1])]);
    const keyMap = new Map();
    for (const x of raw) { const k = this.key(x); keyMap.set(k.join('/'), k); }
    this.keys = [...keyMap.values()].sort(cmpTuple);
    this.vertex = new Map(this.keys.map((k, i) => [k.join('/'), i]));
    this.names = this.keys.map(k => k.length ? k.join('/') : '-');
    const sourcesOf = new Map();
    for (const s of this.starts) sourcesOf.set(s, this.keys.map((k, i) => k.includes(s) ? i : -1).filter(i => i >= 0));
    this.wordGroupKey = new Map();
    const pop = new Map();
    for (const w of words) {
      const src = sourcesOf.get(w[0]), tgt = this.vertex.get(this.key(w[w.length - 1]).join('/'));
      const id = src.join(',') + '>' + tgt;
      this.wordGroupKey.set(w, id);
      if (!pop.has(id)) pop.set(id, { sources: src, target: tgt, n: 0 });
      pop.get(id).n++;
    }
    const edges = [...pop.values()].sort((a, b) => cmpTuple(a.sources, b.sources) || a.target - b.target);
    if (edges.length > 65535) throw new Error('too many groups');
    this.edges = edges.map(e => [e.sources, e.target]);
    this.groupIndex = new Map(edges.map((e, i) => [e.sources.join(',') + '>' + e.target, i]));
    this.fullCounts = Uint8Array.from(edges.map(e => { if (e.n > 255) throw new Error('group population above 255'); return e.n; }));
    this.available = this.keys.map(() => []);
    this.edges.forEach(([src], g) => { for (const s of src) this.available[s].push(g); });
    this.pairs = []; this.loops = [];
    this.edges.forEach(([src, tgt], g) => {
      if (src.length !== 1) return;
      const s = src[0];
      if (s === tgt) this.loops.push(g);
      else if (s < tgt) { const r = this.groupIndex.get(tgt + '>' + s); if (r !== undefined) this.pairs.push([g, r]); }
    });
    this.groupWords = this.edges.map(() => []);
    for (const w of words) this.groupWords[this.wordGroup(w)].push(w);
  }

  key(s) {
    const alt = conv(s);
    return [...new Set([s, alt])].filter(x => x !== null && this.starts.has(x)).sort();
  }
  vertexOf(s) {
    const v = this.vertex.get(this.key(s).join('/'));
    if (v === undefined) throw new Error(`syllable ${s} is outside the model`);
    return v;
  }
  wordGroup(w) { return this.groupIndex.get(this.wordGroupKey.get(w)); }
  has(w) { return this.wordGroupKey.has(w); }

  // pos = {initial_syllable, history, initial_used_words}
  position(pos) {
    let cur = this.vertexOf(pos.initial_syllable);
    const used = new Set(), counts = Uint8Array.from(this.fullCounts);
    for (const w of pos.initial_used_words || []) {
      if (!this.has(w)) throw new Error(`unknown initially used word: ${w}`);
      if (used.has(w)) throw new Error(`reused initially used word: ${w}`);
      counts[this.wordGroup(w)]--; used.add(w);
    }
    pos.history.forEach((w, i) => {
      if (!this.has(w)) throw new Error(`unknown history word at ply ${i + 1}: ${w}`);
      if (used.has(w)) throw new Error(`reused history word at ply ${i + 1}: ${w}`);
      if (!this.keys[cur].includes(w[0])) throw new Error(`illegal history connection at ply ${i + 1}: ${w}`);
      counts[this.wordGroup(w)]--; cur = this.vertexOf(w[w.length - 1]); used.add(w);
    });
    return { cur, counts, used };
  }

  reduce(cur, counts) {
    const r = Uint8Array.from(counts);
    for (const [a, b] of this.pairs) { const m = Math.min(r[a], r[b]); r[a] -= m; r[b] -= m; }
    for (const l of this.loops) r[l] %= 2;
    const reach = new Uint8Array(this.keys.length); reach[cur] = 1;
    const q = [cur];
    for (let i = 0; i < q.length; i++) for (const g of this.available[q[i]]) {
      if (r[g]) { const t = this.edges[g][1]; if (!reach[t]) { reach[t] = 1; q.push(t); } }
    }
    this.edges.forEach(([src], g) => { if (r[g] && !src.some(s => reach[s])) r[g] = 0; });
    return r;
  }

  staticLabels(counts) {
    const n = this.keys.length, lab = new Int8Array(n).fill(-1);
    const succ = Array.from({ length: n }, () => new Set());
    const single = new Uint8Array(n), shared = new Uint8Array(n);
    counts.forEach((c, g) => {
      if (!c) return;
      const [src, tgt] = this.edges[g];
      for (const s of src) {
        if (s === tgt) { if (src.length === 1) single[s] = 1; else shared[s] = 1; }
        else succ[s].add(tgt);
      }
    });
    let pending = [...Array(n).keys()];
    while (pending.length) {
      const rest = []; let changed = false;
      for (const s of pending) {
        let allW = true, hasL = false;
        for (const t of succ[s]) { if (lab[t] === 0) { hasL = true; break; } if (lab[t] !== 1) allW = false; }
        if (hasL) { lab[s] = 1; changed = true; }
        else if (allW && !shared[s]) { lab[s] = single[s]; changed = true; }
        else rest.push(s);
      }
      if (!changed) break;
      pending = rest;
    }
    return lab;
  }

  // -> {core, stat}: stat 1 = player to move wins, 0 = loses, -1 = undecided (core = canonical groups)
  normalize(cur, counts) {
    const p = this.reduce(cur, counts), lab = this.staticLabels(p);
    if (lab[cur] !== -1) return { core: p, stat: lab[cur] };
    const seen = new Uint8Array(this.keys.length); seen[cur] = 1;
    const q = [cur];
    for (let i = 0; i < q.length; i++) for (const g of this.available[q[i]]) {
      if (p[g]) { const t = this.edges[g][1]; if (lab[t] === -1 && !seen[t]) { seen[t] = 1; q.push(t); } }
    }
    const core = new Uint8Array(p.length);
    this.edges.forEach(([src, tgt], g) => { if (p[g] && lab[tgt] === -1 && src.some(s => seen[s])) core[g] = p[g]; });
    return { core, stat: -1 };
  }

  numericInput(cur, counts) {
    const lines = [`${this.keys.length} ${this.edges.length} ${cur}`];
    this.edges.forEach(([src, tgt], g) => lines.push([src.length, ...src, tgt, counts[g]].join(' ')));
    return lines.join('\n') + '\n';
  }

  // Moves from the current vertex, one entry per word group still available.
  moves(cur, counts, used) {
    const out = [];
    for (const g of this.available[cur]) {
      if (!counts[g]) continue;
      const words = this.groupWords[g].filter(w => !used.has(w) && this.keys[cur].includes(w[0]));
      if (words.length) out.push({ group: g, words, target: this.edges[g][1] });
    }
    return out;
  }
}

if (typeof module !== 'undefined') module.exports = { conv, Model };
