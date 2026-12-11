import java.util.*;

class Solution {
    public int rob(int[] nums) {
        int n = nums.length;
        if (n <= 2) {
            return Math.max(nums[0], nums[n - 1]);
        }
        int[] opt = new int[n];
        opt[0] = nums[0];
        opt[1] = Math.max(nums[0], nums[1]);

        for (int i = 2; i < n; i++) {
            opt[i] = Math.max(opt[i - 1], nums[i] + opt[i - 2]);
        }

        return opt[n - 1];
    }

    record TestCase(int[] nums, int expected) {
    }

    public static void main(String[] args) {
        Solution s = new Solution();

        List<TestCase> tests = List.of(
                new TestCase(new int[] { 1, 2, 3, 1 }, 4),
                new TestCase(new int[] { 2, 7, 9, 3, 1 }, 12),
                new TestCase(new int[] { 2, 1, 1, 2 }, 4),
                new TestCase(new int[] { 5 }, 5));

        int correct = 0;
        for (int i = 0; i < tests.size(); i++) {
            TestCase t = tests.get(i);
            int actual = s.rob(t.nums());
            boolean passed = actual == t.expected();
            correct += passed ? 1 : 0;

            System.out.printf("Test %d: %s%n", i, passed ? "PASS" : "FAIL");
            System.out.printf("\tExpected: %s%n", t.expected());
            System.out.printf("\tActual:   %s%n", actual);
        }

        System.out.printf("%n%d / %d correct.%n", correct, tests.size());
    }
}
