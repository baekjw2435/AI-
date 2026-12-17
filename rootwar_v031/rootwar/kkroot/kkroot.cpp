// kkroot.cpp — 끝말잇기 루트전 정확 계산기 v0.3.1
//
// 규칙: 1:1, 못 이으면 패배, 단어(철자) 재사용 불가, 표준 두음(역방향 없음),
//       입력 파일의 단어만 사용. 기본값: 제시 음절에도 두음 적용(--no-start-dueum 으로 끔).
// 목표: 각 제시 음절에 대해 선공(제시받은 쪽) 승/패를 증명과 함께 계산.
//
// 빌드: g++ -O2 -std=c++17 -o kkroot kkroot.cpp
// 설계와 정당성 증명은 DESIGN.md 참고.

#include <algorithm>
#include <chrono>
#include <cmath>
#include <limits>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <thread>
#include <unordered_map>
#include <unordered_set>
#include <vector>

using namespace std;
typedef uint64_t u64;
typedef uint32_t u32;
namespace fs = std::filesystem;

// ============================================================ 유틸
static bool utf8_decode(const string& s, u32string& out) {
    out.clear();
    size_t i = 0, n = s.size();
    while (i < n) {
        unsigned char c = (unsigned char)s[i];
        if (c < 0x80) { out.push_back(c); i += 1; }
        else if ((c >> 5) == 6 && i + 1 < n) { out.push_back(((c & 0x1F) << 6) | (s[i+1] & 0x3F)); i += 2; }
        else if ((c >> 4) == 14 && i + 2 < n) { out.push_back(((c & 0x0F) << 12) | ((s[i+1] & 0x3F) << 6) | (s[i+2] & 0x3F)); i += 3; }
        else if ((c >> 3) == 30 && i + 3 < n) { out.push_back(((c & 0x07) << 18) | ((s[i+1] & 0x3F) << 12) | ((s[i+2] & 0x3F) << 6) | (s[i+3] & 0x3F)); i += 4; }
        else return false;
    }
    return true;
}
static string utf8_encode(const u32string& s) {
    string o;
    for (char32_t c : s) {
        if (c < 0x80) o += char(c);
        else if (c < 0x800) { o += char(0xC0 | (c >> 6)); o += char(0x80 | (c & 0x3F)); }
        else if (c < 0x10000) { o += char(0xE0 | (c >> 12)); o += char(0x80 | ((c >> 6) & 0x3F)); o += char(0x80 | (c & 0x3F)); }
        else { o += char(0xF0 | (c >> 18)); o += char(0x80 | ((c >> 12) & 0x3F)); o += char(0x80 | ((c >> 6) & 0x3F)); o += char(0x80 | (c & 0x3F)); }
    }
    return o;
}
static string u8(char32_t c) { return utf8_encode(u32string(1, c)); }
static string hexname(char32_t c) { char b[16]; snprintf(b, sizeof b, "U+%04X", (unsigned)c); return b; }

struct SHA256 {
    uint32_t h[8]; uint64_t len = 0; unsigned char buf[64]; size_t bl = 0;
    static uint32_t ror(uint32_t x, int n) { return (x >> n) | (x << (32 - n)); }
    SHA256() { uint32_t i[8] = {0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19}; memcpy(h, i, sizeof h); }
    void block(const unsigned char* p) {
        static const uint32_t k[64] = {
            0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
            0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
            0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
            0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2};
        uint32_t w[64];
        for (int i = 0; i < 16; i++) w[i] = (p[4*i] << 24) | (p[4*i+1] << 16) | (p[4*i+2] << 8) | p[4*i+3];
        for (int i = 16; i < 64; i++) { uint32_t s0 = ror(w[i-15],7) ^ ror(w[i-15],18) ^ (w[i-15] >> 3), s1 = ror(w[i-2],17) ^ ror(w[i-2],19) ^ (w[i-2] >> 10); w[i] = w[i-16] + s0 + w[i-7] + s1; }
        uint32_t a=h[0],b=h[1],c=h[2],d=h[3],e=h[4],f=h[5],g=h[6],hh=h[7];
        for (int i = 0; i < 64; i++) {
            uint32_t S1 = ror(e,6) ^ ror(e,11) ^ ror(e,25), ch = (e & f) ^ (~e & g), t1 = hh + S1 + ch + k[i] + w[i];
            uint32_t S0 = ror(a,2) ^ ror(a,13) ^ ror(a,22), mj = (a & b) ^ (a & c) ^ (b & c), t2 = S0 + mj;
            hh=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2;
        }
        h[0]+=a; h[1]+=b; h[2]+=c; h[3]+=d; h[4]+=e; h[5]+=f; h[6]+=g; h[7]+=hh;
    }
    void add(const string& s) { for (unsigned char c : s) { buf[bl++] = c; len++; if (bl == 64) { block(buf); bl = 0; } } }
    string hex() {
        uint64_t bits = len * 8; buf[bl++] = 0x80;
        if (bl > 56) { while (bl < 64) buf[bl++] = 0; block(buf); bl = 0; }
        while (bl < 56) buf[bl++] = 0;
        for (int i = 7; i >= 0; i--) buf[bl++] = (unsigned char)(bits >> (8*i));
        block(buf);
        char o[65]; for (int i = 0; i < 8; i++) snprintf(o + 8*i, 9, "%08x", h[i]); return string(o, 64);
    }
};

static u64 sm_state = 0x9E3779B97F4A7C15ULL;
static u64 splitmix() { u64 z = (sm_state += 0x9E3779B97F4A7C15ULL); z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL; z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL; return z ^ (z >> 31); }

// ============================================================ 두음 (표준, 1회, 역방향 없음)
static bool is_syl(char32_t c) { return c >= 0xAC00 && c <= 0xD7A3; }
static char32_t dueum(char32_t c) {
    if (!is_syl(c)) return 0;
    int i = c - 0xAC00, cho = i / 588, jung = (i % 588) / 28, jong = i % 28;
    auto mk = [&](int a) { return (char32_t)(0xAC00 + a * 588 + jung * 28 + jong); };
    if (cho == 5) { // ㄹ
        if (jung == 0 || jung == 1 || jung == 8 || jung == 11 || jung == 13 || jung == 18) return mk(2);   // ㅏㅐㅗㅚㅜㅡ → ㄴ
        if (jung == 2 || jung == 6 || jung == 7 || jung == 12 || jung == 17 || jung == 20) return mk(11);  // ㅑㅕㅖㅛㅠㅣ → ㅇ
    }
    if (cho == 2) { // ㄴ
        if (jung == 6 || jung == 12 || jung == 17 || jung == 20) return mk(11);                              // ㅕㅛㅠㅣ → ㅇ
    }
    return 0;
}

// ============================================================ 설정
struct Config {
    string in, out = "kkroot_out";
    vector<char32_t> starts;
    u64 nodeBudget = 0;      // 0 = 무제한
    double timeBudget = 0;   // 초, 0 = 무제한
    size_t ttMB = 1024;
    int shardI = 0, shardN = 1;
    bool plain = false, startDueum = true, proof = true, force = false, quiet = false;
    u64 maxProof = 0;        // 증명 레코드 상한, 0 = 무제한
    double eps = 0.5;        // df-pn 1+ε 기법 (0 = 표준 df-pn)
    int debugDepth = -1;
    bool wpns = true;        // 약한 증명수(WPNS): dn = max(자식 pn) + (미해결 자식 수 - 1)
    bool incAttr = true;     // 증분 자식 평가 (어트랙터 불변이면 재계산 생략)
    bool lemma = false;      // 가드 보조정리 학습 (v0.3, 기본 꺼짐: 노드 수는 크게 줄지만 추출 비용 때문에 시간은 경우에 따라 늘어남)
    int lemBudget = 400;     // 보조정리 하나를 뽑을 때 따라가는 증명 국면 상한
    u64 lemMinWork = 2, lemMaxWork = 20000;  // 이 범위의 탐색량으로 증명된 국면에서만 추출
    int lemPerNode = 16, lemMaxSize = 64;
};

// ============================================================ 게임 데이터
struct Game {
    vector<u32string> words;            // 정렬된 고유 단어
    string sha;
    bool hasRows = false;
    map<char32_t, vector<u32string>> rows;
    vector<char32_t> keyOrder;
    // 노드
    int N = 0;
    vector<vector<int>> nodeWords;      // 노드의 선택지 단어 (정렬)
    map<char32_t, int> nodeOf;          // 게임 중 음절 → 노드
    map<char32_t, int> startNode;       // 제시 음절 → 노드
    vector<string> nodeName;
    // 그룹 (첫음절, 끝음절) — 검증기 단위
    int G = 0;
    vector<char32_t> gStart, gEnd;
    vector<vector<int>> gWords;
    vector<int> gClass, wGroup;
    // 클래스 (첫음절, 끝노드) — 탐색 단위
    int K = 0;
    vector<int> kEnd, kMult;
    vector<vector<int>> kFrom, kGroups;
    vector<char> kPureLoop;
    vector<vector<int>> optc, optg, loopsAt;
    vector<vector<pair<int,int>>> rev;  // x → (y,k): k는 y에서 칠 수 있고 x로 끝남 (순수 루프 제외)
};

