#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

template <typename T>
std::ostream& operator<<(std::ostream& os, const std::vector<T>& v) {
    os << "[";
    for (size_t i = 0; i < v.size(); i++) {
        os << v[i];
        if (i + 1 < v.size()) os << ", ";
    }
    os << "]";
    return os;
}

class Solution {
public:
    std::vector<std::vector<int>> combinationSum(std::vector<int>& candidates, int target) {
      return {}; // TODO
    }
};

struct TestCase {
    std::vector<int> candidates;
    int target;
    std::vector<std::vector<int>> expected;
};

int main() {
    std::vector<TestCase> tests = {
        {{2, 3, 6, 7}, 7, {{2, 2, 3}, {7}}},
        {{2, 3, 5}, 8, {{2, 2, 2, 2}, {2, 3, 3}, {3, 5}}},
        {{2}, 1, {}}
    };

    Solution sol;
    int correct = 0;

    for (size_t i = 0; i < tests.size(); i++) {
        TestCase& t = tests[i];
        auto actual = sol.combinationSum(t.candidates, t.target);
        // order doesn't matter: sort each combo, then the list of combos
        for (auto& combo : actual) std::sort(combo.begin(), combo.end());
        std::sort(actual.begin(), actual.end());
        bool passed = (actual == t.expected);
        correct += passed;

        std::cout << "Test " << i << ": " << (passed ? "PASS" : "FAIL") << "\n";
        std::cout << "\tExpected: " << t.expected << "\n";
        std::cout << "\tActual:   " << actual << "\n";
    }

    std::cout << "\n" << correct << " / " << tests.size() << " correct.\n";
    return 0;
}
