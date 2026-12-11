import java.util.*;

class Solution {
    public int maxSubArray(int[] nums) {
        // implement kadane

        int arr_max = nums[0];
        int cur_arr = nums[0];

        for (int i = 1; i < nums.length; i++) {
            int el = nums[i];
            if (cur_arr < 0 && el > cur_arr) {
                cur_arr = el;
            } else {
                cur_arr += el;
            }
            arr_max = Math.max(arr_max, cur_arr);
        }
        return arr_max;
    }

    record TestCase(int[] nums, int expected) {
    }

    public static void main(String[] args) {
        Solution s = new Solution();

        List<TestCase> tests = List.of(
                new TestCase(new int[] { -2, 1, -3, 4, -1, 2, 1, -5, 4 }, 6),
                new TestCase(new int[] { 1 }, 1),
                new TestCase(new int[] { 5, 4, -1, 7, 8 }, 23),
                new TestCase(new int[] { -3, -1, -2 }, -1));

        int correct = 0;
        for (int i = 0; i < tests.size(); i++) {
            TestCase t = tests.get(i);
            int actual = s.maxSubArray(t.nums());
            boolean passed = actual == t.expected();
            correct += passed ? 1 : 0;

            System.out.printf("Test %d: %s%n", i, passed ? "PASS" : "FAIL");
            System.out.printf("\tExpected: %s%n", t.expected());
            System.out.printf("\tActual:   %s%n", actual);
        }

        System.out.printf("%n%d / %d correct.%n", correct, tests.size());
    }
}