static void die(const string& m) { cerr << "오류: " << m << "\n"; exit(1); }
struct ExportError { string msg; };   // 증명 출력 실패: 해당 음절만 실패 처리하고 계속 진행

static vector<u32string> tokenize(const u32string& s) {
    vector<u32string> out; u32string cur;
    for (char32_t c : s) {
        if (c == U',' || c == U' ' || c == U'\t' || c == 0x3000 || c == U'\r') { if (!cur.empty()) out.push_back(cur); cur.clear(); }
        else cur.push_back(c);
    }
    if (!cur.empty()) out.push_back(cur);
    return out;
}

static void loadGame(Game& g, const Config& cfg, ostream& rep) {
    ifstream f(cfg.in, ios::binary);
    if (!f) die("입력 파일을 열 수 없음: " + cfg.in);
    stringstream ss; ss << f.rdbuf(); string all = ss.str();
    if (all.size() >= 3 && (unsigned char)all[0] == 0xEF && (unsigned char)all[1] == 0xBB && (unsigned char)all[2] == 0xBF) all = all.substr(3);
    set<u32string> W;
    string line; stringstream ls(all); int ln = 0;
    while (getline(ls, line)) {
        ln++;
        u32string L; if (!utf8_decode(line, L)) die("UTF-8 오류, " + to_string(ln) + "행");
        while (!L.empty() && (L.back() == U'\r' || L.back() == U' ' || L.back() == U'\t')) L.pop_back();
        size_t p = 0; while (p < L.size() && (L[p] == U' ' || L[p] == U'\t')) p++;
        L = L.substr(p);
        if (L.empty() || L[0] == U'#') continue;
        size_t colon = L.find(U':');
        u32string rest = L;
        if (colon != u32string::npos) {
            auto kt = tokenize(L.substr(0, colon));
            if (kt.size() != 1 || kt[0].size() != 1 || !is_syl(kt[0][0])) die("행 키가 한 음절이 아님, " + to_string(ln) + "행");
            char32_t key = kt[0][0];
            rest = L.substr(colon + 1);
            g.hasRows = true;
            if (!g.rows.count(key)) g.keyOrder.push_back(key);
            for (auto& t : tokenize(rest)) g.rows[key].push_back(t);
        }
        for (auto& t : tokenize(rest)) {
            for (char32_t c : t) if (!is_syl(c)) die("한글 음절이 아닌 문자가 있는 단어: " + utf8_encode(t) + " (" + to_string(ln) + "행)");
            W.insert(t);
        }
    }
    g.words.assign(W.begin(), W.end());
    if (g.words.empty()) die("단어가 없음");
    SHA256 sh; for (size_t i = 0; i < g.words.size(); i++) { if (i) sh.add("\n"); sh.add(utf8_encode(g.words[i])); }
    g.sha = sh.hex();

    // 음절 → 그 음절로 시작하는 단어
    map<char32_t, vector<int>> bystart;
    for (int i = 0; i < (int)g.words.size(); i++) bystart[g.words[i][0]].push_back(i);
    auto optsIngame = [&](char32_t c) {
        vector<int> v; char32_t d = dueum(c);
        if (bystart.count(c)) v.insert(v.end(), bystart[c].begin(), bystart[c].end());
        if (d && bystart.count(d)) v.insert(v.end(), bystart[d].begin(), bystart[d].end());
        sort(v.begin(), v.end()); v.erase(unique(v.begin(), v.end()), v.end()); return v;
    };
    auto optsStart = [&](char32_t c) {
        if (cfg.startDueum) return optsIngame(c);
        vector<int> v; if (bystart.count(c)) v = bystart[c]; return v;
    };

    // 제시 음절 목록
    vector<char32_t> starts = cfg.starts;
    if (starts.empty()) {
        set<char32_t> s;
        if (g.hasRows) for (char32_t k : g.keyOrder) s.insert(k);
        else for (auto& w : g.words) { s.insert(w[0]); s.insert(w.back()); }
        starts.assign(s.begin(), s.end());
    }

    // 노드: 선택지 집합이 같은 음절끼리 합침
    set<char32_t> S;
    for (auto& w : g.words) { S.insert(w[0]); S.insert(w.back()); }
    map<vector<int>, int> idOf;
    map<int, vector<string>> members;
    auto getNode = [&](const vector<int>& opts) {
        auto it = idOf.find(opts);
        if (it != idOf.end()) return it->second;
        int id = (int)g.nodeWords.size(); idOf[opts] = id; g.nodeWords.push_back(opts); return id;
    };
    for (char32_t c : S) { int n = getNode(optsIngame(c)); g.nodeOf[c] = n; members[n].push_back(u8(c)); }
    for (char32_t c : starts) { int n = getNode(optsStart(c)); g.startNode[c] = n; if (!S.count(c) || !cfg.startDueum) members[n].push_back(u8(c) + (cfg.startDueum ? "" : "(제시)")); }
    g.N = (int)g.nodeWords.size();
    g.nodeName.assign(g.N, "");
    for (auto& m : members) { string s; for (size_t i = 0; i < m.second.size(); i++) { if (i) s += "/"; s += m.second[i]; } g.nodeName[m.first] = s; }

    // 그룹: (첫음절, 끝음절). map 순회 순서 = (첫, 끝) 코드포인트 순 → 그룹 id 순서가 곧 정렬 순서
    map<pair<char32_t,char32_t>, vector<int>> gm;
    for (int i = 0; i < (int)g.words.size(); i++) gm[{g.words[i][0], g.words[i].back()}].push_back(i);
    g.wGroup.assign(g.words.size(), -1);
    for (auto& e : gm) {
        int id = g.G++;
        g.gStart.push_back(e.first.first); g.gEnd.push_back(e.first.second); g.gWords.push_back(e.second);
        for (int w : e.second) g.wGroup[w] = id;
    }
    // 클래스: (첫음절, 끝노드)
    map<pair<char32_t,int>, int> km;
    g.gClass.assign(g.G, -1);
    for (int gi = 0; gi < g.G; gi++) {
        pair<char32_t,int> key{g.gStart[gi], g.nodeOf[g.gEnd[gi]]};
        auto it = km.find(key); int k;
        if (it == km.end()) { k = g.K++; km[key] = k; g.kEnd.push_back(key.second); g.kMult.push_back(0); g.kGroups.emplace_back(); }
        else k = it->second;
        g.gClass[gi] = k; g.kGroups[k].push_back(gi); g.kMult[k] += (int)g.gWords[gi].size();
    }
    for (auto& v : g.kGroups) sort(v.begin(), v.end());
    g.kFrom.assign(g.K, {}); g.optc.assign(g.N, {}); g.optg.assign(g.N, {});
    for (int n = 0; n < g.N; n++) {
        for (int w : g.nodeWords[n]) { int gi = g.wGroup[w]; g.optg[n].push_back(gi); g.optc[n].push_back(g.gClass[gi]); }
        auto uq = [](vector<int>& v) { sort(v.begin(), v.end()); v.erase(unique(v.begin(), v.end()), v.end()); };
        uq(g.optg[n]); uq(g.optc[n]);
        for (int k : g.optc[n]) g.kFrom[k].push_back(n);
    }
    g.kPureLoop.assign(g.K, 0); g.loopsAt.assign(g.N, {}); g.rev.assign(g.N, {});
    for (int k = 0; k < g.K; k++) {
        if (g.kFrom[k].size() == 1 && g.kFrom[k][0] == g.kEnd[k]) { g.kPureLoop[k] = 1; g.loopsAt[g.kEnd[k]].push_back(k); }
        else for (int y : g.kFrom[k]) g.rev[g.kEnd[k]].push_back({y, k});
    }

    // ---------------- 데이터 검사 보고
    rep << "입력: " << cfg.in << "\n";
    rep << "고유 단어: " << g.words.size() << "  SHA-256: " << g.sha << "\n";
    rep << "제시 음절 두음 적용: " << (cfg.startDueum ? "예" : "아니오") << "\n";
    rep << "노드: " << g.N << "  그룹(첫,끝음절): " << g.G << "  클래스(첫음절,끝노드): " << g.K << "\n";
    int pl = 0; for (int k = 0; k < g.K; k++) if (g.kPureLoop[k]) pl += g.kMult[k];
    rep << "순수 루프 단어: " << pl << "\n";
    rep << "합쳐진 음절(선택지 동일):";
    for (auto& m : members) if (m.second.size() > 1) { rep << " ["; for (size_t i = 0; i < m.second.size(); i++) rep << (i ? "=" : "") << m.second[i]; rep << "]"; }
    rep << "\n";
    int warn = 0;
    if (g.hasRows) {
        for (char32_t key : g.keyOrder) {
            set<u32string> rowset(g.rows[key].begin(), g.rows[key].end()), rule;
            for (int w : optsIngame(key)) rule.insert(g.words[w]);
            if (rowset != rule) {
                warn++;
                rep << "[경고] 행 '" << u8(key) << "'이 규칙(두음 포함)과 다름:";
                for (auto& w : rule) if (!rowset.count(w)) rep << " 누락=" << utf8_encode(w);
                for (auto& w : rowset) if (!rule.count(w)) rep << " 초과=" << utf8_encode(w);
                rep << "\n";
            }
        }
    }
    map<char32_t, vector<u32string>> dead;
    for (auto& w : g.words) if (g.nodeWords[g.nodeOf[w.back()]].empty()) dead[w.back()].push_back(w);
    for (auto& d : dead) {
        warn++;
        rep << "[경고] 막다른 끝 음절 '" << u8(d.first) << "' (이 글자로 이을 단어가 목록에 없음) ← ";
        for (auto& w : d.second) rep << utf8_encode(w) << " ";
        rep << "\n";
    }
    for (char32_t c : starts) if (g.nodeWords[g.startNode[c]].empty()) { warn++; rep << "[경고] 제시 음절 '" << u8(c) << "'로 시작할 단어 없음(즉시 패)\n"; }
    rep << "경고 수: " << warn << "\n";
    (void)starts;
}

