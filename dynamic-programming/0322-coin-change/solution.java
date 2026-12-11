import java.util.*;

class Solution {
    public int coinChange(int[] coins, int amount) {
      return -1; // TODO
    }

    record TestCase(int[] coins, int amount, int expected) {}

    public static void main(String[] args) {
        Solution s = new Solution();

        List<TestCase> tests = List.of(
            new TestCase(new int[]{1, 2, 5}, 11, 3),
            new TestCase(new int[]{2}, 3, -1),
            new TestCase(new int[]{1}, 0, 0),
            new TestCase(new int[]{186, 419, 83, 408}, 6249, 20)
        );

        int correct = 0;
        for (int i = 0; i < tests.size(); i++) {
            TestCase t = tests.get(i);
            int actual = s.coinChange(t.coins(), t.amount());
            boolean passed = actual == t.expected();
            correct += passed ? 1 : 0;

            System.out.printf("Test %d: %s%n", i, passed ? "PASS" : "FAIL");
            System.out.printf("\tExpected: %s%n", t.expected());
            System.out.printf("\tActual:   %s%n", actual);
        }

        System.out.printf("%n%d / %d correct.%n", correct, tests.size());
    }
}
