class Solution {
public:
    int countOdds(int low, int high) {
        // Subtract the count strictly below low from the count through high.
        return high / 2 + high % 2 - low / 2;
    }
};
