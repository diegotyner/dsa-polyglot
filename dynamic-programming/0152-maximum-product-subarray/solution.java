import java.util.*;

class Solution {
    public int maxProduct(int[] nums) {
      return -1; // TODO
    }

    record TestCase(int[] nums, int expected) {}

    public static void main(String[] args) {
        Solution s = new Solution();

        List<TestCase> tests = List.of(
            new TestCase(new int[]{2, 3, -2, 4}, 6),
            new TestCase(new int[]{-2, 0, -1}, 0),
            new TestCase(new int[]{-2, 3, -4}, 24),
            new TestCase(new int[]{-2}, -2),
            new TestCase(new int[]{0, 2}, 2)
        );

        int correct = 0;
        for (int i = 0; i < tests.size(); i++) {
            TestCase t = tests.get(i);
            int actual = s.maxProduct(t.nums());
            boolean passed = actual == t.expected();
            correct += passed ? 1 : 0;

            System.out.printf("Test %d: %s%n", i, passed ? "PASS" : "FAIL");
            System.out.printf("\tExpected: %s%n", t.expected());
            System.out.printf("\tActual:   %s%n", actual);
        }

        System.out.printf("%n%d / %d correct.%n", correct, tests.size());
    }
}
