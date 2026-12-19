// Independent verifier #2 for Brouwer $BASE=16 constant-weight code files.
// Verifies: exact length <= n, exact weight == w, uniqueness, all pairwise Hamming distances >= d.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

int main(int argc, char** argv) {
    if (argc != 6) {
        std::cerr << "Usage: verify_hex <file> <n> <d> <w> <expected_M>\n";
        return 1;
    }
    std::string path = argv[1];
    int n = std::stoi(argv[2]), d = std::stoi(argv[3]), w = std::stoi(argv[4]);
    size_t expM = std::stoull(argv[5]);
    std::ifstream in(path);
    if (!in) { std::cerr << "FAIL open " << path << "\n"; return 2; }
    std::string line;
    bool hex = false;
    std::vector<uint64_t> cw;
    while (std::getline(in, line)) {
        while (!line.empty() && (line.back() == '\r' || line.back() == ' ' || line.back() == '\t')) line.pop_back();
        if (line.empty()) continue;
        if (line == "$BASE=16") { hex = true; continue; }
        if (!hex) { std::cerr << "FAIL missing $BASE=16 header\n"; return 3; }
        std::istringstream iss(line);
        std::string tok;
        while (iss >> tok) {
            uint64_t v = 0;
            for (char c : tok) {
                v <<= 4;
                if (c >= '0' && c <= '9') v |= (uint64_t)(c - '0');
                else if (c >= 'a' && c <= 'f') v |= (uint64_t)(c - 'a' + 10);
                else if (c >= 'A' && c <= 'F') v |= (uint64_t)(c - 'A' + 10);
                else { std::cerr << "FAIL bad hex char: " << c << "\n"; return 4; }
            }
            if (n < 64 && (v >> n) != 0) { std::cerr << "FAIL bit >= n in " << tok << "\n"; return 5; }
            if (__builtin_popcountll(v) != w) { std::cerr << "FAIL weight != w in " << tok << "\n"; return 6; }
            cw.push_back(v);
        }
    }
    if (cw.size() != expM) { std::cerr << "FAIL size " << cw.size() << " != " << expM << "\n"; return 7; }
    std::vector<uint64_t> sorted = cw;
    std::sort(sorted.begin(), sorted.end());
    for (size_t i = 1; i < sorted.size(); i++) {
        if (sorted[i] == sorted[i - 1]) { std::cerr << "FAIL duplicate codeword\n"; return 8; }
    }
    int min_d = 999;
    size_t pairs = 0;
    for (size_t i = 0; i < cw.size(); i++) {
        for (size_t j = i + 1; j < cw.size(); j++) {
            int hd = __builtin_popcountll(cw[i] ^ cw[j]);
            if (hd < min_d) min_d = hd;
            if (hd < d) {
                std::cerr << "FAIL dist(" << i << "," << j << ")=" << hd << " < " << d << "\n";
                return 9;
            }
            pairs++;
        }
    }
    std::cout << "V2 OK: " << path << " A(" << n << "," << d << "," << w << ") >= " << cw.size()
              << " (" << pairs << " pairs, min_dist=" << min_d << ")\n";
    return 0;
}