// ============================================================ 치환표
static const u64 INF = 1ULL << 62;
static inline u64 sadd(u64 a, u64 b) { if (a >= INF || b >= INF) return INF; u64 s = a + b; return s >= INF ? INF - 1 : s; }

struct TTE { u64 k1, k2, pn, dn; u32 work, used; };
struct TT {
    vector<TTE> t; size_t nb = 0; // 버킷 수 (버킷당 4칸)
    void init(size_t mb) {
        size_t n = mb * 1024 * 1024 / sizeof(TTE) / 4; size_t p = 1; while (p * 2 <= n) p *= 2;
        nb = p; t.assign(nb * 4, TTE{0,0,0,0,0,0});
    }
    void clear() { std::fill(t.begin(), t.end(), TTE{0,0,0,0,0,0}); }
    bool get(u64 k1, u64 k2, u64& pn, u64& dn) const {
#ifdef KK_ONE_BUCKET
        const TTE* b = &t[0];
#else
        const TTE* b = &t[(k1 & (nb - 1)) * 4];
#endif
        for (int i = 0; i < 4; i++) if (b[i].used && b[i].k1 == k1 && b[i].k2 == k2) { pn = b[i].pn; dn = b[i].dn; return true; }
        return false;
    }
    void put(u64 k1, u64 k2, u64 pn, u64 dn, u64 work) {
#ifdef KK_ONE_BUCKET
        TTE* b = &t[0];
#else
        TTE* b = &t[(k1 & (nb - 1)) * 4];
#endif
        u32 w = (u32)min<u64>(work, 0xFFFFFFFFULL);
        int victim = -1; u64 vp = ~0ULL;
        for (int i = 0; i < 4; i++) {
            if (b[i].used && b[i].k1 == k1 && b[i].k2 == k2) {
                bool oldProven = b[i].pn == 0 || b[i].dn == 0;
                if (oldProven && !(pn == 0 || dn == 0)) return;
                b[i].pn = pn; b[i].dn = dn; b[i].work = max(b[i].work, w); return;
            }
            u64 pri = !b[i].used ? 0 : ((b[i].pn == 0 || b[i].dn == 0) ? (1ULL << 40) : 0) + b[i].work + 1;
            if (pri < vp) { vp = pri; victim = i; }
        }
        b[victim] = TTE{k1, k2, pn, dn, w, 1};
    }
};

// ============================================================ 탐색기
struct Key { u64 a, b; bool operator==(const Key& o) const { return a == o.a && b == o.b; } };
struct KeyHash { size_t operator()(const Key& k) const { return (size_t)(k.a ^ (k.b * 0x9E3779B97F4A7C15ULL)); } };

struct Solver {
    const Game& g; const Config& cfg; TT tt;
    vector<int> cnt; int cur = 0;
    vector<vector<u64>> Z1, Z2; vector<u64> ZN1, ZN2;
    u64 fh1 = 0, fh2 = 0;             // 전체 상태 해시 (--plain 용)
    u64 fp1 = 0, fp2 = 0;             // 남은 수>0 인 클래스만의 해시 (핵심부 키 계산용)
    vector<int> baseDeg, loopCnt;     // 증분 유지: 순수 루프 제외 선택지 클래스 수, 순수 루프 단어 수
    // 어트랙터 작업 공간
    enum { LU = 0, LN = 1, LP = 2 };
    vector<char> lab; vector<int> rnk, deg, dec, q, nmark;
    vector<u64> kmark; u64 stamp = 0;
    // [GPT fast/ 방식] 증분 경로에서 lab/deg/q/kmark는 탐색 경로를 따라 유지되는 상태다. q의 새 접미사가 라벨 되돌리기 기록.
    vector<int> decremented, excluded;
    struct Frame { size_t labels, degrees, keys; int previous; };
    // 통계/제한
    u64 lastPn = 0, lastDn = 0;   // solveHere가 끝났을 때 루트의 pn/dn (미확정 진척 보고용)
    // 미확정 진척: 현재(루트) 국면의 첫 수 클래스 중 반박된 수(자식 차례가 이김)와 이기는 수를 센다.
    void rootProgress(int& total, int& refuted, int& winning) {
        total = refuted = winning = 0;
        vector<int> ks; for (int k : g.optc[cur]) if (cnt[k]) ks.push_back(k);
        for (int k : ks) { total++; int prev = cur; play(k); Child c; evalChild(c); undo(k, prev); if (c.pn == 0) refuted++; else if (c.dn == 0) winning++; }
    }
    u64 nodes = 0, budget = 0; bool aborted = false; u64 incFast = 0, incSlow = 0; chrono::steady_clock::time_point t0; double tlimit = 0;

    struct Child { u64 k1 = 0, k2 = 0; int k = -1; u64 pn = 1, dn = 1; };

    Solver(const Game& g_, const Config& c) : g(g_), cfg(c) {
        tt.init(cfg.ttMB);
        Z1.resize(g.K); Z2.resize(g.K);
        for (int k = 0; k < g.K; k++) for (int c2 = 0; c2 <= g.kMult[k]; c2++) { Z1[k].push_back(splitmix()); Z2[k].push_back(splitmix()); }
        for (int n = 0; n < g.N; n++) { ZN1.push_back(splitmix()); ZN2.push_back(splitmix()); }
        lab.assign(g.N, 0); rnk.assign(g.N, 0); deg.assign(g.N, 0); dec.assign(g.N, -1); nmark.assign(g.N, 0); kmark.assign(g.K, 0);
        cnt.assign(g.K, 0); baseDeg.assign(g.N, 0); loopCnt.assign(g.N, 0);
        if (cfg.lemma && !cfg.plain) { lemmas.assign(g.N, {}); lemmaPos.assign(g.N, 0); lemSkip.assign(g.N, 0); lemBack.assign(g.N, 0); }
    }
    void reset(int startNode) {
        for (int k = 0; k < g.K; k++) cnt[k] = g.kMult[k];
        fh1 = fh2 = fp1 = fp2 = 0;
        for (int k = 0; k < g.K; k++) { fh1 ^= Z1[k][cnt[k]]; fh2 ^= Z2[k][cnt[k]]; if (cnt[k]) { fp1 ^= Z1[k][cnt[k]]; fp2 ^= Z2[k][cnt[k]]; } }
        for (int n = 0; n < g.N; n++) { baseDeg[n] = 0; loopCnt[n] = 0; for (int k : g.optc[n]) if (cnt[k] && !g.kPureLoop[k]) baseDeg[n]++; for (int k : g.loopsAt[n]) loopCnt[n] += cnt[k]; }
        cur = startNode;
    }
    inline void play(int k) {
        int c = cnt[k];
        fh1 ^= Z1[k][c] ^ Z1[k][c - 1]; fh2 ^= Z2[k][c] ^ Z2[k][c - 1];
        fp1 ^= Z1[k][c]; fp2 ^= Z2[k][c];
        if (c - 1 > 0) { fp1 ^= Z1[k][c - 1]; fp2 ^= Z2[k][c - 1]; }
        cnt[k] = c - 1;
        if (g.kPureLoop[k]) loopCnt[g.kEnd[k]]--;
        else if (c - 1 == 0) for (int y : g.kFrom[k]) baseDeg[y]--;
        cur = g.kEnd[k];
    }
    inline void undo(int k, int prev) {
        int c = cnt[k];
        fh1 ^= Z1[k][c] ^ Z1[k][c + 1]; fh2 ^= Z2[k][c] ^ Z2[k][c + 1];
        if (c > 0) { fp1 ^= Z1[k][c]; fp2 ^= Z2[k][c]; }
        fp1 ^= Z1[k][c + 1]; fp2 ^= Z2[k][c + 1];
        cnt[k] = c + 1;
        if (g.kPureLoop[k]) loopCnt[g.kEnd[k]]++;
        else if (c == 0) for (int y : g.kFrom[k]) baseDeg[y]++;
        cur = prev;
    }

