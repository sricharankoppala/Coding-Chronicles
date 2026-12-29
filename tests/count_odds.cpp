#include <cassert>
#include "../1630-count-odd-numbers-in-an-interval-range/count-odd-numbers-in-an-interval-range.cpp"

int main() {
    Solution solution;
    for (int low = 0; low <= 100; ++low) {
        int expected = 0;
        for (int high = low; high <= 100; ++high) {
            expected += high % 2;
            assert(solution.countOdds(low, high) == expected);
        }
    }
    assert(solution.countOdds(0, 1000000000) == 500000000);
}
