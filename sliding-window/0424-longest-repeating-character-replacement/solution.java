import java.util.*;

class Solution {
    public int characterReplacement(String s, int k) {
      return -1; // TODO
    }

    record TestCase(String s, int k, int expected) {}

    public static void main(String[] args) {
        Solution s = new Solution();

        List<TestCase> tests = List.of(
            new TestCase("ABAB", 2, 4),
            new TestCase("AABABBA", 1, 4),
            new TestCase("AAAA", 0, 4),
            new TestCase("ABCDE", 1, 2)
        );

        int correct = 0;
        for (int i = 0; i < tests.size(); i++) {
            TestCase t = tests.get(i);
            int actual = s.characterReplacement(t.s(), t.k());
            boolean passed = actual == t.expected();
            correct += passed ? 1 : 0;

            System.out.printf("Test %d: %s%n", i, passed ? "PASS" : "FAIL");
            System.out.printf("\tExpected: %s%n", t.expected());
            System.out.printf("\tActual:   %s%n", actual);
        }

        System.out.printf("%n%d / %d correct.%n", correct, tests.size());
    }
}
