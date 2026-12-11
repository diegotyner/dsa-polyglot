import java.util.*;

class Solution {
    public int subarraySum(int[] nums, int k) {
      return -1; // TODO
    }

    record TestCase(int[] nums, int k, int expected) {}

    public static void main(String[] args) {
        Solution s = new Solution();

        List<TestCase> tests = List.of(
            new TestCase(new int[]{1, 1, 1}, 2, 2),
            new TestCase(new int[]{1, 2, 3}, 3, 2),
            new TestCase(new int[]{1, -1, 0}, 0, 3),
            new TestCase(new int[]{3, 4, 7, 2, -3, 1, 4, 2}, 7, 4)
        );

        int correct = 0;
        for (int i = 0; i < tests.size(); i++) {
            TestCase t = tests.get(i);
            int actual = s.subarraySum(t.nums(), t.k());
            boolean passed = actual == t.expected();
            correct += passed ? 1 : 0;

            System.out.printf("Test %d: %s%n", i, passed ? "PASS" : "FAIL");
            System.out.printf("\tExpected: %s%n", t.expected());
            System.out.printf("\tActual:   %s%n", actual);
        }

        System.out.printf("%n%d / %d correct.%n", correct, tests.size());
    }
}