    int loopCount(int n) const { return loopCnt[n]; }
    int firstLoop(int n) const { for (int k : g.loopsAt[n]) if (cnt[k]) return k; return -1; }

    // 정리 A(어트랙터, 순수 루프 홀짝 포함). 현재 남은 단어 기준으로 모든 노드에 정적 라벨.
    void attractor() {
        q.clear();
        for (int n = 0; n < g.N; n++) {
            lab[n] = LU; int d = baseDeg[n];
            deg[n] = d;
            if (d == 0) { int L = loopCount(n); if (L & 1) { lab[n] = LN; dec[n] = firstLoop(n); } else lab[n] = LP; rnk[n] = 0; q.push_back(n); }
        }
        for (size_t qi = 0; qi < q.size(); qi++) {
            int x = q[qi];
            for (auto& yk : g.rev[x]) {
                int y = yk.first, k = yk.second;
                if (!cnt[k] || lab[y] != LU) continue;
                if (lab[x] == LP) { lab[y] = LN; dec[y] = k; rnk[y] = rnk[x] + 1; q.push_back(y); }
                else if (--deg[y] == 0) {
                    int L = loopCount(y);
                    if (L & 1) { lab[y] = LN; dec[y] = firstLoop(y); } else lab[y] = LP;
                    rnk[y] = rnk[x] + 1; q.push_back(y);
                }
            }
        }
    }
    // 정리 C(핵심부 키): 현재 노드 + '라벨 없는 노드에서 쳐서 라벨 없는 노드로 가는' 클래스들의 남은 수.
    // attractor() 직후, cur가 라벨 없음일 때만. 남은 수>0 전체 해시에서 핵심부 밖 클래스만 빼서 계산.
    void coreKey(u64& k1, u64& k2) {
        if (++stamp == 0) { fill(kmark.begin(), kmark.end(), 0); stamp = 1; }
        k1 = fp1 ^ ZN1[cur]; k2 = fp2 ^ ZN2[cur];
        for (int x : q) {
            for (auto& yk : g.rev[x]) { int k = yk.second; if (cnt[k] && kmark[k] != stamp) { kmark[k] = stamp; k1 ^= Z1[k][cnt[k]]; k2 ^= Z2[k][cnt[k]]; } }
            for (int k : g.optc[x]) {
                if (!cnt[k] || kmark[k] == stamp) continue;
                bool allLab = true; for (int y : g.kFrom[k]) if (lab[y] == LU) { allLab = false; break; }
                if (allLab) { kmark[k] = stamp; k1 ^= Z1[k][cnt[k]]; k2 ^= Z2[k][cnt[k]]; }
            }
        }
    }
    int coreMobility() const { int m = 0; for (int k : g.optc[cur]) if (cnt[k] && lab[g.kEnd[k]] == LU) m++; return m; }
    int plainMobility() const { int m = 0; for (int k : g.optc[cur]) if (cnt[k]) m++; return m; }

    // ---------- 증분 어트랙터 유지 (GPT fast/kkroot_delta.cpp에서 가져옴, 2차 검토의 T7을 연쇄 라벨까지 확장) ----------
    int liveMobility() const { int total = deg[cur]; for (int k : g.loopsAt[cur]) total += cnt[k] > 0; return total; }
    void dropExit(int y) { decremented.push_back(y); if (--deg[y] == 0) { lab[y] = (loopCount(y) & 1) ? LN : LP; q.push_back(y); } }
    void excludeClass(int k, Key& key) {
        if (kmark[k] == stamp || !cnt[k]) return;
        kmark[k] = stamp; excluded.push_back(k); key.a ^= Z1[k][cnt[k]]; key.b ^= Z2[k][cnt[k]];
    }
    // 핵심부 안의 수 k를 둔다: 기존 라벨은 보존되고, 새로 소진된 클래스의 모든 출발점에서만 새 라벨을 역전파한다.
    Frame pushCore(int k, Key parent, Key& child) {
        Frame saved{q.size(), decremented.size(), excluded.size(), cur};
        int old = cnt[k];
        play(k);
        child.a = parent.a ^ ZN1[saved.previous] ^ ZN1[cur] ^ Z1[k][old];
        child.b = parent.b ^ ZN2[saved.previous] ^ ZN2[cur] ^ Z2[k][old];
        if (cnt[k]) { child.a ^= Z1[k][cnt[k]]; child.b ^= Z2[k][cnt[k]]; }
        else if (!g.kPureLoop[k]) { for (int y : g.kFrom[k]) if (lab[y] == LU) dropExit(y); }
        for (size_t i = saved.labels; i < q.size(); ++i) {
            int x = q[i];
            for (auto yk : g.rev[x]) {
                int y = yk.first, incoming = yk.second;
                if (!cnt[incoming]) continue;
                excludeClass(incoming, child);
                if (lab[y] != LU) continue;
                if (lab[x] == LP) { lab[y] = LN; q.push_back(y); } else dropExit(y);
            }
            for (int out : g.optc[x]) {
                if (!cnt[out] || kmark[out] == stamp) continue;
                const auto& from = g.kFrom[out];
                if (none_of(from.begin(), from.end(), [&](int y) { return lab[y] == LU; })) excludeClass(out, child);
            }
        }
        return saved;
    }
    void popCore(int k, Frame saved) {
        while (excluded.size() > saved.keys) { kmark[excluded.back()] = 0; excluded.pop_back(); }
        while (decremented.size() > saved.degrees) { ++deg[decremented.back()]; decremented.pop_back(); }
        while (q.size() > saved.labels) { lab[q.back()] = LU; q.pop_back(); }
        undo(k, saved.previous);
    }
    // 보조정리 추출은 전체 어트랙터를 다시 계산하므로, 그동안 유지 상태를 보관했다가 되돌린다.
    struct Snap { vector<char> lab; vector<int> deg, q, rnk, dec; vector<u64> kmark; u64 stamp; };
    Snap snap() const { return Snap{lab, deg, q, rnk, dec, kmark, stamp}; }
    void restore(Snap& s) { lab.swap(s.lab); deg.swap(s.deg); q.swap(s.q); rnk.swap(s.rnk); dec.swap(s.dec); kmark.swap(s.kmark); stamp = s.stamp; }

