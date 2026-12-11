import java.util.*;

class Solution {
    public int evalRPN(String[] tokens) {
      return -1; // TODO
    }

    record TestCase(String[] tokens, int expected) {}

    public static void main(String[] args) {
        Solution s = new Solution();

        List<TestCase> tests = List.of(
            new TestCase(new String[]{"2", "1", "+", "3", "*"}, 9),
            new TestCase(new String[]{"4", "13", "5", "/", "+"}, 6),
            new TestCase(new String[]{"10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"}, 22),
            new TestCase(new String[]{"3", "-4", "/"}, 0),
            new TestCase(new String[]{"42"}, 42)
        );

        int correct = 0;
        for (int i = 0; i < tests.size(); i++) {
            TestCase t = tests.get(i);
            int actual = s.evalRPN(t.tokens());
            boolean passed = actual == t.expected();
            correct += passed ? 1 : 0;

            System.out.printf("Test %d: %s%n", i, passed ? "PASS" : "FAIL");
            System.out.printf("\tExpected: %s%n", t.expected());
            System.out.printf("\tActual:   %s%n", actual);
        }

        System.out.printf("%n%d / %d correct.%n", correct, tests.size());
    }
}
