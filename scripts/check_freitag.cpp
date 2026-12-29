// Exhaustive bounded mate search from the 2005 diagram. No chess engine.
// Requires chess.hpp from Disservin/chess-library 19b1ba5988df79135383892bd9c5131a7d2ce7b8.
// c++ -std=c++17 -O3 -I.research/chess scripts/check_freitag.cpp -o /tmp/freitag
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
#include "chess.hpp"

using namespace chess;
constexpr auto fen = "r4r1k/pp1bqpp1/2p1p2p/4P3/4B3/4QR2/PPP3PP/5RK1 w - - 4 19";

// Direct-mapped cache. Even when the index is the same we check the board,
// including side, castling rights and en passant. Draw claims are optional
// for the purposes of a negative result, so they are ignored throughout.
struct Entry {
    PackedBoard position{};
    int depth = -1;
    bool win = false;
};
std::vector<Entry> cache(1 << 21);
uint64_t visited = 0;

bool force(Board& b, int left) {
    ++visited;
    bool white = b.sideToMove() == Color::WHITE;
    Movelist moves;
    movegen::legalmoves(moves, b);
    if (moves.empty()) return !white && b.inCheck();
    if (left == 1) {
        for (Move m : moves) {
            if (b.givesCheck(m) == CheckType::NO_CHECK) continue;
            b.makeMove(m);
            bool won = b.inCheck() && !movegen::anylegalmoves(b);
            b.unmakeMove(m);
            if (won) return true;
        }
        return false;
    }
    Entry& slot = cache[b.hash() % cache.size()];
    PackedBoard key = Board::Compact::encode(b);
    if (slot.depth == left && slot.position == key) return slot.win;
    // Test captures and checks early. Move ordering changes only the cost.
    std::partition(moves.begin(), moves.end(), [&](Move m) {
        return b.isCapture(m) || b.givesCheck(m) != CheckType::NO_CHECK;
    });
    for (Move m : moves) {
        b.makeMove(m);
        bool result = force(b, left - 1);
        b.unmakeMove(m);
        // One mate suffices at a White node, one escape at a Black node.
        if (white == result) {
            slot = Entry{key, left, result};
            return result;
        }
    }
    slot = Entry{key, left, !white};
    return !white;
}

int main(int argc, char** argv) {
    const int turns = argc > 1 ? std::stoi(argv[1]) : 6;
    if (turns < 2 || turns > 7) throw std::invalid_argument("use 2 through 7 White turns");
    Board b(fen);
    Movelist first;
    movegen::legalmoves(first, b);
    if (first.size() != 47) throw std::logic_error("wrong initial position");
    std::cout << "turns\twhite\tblack\tmate_in_time\tnodes" << std::endl;
    const bool all_replies = argc > 2 && std::string(argv[2]) == "--rook";
    for (Move m : first) {
        auto label = uci::moveToSan(b, m);
        if (all_replies && label != "Rf6") continue;
        b.makeMove(m);
        if (all_replies) {
            Movelist replies;
            movegen::legalmoves(replies, b);
            if (replies.size() != 28) throw std::logic_error("wrong reply count");
            for (Move n : replies) {
                auto reply = uci::moveToSan(b, n);
                visited = 0;
                b.makeMove(n);
                bool answer = force(b, 2 * turns - 3);
                b.unmakeMove(n);
                std::cout << turns << "\tRf6\t" << reply << '\t' << answer << '\t' << visited << std::endl;
            }
        } else {
            visited = 0;
            bool answer = force(b, 2 * turns - 2);
            std::cout << turns << '\t' << label << "\tall\t" << answer << '\t' << visited << std::endl;
        }
        b.unmakeMove(m);
    }
}