    // ================= 가드 보조정리 (v0.3) =================
    // 노드 v에서 '차례인 쪽이 이김/짐'이 클래스별 남은 수 조건 lo ≤ cnt ≤ hi 아래에서 성립함을 기록.
    // 정당성: DESIGN.md T8 (증명 전략의 발자국 — 승자 수는 하한, 증명이 덮지 않은 응수는 상한 0).
    struct Lemma { bool win; int witness = -1; vector<pair<int,int>> lo, hi; };   // witness: 승 보조정리의 첫 수(클래스)
    struct Guard { map<int,int> lo, hi; int witness = -1; };
    vector<vector<Lemma>> lemmas; vector<int> lemmaPos, lemSkip, lemBack;   // 노드별 추출 실패 백오프
    u64 lemHits = 0, lemMade = 0, lemTried = 0, lemFail = 0;
    const Lemma* lemmaRef() {
        if (lemmas.empty()) return nullptr;
        for (auto& L : lemmas[cur]) {
            bool ok = true;
            for (auto& p : L.lo) if (cnt[p.first] < p.second) { ok = false; break; }
            if (ok) for (auto& p : L.hi) if (cnt[p.first] > p.second) { ok = false; break; }
            if (ok) return &L;
        }
        return nullptr;
    }
    static void toGuard(const Lemma& L, Guard& gd) { for (auto& p : L.lo) gd.lo[p.first] = p.second; for (auto& p : L.hi) gd.hi[p.first] = p.second; gd.witness = L.witness; }
    bool childLoss() {   // play()된 상태: 차례인 쪽이 진다는 것이 이미 알려져 있나
        attractor();
        if (lab[cur] == LP) return true;
        if (lab[cur] == LN) return false;
        if (const Lemma* L = lemmaRef()) return !L->win;
        u64 k1, k2, pn, dn; coreKey(k1, k2);
        return tt.get(k1, k2, pn, dn) && pn >= INF;
    }
    bool fpLoss(Guard& out, int& b) { return fpLossImpl(out, b); }
    bool fpWin(Guard& out, int& b) {
        if (--b < 0) return false;
        if (const Lemma* L = lemmaRef()) { if (!L->win) return false; toGuard(*L, out); return true; }
        attractor();
        int k = -1;
        if (lab[cur] == LN) k = dec[cur];
        else if (lab[cur] == LP) return false;
        else {
            vector<int> cands; for (int k2 : g.optc[cur]) if (cnt[k2] && lab[g.kEnd[k2]] == LU) cands.push_back(k2);
            for (int k2 : cands) { int prev = cur; play(k2); bool l = childLoss(); undo(k2, prev); if (l) { k = k2; break; } }
        }
        if (k < 0) return false;
        int prev = cur; play(k); Guard c; bool ok = fpLoss(c, b); undo(k, prev);
        if (!ok) return false;
        out = c; out.witness = k;
        auto it = out.lo.find(k); out.lo[k] = (it == out.lo.end() ? 0 : it->second) + 1;   // 이 수를 두려면 1개 더
        auto ih = out.hi.find(k); if (ih != out.hi.end()) ih->second += 1;
        return true;
    }
    bool fpLossImpl(Guard& out, int& b) {
        if (--b < 0) return false;
        if (const Lemma* L = lemmaRef()) { if (L->win) return false; toGuard(*L, out); return true; }
        vector<int> opts(g.optc[cur].begin(), g.optc[cur].end());
        for (int k : opts) {
            if (!cnt[k]) { auto ih = out.hi.find(k); if (ih == out.hi.end() || ih->second > 0) out.hi[k] = 0; continue; }  // 증명이 덮지 않는 응수: 0개여야 함
            int prev = cur; play(k); Guard c; bool ok = fpWin(c, b); undo(k, prev);
            if (!ok) return false;
            for (auto& p : c.lo) { int v = p.second; if (p.first == k) { if (v == 0) continue; v += 1; }   // 하한 0이면 이 응수가 사라져도 됨 (GPT 규칙 2)
                auto it = out.lo.find(p.first); if (it == out.lo.end() || it->second < v) out.lo[p.first] = v; }
            for (auto& p : c.hi) { int v = p.second + (p.first == k ? 1 : 0);
                auto it = out.hi.find(p.first); if (it == out.hi.end() || it->second > v) out.hi[p.first] = v; }
        }
        return true;
    }
    void learnLemma(bool win) {
        int v0 = cur;
        lemTried++;
        Guard gd; int b = cfg.lemBudget;
        bool ok = win ? fpWin(gd, b) : fpLossImpl(gd, b);
        if (!ok) { lemFail++; lemBack[v0] = min(lemBack[v0] * 2 + 1, 255); lemSkip[v0] = lemBack[v0]; return; }
        lemBack[v0] = lemBack[v0] / 2;
        Lemma L; L.win = win; L.witness = win ? gd.witness : -1;
        for (auto& p : gd.lo) if (p.second > 0) L.lo.push_back(p);
        for (auto& p : gd.hi) if (p.second < g.kMult[p.first]) L.hi.push_back(p);
        if ((int)(L.lo.size() + L.hi.size()) > cfg.lemMaxSize) { lemFail++; return; }
        // 자기 점검: 방금 증명한 국면 자체는 조건을 만족해야 한다
        for (auto& p : L.lo) if (cnt[p.first] < p.second) die("내부 오류: 보조정리 하한이 현재 국면에서 성립하지 않음");
        for (auto& p : L.hi) if (cnt[p.first] > p.second) die("내부 오류: 보조정리 상한이 현재 국면에서 성립하지 않음");
        auto& v = lemmas[cur];
        if ((int)v.size() < cfg.lemPerNode) v.push_back(L);
        else { v[lemmaPos[cur]] = L; lemmaPos[cur] = (lemmaPos[cur] + 1) % cfg.lemPerNode; }
        lemMade++;
    }
    // ===============================================================
    // 이미 play()된 상태에서 자식 평가 (자식 관점의 pn/dn)
    void evalChild(Child& c) {
        if (cfg.plain) {
            int m = plainMobility();
            if (m == 0) { c.pn = INF; c.dn = 0; return; }
            c.k1 = fh1 ^ ZN1[cur]; c.k2 = fh2 ^ ZN2[cur];
            if (!tt.get(c.k1, c.k2, c.pn, c.dn)) { c.pn = 1; c.dn = (u64)m; }
            return;
        }
        attractor();
        if (lab[cur] == LN) { c.pn = 0; c.dn = INF; return; }
        if (lab[cur] == LP) { c.pn = INF; c.dn = 0; return; }
        coreKey(c.k1, c.k2);
        bool hit = tt.get(c.k1, c.k2, c.pn, c.dn);
        if (!(hit && (c.pn == 0 || c.dn == 0))) {
            if (const Lemma* L = lemmaRef()) { lemHits++; if (L->win) { c.pn = 0; c.dn = INF; } else { c.pn = INF; c.dn = 0; } return; }
        }
        if (!hit) { c.pn = 1; c.dn = (u64)coreMobility(); }
    }
    // 현재 노드의 후보 수 생성. false = 즉시 확정(opn/odn 설정)
    bool genChildren(vector<Child>& ch, u64& opn, u64& odn) {
        ch.clear();
        if (cfg.plain) {
            for (int k : g.optc[cur]) if (cnt[k]) { Child c; c.k = k; ch.push_back(c); }
            if (ch.empty()) { opn = INF; odn = 0; return false; }
            return true;
        }
        attractor();
        if (lab[cur] == LN) { opn = 0; odn = INF; return false; }
        if (lab[cur] == LP) { opn = INF; odn = 0; return false; }
        if (const Lemma* L = lemmaRef()) { lemHits++; if (L->win) { opn = 0; odn = INF; } else { opn = INF; odn = 0; } return false; }
        for (int k : g.optc[cur]) if (cnt[k] && lab[g.kEnd[k]] == LU) { Child c; c.k = k; ch.push_back(c); }
        if (ch.empty()) die("내부 오류: 라벨 없는 노드에 후보 수가 없음");
        return true;
    }
    void checkLimits() {
        if (budget && nodes >= budget) aborted = true;   // --nodes N이면 전개 N회에서 멈춤 (v0.3.1, GPT 지적)
        if (tlimit > 0 && (nodes & 1023) == 0) {
            double s = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
            if (s > tlimit) aborted = true;
        }
    }
    // df-pn (negamax). pn: 둘 차례인 쪽이 이김을 증명하는 비용, dn: 짐을 증명하는 비용
    void mid(u64 thpn, u64 thdn, u64 h1, u64 h2, u64& opn, u64& odn) {
        u64 n0 = nodes++;
        checkLimits();
        vector<Child> ch;
        const bool delta = !cfg.plain && cfg.incAttr;
        if (!delta) {
            if (!genChildren(ch, opn, odn)) { tt.put(h1, h2, opn, odn, 1); return; }
            for (auto& c : ch) { int prev = cur; play(c.k); evalChild(c); undo(c.k, prev); }
        } else {
            // 증분 경로: solveHere에서 한 번 전체 계산한 라벨·키를 경로를 따라 유지 (GPT fast/ 방식).
            if (const Lemma* L = lemmaRef()) { lemHits++; if (L->win) { opn = 0; odn = INF; } else { opn = INF; odn = 0; } tt.put(h1, h2, opn, odn, 1); return; }
            ch.reserve(liveMobility());
            for (int k : g.optc[cur]) {
                if (!cnt[k] || lab[g.kEnd[k]] != LU) continue;
                Child c; c.k = k; Key key;
                Frame saved = pushCore(k, {h1, h2}, key);
                c.k1 = key.a; c.k2 = key.b;
                if (lab[cur] == LN) { c.pn = 0; c.dn = INF; }
                else if (lab[cur] == LP) { c.pn = INF; c.dn = 0; }
                else {
                    bool hit = tt.get(c.k1, c.k2, c.pn, c.dn);
                    if (!(hit && (c.pn == 0 || c.dn == 0))) {
                        if (const Lemma* L = lemmaRef()) { lemHits++; if (L->win) { c.pn = 0; c.dn = INF; } else { c.pn = INF; c.dn = 0; } }
                        else if (!hit) { c.pn = 1; c.dn = (u64)liveMobility(); }
                    }
                }
                popCore(k, saved);
                ch.push_back(c);
            }
            if (ch.empty()) die("내부 오류: 라벨 없는 노드에 후보 수가 없음");
        }
        u64 pn = 0, dn = 0;
        while (true) {
            pn = INF; dn = 0; int best = -1; u64 dn2 = INF; u64 mx = 0, open = 0;
            for (int i = 0; i < (int)ch.size(); i++) {
                if (ch[i].dn < pn) { dn2 = pn; pn = ch[i].dn; best = i; }
                else if (ch[i].dn < dn2) dn2 = ch[i].dn;
                dn = sadd(dn, ch[i].pn);
                if (ch[i].pn > 0) { open++; mx = max(mx, ch[i].pn); }
            }
            if (cfg.wpns && pn > 0 && dn > 0 && dn < INF) dn = (mx >= INF) ? INF : min(INF - 1, mx + open - 1);
            if (pn == 0) { dn = INF; break; }
            if (dn == 0) { pn = INF; break; }
            if (pn >= thpn || dn >= thdn || aborted) break;
            u64 cthpn = (thdn >= INF) ? INF : (cfg.wpns ? thdn - (open - 1) : thdn - dn + ch[best].pn);
            u64 cthdn = thpn;   // [GPT limits.patch] ε가 커도 정수 변환 전에 INF로 상한
            if (dn2 < INF) {
                const double scaled = double(dn2) * (1.0 + cfg.eps);
                const u64 capped = scaled >= double(INF) ? INF : u64(scaled);
                cthdn = min(thpn, max(dn2 + 1, capped));
            }
            Child& cb = ch[best];
            if (!delta) { int prev = cur; play(cb.k); mid(cthpn, cthdn, cb.k1, cb.k2, cb.pn, cb.dn); undo(cb.k, prev); }
            else { Key key; Frame saved = pushCore(cb.k, {h1, h2}, key); mid(cthpn, cthdn, key.a, key.b, cb.pn, cb.dn); popCore(cb.k, saved); }
        }
        opn = pn; odn = dn;
        tt.put(h1, h2, pn, dn, nodes - n0);
        if (!lemmas.empty() && (pn == 0 || dn == 0)) {
            u64 w = nodes - n0;
            if (w >= cfg.lemMinWork && w <= cfg.lemMaxWork && lemSkip[cur] == 0) { Snap st = snap(); learnLemma(pn == 0); restore(st); }
            else if (lemSkip[cur] > 0) lemSkip[cur]--;
        }
    }
    // 현재 상태를 끝까지 증명. 반환: 1 = 둘 차례가 이김, 0 = 짐, -1 = 제한 초과
    int solveHere(u64 nodeLimit, double timeLimit) {
        budget = nodeLimit ? nodes + nodeLimit : 0; tlimit = timeLimit; t0 = chrono::steady_clock::now(); aborted = false;
        Child c; evalChild(c);
        while (!(c.pn == 0 || c.dn == 0) && !aborted) mid(INF, INF, c.k1, c.k2, c.pn, c.dn);
        lastPn = c.pn; lastDn = c.dn;
        if (c.pn == 0) return 1;
        if (c.dn == 0) return 0;
        return -1;
    }
    // 디버그: 현재 상태의 후보 수별 pn/dn 출력 (깊이 d까지, 가장 유망한 수를 따라감)
    void debugTree(int depth, int maxDepth) {
        if (depth > maxDepth) return;
        vector<Child> ch; u64 a, b;
        if (!genChildren(ch, a, b)) { cerr << string(depth * 2, ' ') << "(확정 " << (a == 0 ? "승" : "패") << ")\n"; return; }
        for (auto& c : ch) { int prev = cur; play(c.k); evalChild(c); undo(c.k, prev); }
        sort(ch.begin(), ch.end(), [](const Child& x, const Child& y) { return x.dn < y.dn; });
        cerr << string(depth * 2, ' ') << "[" << g.nodeName[cur] << "] 후보 " << ch.size() << "개\n";
        int shown = 0;
        for (auto& c : ch) {
            if (shown++ >= 6) break;
            cerr << string(depth * 2, ' ') << " - " << utf8_encode(g.words[g.gWords[g.kGroups[c.k][0]][0]]) << " x" << g.kMult[c.k] << "  자식pn=" << (c.pn >= INF ? string("INF") : to_string(c.pn)) << " 자식dn=" << (c.dn >= INF ? string("INF") : to_string(c.dn)) << "\n";
        }
        if (!ch.empty() && ch[0].dn > 0 && ch[0].pn > 0) { int prev = cur; play(ch[0].k); debugTree(depth + 1, maxDepth); undo(ch[0].k, prev); }
    }
    // 이기는 쪽 차례인 상태에서 이기는 클래스 찾기 (증명 출력용)
#ifdef KK_TEST_HOOKS
    long testFailAt = getenv("KK_FAIL_EXPORT_AT") ? atol(getenv("KK_FAIL_EXPORT_AT")) : -1, testCalls = 0;
#endif
    int findWinClass() {
#ifdef KK_TEST_HOOKS
        if (testFailAt >= 0 && testCalls++ == testFailAt) throw ExportError{"시험용 강제 실패"};
#endif
        for (int attempt = 0; attempt < 3; attempt++) {
            vector<int> cands;
            if (!cfg.plain) {
                attractor();
                if (lab[cur] == LN) return dec[cur];
                if (lab[cur] == LP) die("내부 오류: 증명 출력 중 이겨야 할 상태가 어트랙터상 패배");
                for (int k : g.optc[cur]) if (cnt[k] && lab[g.kEnd[k]] == LU) cands.push_back(k);
            } else for (int k : g.optc[cur]) if (cnt[k]) cands.push_back(k);
            vector<pair<u64,int>> order;
            for (int k : cands) {
                int prev = cur; play(k); Child c; evalChild(c); undo(k, prev);
                if (c.pn >= INF) return k;
                order.push_back({c.dn, k});
            }
            // 치환표에서 자식 증명이 밀려났을 수 있음: 부모 항목만 남아 있으면 부모 재탐색은 즉시 끝나므로
            // 자식 국면을 직접 하나씩 다시 증명한다 (유망한 순서: 자식 dn 작은 것부터).
            sort(order.begin(), order.end());
            // 보조정리로 확정된 국면이면 그 첫 수(증인)를 맨 앞에 둔다.
            if (const Lemma* L = lemmaRef()) if (L->win && L->witness >= 0)
                for (size_t i = 0; i < order.size(); i++) if (order[i].second == L->witness) { swap(order[0], order[i]); break; }
            // 후보마다 제한 없이 풀면 어려운 후보 하나에서 끝나지 않을 수 있으므로, 예산을 4배씩 늘리며 번갈아 시도한다.
            for (u64 lim = 2000; lim <= (1ULL << 50); lim *= 4) {
                for (auto& o : order) {
                    int k = o.second, prev = cur; play(k);
                    int r = solveHere(lim, 0);   // 자식 차례 관점: 0 = 자식 차례가 짐 = 이 수가 이기는 수
                    undo(k, prev);
                    if (r == 0) return k;
                }
            }
            throw ExportError{"이긴다고 판정된 국면에서 이기는 수를 재탐색으로도 찾지 못함 (엔진 불일치)"};
        }
        throw ExportError{"이기는 수를 찾지 못함"};
    }
};

// ============================================================ 증명 출력 (검증기 단위 상태 = 음절 + 그룹별 사용 수)
struct Exporter {
    Solver& s; const Game& g; const Config& cfg;
    vector<int> gcnt; char32_t curSyl = 0; bool atRoot = true;
    vector<vector<u64>> ZG1, ZG2; map<char32_t, pair<u64,u64>> ZS; u64 vh1 = 0, vh2 = 0; u64 ZR1, ZR2;
    unordered_set<Key, KeyHash> done;
    unordered_map<Key, int, KeyHash> moveOf;   // 이긴 쪽: 둔 그룹 / 진 쪽: 가장 오래 버틴 그룹
    ostream* out = nullptr; u64 records = 0; bool overflow = false;

    Exporter(Solver& s_, const Game& g_, const Config& c) : s(s_), g(g_), cfg(c) {
        ZG1.resize(g.G); ZG2.resize(g.G);
        for (int i = 0; i < g.G; i++) for (size_t c2 = 0; c2 <= g.gWords[i].size(); c2++) { ZG1[i].push_back(splitmix()); ZG2[i].push_back(splitmix()); }
        ZR1 = splitmix(); ZR2 = splitmix();
    }
    pair<u64,u64> zs(char32_t c) { auto it = ZS.find(c); if (it != ZS.end()) return it->second; auto v = make_pair(splitmix(), splitmix()); ZS[c] = v; return v; }
    void reset(char32_t start) {
        gcnt.assign(g.G, 0); vh1 = vh2 = 0;
        for (int i = 0; i < g.G; i++) { gcnt[i] = (int)g.gWords[i].size(); vh1 ^= ZG1[i][gcnt[i]]; vh2 ^= ZG2[i][gcnt[i]]; }
        curSyl = start; atRoot = true; done.clear(); moveOf.clear(); records = 0; overflow = false;
        s.reset(g.startNode.at(start));
    }
    Key vkey() { auto z = zs(curSyl); Key k{vh1 ^ z.first ^ (atRoot ? ZR1 : 0), vh2 ^ z.second ^ (atRoot ? ZR2 : 0)}; return k; }
    struct Undo { int gi; char32_t syl; bool root; int prevNode; };
    Undo playG(int gi) {
        Undo u{gi, curSyl, atRoot, s.cur};
        vh1 ^= ZG1[gi][gcnt[gi]]; vh2 ^= ZG2[gi][gcnt[gi]]; gcnt[gi]--; vh1 ^= ZG1[gi][gcnt[gi]]; vh2 ^= ZG2[gi][gcnt[gi]];
        s.play(g.gClass[gi]); curSyl = g.gEnd[gi]; atRoot = false; return u;
    }
    void undoG(const Undo& u) {
        int gi = u.gi; vh1 ^= ZG1[gi][gcnt[gi]]; vh2 ^= ZG2[gi][gcnt[gi]]; gcnt[gi]++; vh1 ^= ZG1[gi][gcnt[gi]]; vh2 ^= ZG2[gi][gcnt[gi]];
        s.undo(g.gClass[gi], u.prevNode); curSyl = u.syl; atRoot = u.root;
    }
    u32string nextWord(int gi) const { return g.words[g.gWords[gi][g.gWords[gi].size() - gcnt[gi]]]; }
    // 반환: 이 부분에서 새로 쓴 레코드 수
    u64 exportWin() {
        Key vk = vkey(); if (done.count(vk)) return 0;
        if (overflow) return 0;
        int k = s.findWinClass();
        int gi = -1; for (int x : g.kGroups[k]) if (gcnt[x] > 0) { gi = x; break; }
        if (gi < 0) die("내부 오류: 클래스에 남은 그룹이 없음");
        if (out) (*out) << "W " << utf8_encode(nextWord(gi)) << "\n";
        records++;
        if (cfg.maxProof && records > cfg.maxProof) overflow = true;
        Undo u = playG(gi); u64 sz = 1 + exportLoss(); undoG(u);
        done.insert(vk); moveOf[vk] = gi; return sz;
    }
    u64 exportLoss() {
        Key vk = vkey(); if (done.count(vk)) return 0;
        u64 sz = 0, bestsz = 0; int bestg = -1;
        for (int gi : g.optg[s.cur]) {
            if (!gcnt[gi]) continue;
            Undo u = playG(gi); u64 c = exportWin(); undoG(u);
            sz += c; if (bestg < 0 || c > bestsz) { bestsz = c; bestg = gi; }
        }
        done.insert(vk); moveOf[vk] = bestg; return sz;
    }
    // 저장된 수를 따라 주요 수순 재구성
    vector<u32string> mainLine() {
        vector<u32string> line; vector<Undo> st;
        while (line.size() < g.words.size()) {
            auto it = moveOf.find(vkey()); if (it == moveOf.end() || it->second < 0) break;
            line.push_back(nextWord(it->second)); st.push_back(playG(it->second));
        }
        while (!st.empty()) { undoG(st.back()); st.pop_back(); }
        return line;
    }
};

// ============================================================ 결과 파일
struct Result { char32_t syl; string res; string first; u64 mainLen = 0, proofRec = 0, nodes = 0; double solveMs = 0, exportMs = 0; };

// Serialize only initialization and summary publication. The searches run concurrently.
struct DirectoryLock {
    fs::path path;
    DirectoryLock(const Config& cfg) : path(fs::path(cfg.out) / ".kkroot-lock") {
        for (int i = 0; i < 500; ++i) {
            if (fs::create_directory(path)) return;
            this_thread::sleep_for(chrono::milliseconds(10));
        }
        die("출력 폴더 잠금 확인 필요: " + path.string());
    }
    ~DirectoryLock() { error_code ec; fs::remove(path, ec); }
};

static void initRun(const Config& cfg, const Game& g, const string& report) {
    fs::path dir(cfg.out), manifest = dir / "run.txt";
    string expected = "KKROOT-1 " + g.sha + (cfg.startDueum ? " 1" : " 0");
    DirectoryLock lock(cfg);
    if (fs::exists(manifest)) {
        string saved;
        if (!getline(ifstream(manifest), saved) || saved != expected)
            throw runtime_error("사전 또는 제시 두음 설정이 다릅니다. 새 --out 폴더를 지정하세요.");
    } else {
        if (!fs::is_empty(dir / "res") || !fs::is_empty(dir / "proofs") || fs::exists(dir / "results.tsv"))
            throw runtime_error("이전 형식의 출력이 있습니다. 새 --out 폴더를 지정하세요.");
        ofstream f(dir / "run.tmp");
        f << expected << "\n";
        f.close();
        if (!f) throw runtime_error("실행 정보 쓰기 실패");
        fs::rename(dir / "run.tmp", manifest);
    }
    ofstream f(dir / "data_report.txt");
    f << report;
    f.close();
    if (!f) throw runtime_error("진단 보고서 쓰기 실패");
}

static void writeSummary(const Config& cfg, const Game& g) {
    DirectoryLock lock(cfg);
    vector<pair<char32_t,string>> rowsOut;
    fs::path dir = fs::path(cfg.out) / "res";
    if (!fs::exists(dir)) return;
    for (auto& e : fs::directory_iterator(dir)) {
        if (e.path().extension() != ".tsv") continue;
        ifstream f(e.path()); string line; getline(f, line);
        u32string u; utf8_decode(line, u); if (u.empty()) continue;
        rowsOut.push_back({u[0], line});
    }
    sort(rowsOut.begin(), rowsOut.end());
    ofstream o(fs::path(cfg.out) / "results.tmp");
    o << "음절\t결과\t첫수\t주요수순길이\t증명레코드\t탐색노드\t탐색ms\t증명출력ms\n";
    int w = 0, l = 0, u = 0;
    for (auto& r : rowsOut) { o << r.second << "\n"; if (r.second.find("\tWIN\t") != string::npos) w++; else if (r.second.find("\tLOSS\t") != string::npos) l++; else u++; }
    o.close();
    if (!o) throw runtime_error("결과표 쓰기 실패");
    fs::rename(fs::path(cfg.out) / "results.tmp", fs::path(cfg.out) / "results.tsv");
    if (!cfg.quiet) cerr << "요약: 승 " << w << " / 패 " << l << " / 미확정 " << u << " (총 " << rowsOut.size() << ")  → " << (fs::path(cfg.out) / "results.tsv").string() << "\n";
    (void)g;
}

// A successful independent verification seals this exact result, proof and rule set.
static bool alreadySolved(const Config& cfg, const Game& g, char32_t c) {
    const fs::path out(cfg.out);
    const string name = hexname(c);
    ifstream marker(out / "res" / (name + ".ok"));
    string expected;
    if (!getline(marker, expected)) return false;
    SHA256 hash;
    hash.add("KKROOT-LINES-1 " + g.sha + (cfg.startDueum ? " 1 " : " 0 ") + u8(c) + "\n");
    for (const auto& file : {out / "res" / (name + ".tsv"), out / "proofs" / (name + ".proof"),
                             out / "lines" / (name + ".txt")}) {
        ifstream f(file, ios::binary);
        if (!f) return false;
        char buf[8192];
        while (f.read(buf, sizeof buf) || f.gcount()) hash.add(string(buf, f.gcount()));
        if (!f.eof() || f.bad()) return false;
        hash.add(string(1, '\0'));
    }
    return expected == hash.hex();
}

static void usage() {
    cerr <<
    "사용법: kkroot <단어파일> [옵션]\n"
    "  --out DIR            출력 폴더 (기본 kkroot_out)\n"
    "  --start 락,낙        풀 제시 음절 지정 (기본: 파일의 행 키 전체)\n"
    "  --nodes N            음절당 탐색 노드 상한 (0=무제한, 기본 0)\n"
    "  --time SEC           음절당 시간 상한 초 (0=무제한, 기본 0)\n"
    "  --tt-mb MB           치환표 메모리 (기본 1024)\n"
    "  --shard I/N          N개로 나눈 것 중 I번째(0부터)만 풂 (병렬 실행용)\n"
    "  --no-start-dueum     제시 음절에는 두음 미적용\n"
    "  --no-proof           증명 파일 생략 (승패만)\n"
    "  --max-proof N        증명 레코드 상한 (넘으면 증명 생략 표시)\n"
    "  --eps E              df-pn 1+ε 값 (기본 0.5, 0=표준)\n"
    "  --no-wpns            약한 증명수 끄기 (기본 켜짐)\n"
    "  --no-inc             증분 어트랙터 유지 끄기 (교차검증용, 느림)\n"
    "  --lemma              가드 보조정리 학습 켜기 (노드 수 감소, 시간은 경우에 따라 증감)\n"
    "  --debug-root D       풀이 후 루트에서 깊이 D까지 유망 수순의 pn/dn 출력\n"
    "  --plain              어트랙터/핵심부 키 끄기 (교차검증용, 느림)\n"
    "  --force              이미 푼 음절도 다시 풂\n"
    "  --quiet              진행 로그 최소화\n";
}

int main(int argc, char** argv) {
    ios::sync_with_stdio(false);
    Config cfg;
    vector<string> args(argv + 1, argv + argc);
    if (args.empty()) { usage(); return 1; }
    for (size_t i = 0; i < args.size(); i++) {
        string a = args[i];
        auto next = [&]() { if (i + 1 >= args.size()) die(a + " 뒤에 값 필요"); return args[++i]; };
        if (a == "--out") cfg.out = next();
        else if (a == "--start") { u32string u; utf8_decode(next(), u); for (auto& t : tokenize(u)) { if (t.size() != 1) die("--start 값은 한 음절씩"); cfg.starts.push_back(t[0]); } }
        else if (a == "--nodes") cfg.nodeBudget = stoull(next());
        else if (a == "--time") cfg.timeBudget = stod(next());
        else if (a == "--tt-mb") cfg.ttMB = stoull(next());
        else if (a == "--shard") { string s = next(); size_t p = s.find('/'); if (p == string::npos) die("--shard I/N"); cfg.shardI = stoi(s.substr(0, p)); cfg.shardN = stoi(s.substr(p + 1)); }
        else if (a == "--no-start-dueum") cfg.startDueum = false;
        else if (a == "--no-proof") cfg.proof = false;
        else if (a == "--max-proof") cfg.maxProof = stoull(next());
        else if (a == "--plain") cfg.plain = true;
        else if (a == "--eps") {
            string value = next();
            size_t used = 0;
            try { cfg.eps = stod(value, &used); }
            catch (const exception&) { die("--eps 값 오류"); }
            if (used != value.size() || !isfinite(cfg.eps) || cfg.eps < 0.0)
                die("--eps 값은 0 이상의 유한한 수여야 합니다.");
        }
        else if (a == "--debug-root") cfg.debugDepth = stoi(next());
        else if (a == "--wpns") cfg.wpns = true;
        else if (a == "--no-wpns") cfg.wpns = false;
        else if (a == "--no-inc") cfg.incAttr = false;
        else if (a == "--no-lemma") cfg.lemma = false;
        else if (a == "--lemma") cfg.lemma = true;
        else if (a == "--lemma-budget") cfg.lemBudget = stoi(next());
        else if (a == "--lemma-maxwork") cfg.lemMaxWork = stoull(next());
        else if (a == "--lemma-minwork") cfg.lemMinWork = stoull(next());
        else if (a == "--lemma-per-node") cfg.lemPerNode = stoi(next());
        else if (a == "--lemma-maxsize") cfg.lemMaxSize = stoi(next());
        else if (a == "--force") cfg.force = true;
        else if (a == "--quiet") cfg.quiet = true;
        else if (a == "-h" || a == "--help") { usage(); return 0; }
        else if (!a.empty() && a[0] == '-') die("알 수 없는 옵션 " + a);
        else cfg.in = a;
    }
    if (cfg.in.empty()) { usage(); return 1; }
    if (cfg.shardN < 1 || cfg.shardI < 0 || cfg.shardI >= cfg.shardN) die("--shard는 0 <= I < N 이어야 합니다.");
    fs::create_directories(fs::path(cfg.out) / "res");
    fs::create_directories(fs::path(cfg.out) / "proofs");
    fs::create_directories(fs::path(cfg.out) / "lines");

    Game g;
    stringstream rep; loadGame(g, cfg, rep);
    try { initRun(cfg, g, rep.str()); }
    catch (const exception& e) { die(e.what()); }
    if (!cfg.quiet) cerr << rep.str();

    vector<char32_t> starts;
    for (auto& e : g.startNode) starts.push_back(e.first);
    sort(starts.begin(), starts.end());

    Solver S(g, cfg);
    Exporter E(S, g, cfg);
    int idx = -1;
    for (char32_t c : starts) {
        idx++;
        if (idx % cfg.shardN != cfg.shardI) continue;
        if (!cfg.force && alreadySolved(cfg, g, c)) continue;
        Result R; R.syl = c;
        S.reset(g.startNode.at(c));
        u64 n0 = S.nodes;
        auto t0 = chrono::steady_clock::now();
        int r = S.solveHere(cfg.nodeBudget, cfg.timeBudget);
        R.solveMs = chrono::duration<double, milli>(chrono::steady_clock::now() - t0).count();
        R.nodes = S.nodes - n0;
        R.res = r == 1 ? "WIN" : r == 0 ? "LOSS" : "UNKNOWN";
        if (r < 0 && !cfg.quiet) {
            int tot, rf, wn; S.rootProgress(tot, rf, wn);
            auto f = [](u64 v) { return v >= INF ? string("INF") : to_string(v); };
            cerr << "  [진척] " << u8(c) << " 첫 수(클래스) " << tot << "개 중 반박됨 " << rf << " · 이기는 수 " << wn << " · 루트 pn=" << f(S.lastPn) << " dn=" << f(S.lastDn) << "\n";
        }
        if (cfg.debugDepth >= 0) { S.reset(g.startNode.at(c)); S.debugTree(0, cfg.debugDepth); }
        R.first = "-";
        const fs::path dir(cfg.out);
        const string name = hexname(c);
        const fs::path pp = dir / "proofs" / (name + ".proof");
        const fs::path lp = dir / "lines" / (name + ".txt");
        fs::remove(dir / "res" / (name + ".ok"));
        if (r >= 0 && cfg.proof) {
            auto t1 = chrono::steady_clock::now();
            ofstream pf(pp.string() + ".tmp", ios::binary);
            pf << "KKROOT-PROOF 1\nWORDS_SHA256 " << g.sha << "\nSTART_DUEUM " << (cfg.startDueum ? 1 : 0) << "\nSTART " << u8(c) << "\nCLAIM " << R.res << "\n";
            E.out = &pf; E.reset(c);
            bool exportFailed = false;
            try { if (r == 1) E.exportWin(); else E.exportLoss(); }
            catch (const ExportError& ex) { exportFailed = true; cerr << "[증명 출력 실패] " << u8(c) << ": " << ex.msg << "\n"; }
            pf << (exportFailed ? "FAILED\n" : E.overflow ? "TRUNCATED\n" : "END\n");
            pf.close();
            if (!pf) die("증명 쓰기 실패");
            if (exportFailed) { R.res += "(증명실패)"; S.reset(g.startNode.at(c)); E.reset(c); }   // [Gemini 지적] 예외로 undoG가 생략된 증명 출력 상태도 초기화
            R.proofRec = E.records;
            if (E.overflow && !exportFailed) R.res += "(증명생략)";
            // 수순 기록
            ofstream lf(lp.string() + ".tmp", ios::binary);
            lf << "제시 음절: " << u8(c) << "\n결과: 선공 " << (r == 1 ? "승" : "패") << "\n";
            if (exportFailed) {
                lf << "증명 출력 실패: 수순을 신뢰할 수 없어 기록하지 않음 (승패도 검증 전이라 확정 아님)\n";
            } else if (r == 1) {
                auto line = E.mainLine();
                if (!line.empty()) R.first = utf8_encode(line[0]);
                R.mainLen = line.size();
                lf << "주요 수순(선공 승, 후공은 증명이 가장 큰 응수 선택):\n";
                for (size_t i = 0; i < line.size(); i++) lf << (i + 1) << ". " << (i % 2 == 0 ? "선공 " : "후공 ") << utf8_encode(line[i]) << "\n";
            } else {
                lf << "선공의 모든 첫 수와 후공의 반박:\n";
                for (int gi : g.optg[S.cur]) {
                    if (!E.gcnt[gi]) continue;
                    u32string firstW = E.nextWord(gi);
                    auto u = E.playG(gi);
                    auto line = E.mainLine();
                    lf << "- " << utf8_encode(firstW) << " → ";
                    for (size_t i = 0; i < line.size(); i++) lf << (i ? " " : "") << utf8_encode(line[i]);
                    lf << "\n";
                    R.mainLen = max<u64>(R.mainLen, line.size() + 1);
                    E.undoG(u);
                }
            }
            lf.close();
            if (!lf) die("수순 쓰기 실패");
            fs::rename(pp.string() + ".tmp", pp);
            fs::rename(lp.string() + ".tmp", lp);
            R.exportMs = chrono::duration<double, milli>(chrono::steady_clock::now() - t1).count();
        } else {
            for (const auto& file : {pp, lp})
                if (fs::exists(file)) fs::rename(file, file.string() + ".previous");
        }
        fs::path rp = fs::path(cfg.out) / "res" / (hexname(c) + ".tsv");
        ofstream rf(rp.string() + ".tmp", ios::binary);
        char buf[256];
        snprintf(buf, sizeof buf, "\t%llu\t%llu\t%llu\t%.0f\t%.0f", (unsigned long long)R.mainLen, (unsigned long long)R.proofRec, (unsigned long long)R.nodes, R.solveMs, R.exportMs);
        rf << u8(c) << "\t" << R.res << "\t" << R.first << buf << "\n";
        rf.close();
        if (!rf) die("결과 쓰기 실패");
        fs::rename(rp.string() + ".tmp", rp);
        S.incFast = S.incSlow = 0;
        if (!cfg.quiet && !S.lemmas.empty()) cerr << "  [보조정리] 생성 " << S.lemMade << " / 추출 실패 " << S.lemFail << " / 조회 적중 " << S.lemHits << "\n";
        S.lemHits = S.lemMade = S.lemTried = S.lemFail = 0;
        if (!cfg.quiet) cerr << u8(c) << "\t" << R.res << "\t첫수=" << R.first << "\t노드=" << R.nodes << "\t" << (long long)R.solveMs << "ms\t증명레코드=" << R.proofRec << "\n";
    }
    writeSummary(cfg, g);
    return 0;
}
