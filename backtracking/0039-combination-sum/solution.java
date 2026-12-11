import java.util.*;

class Solution {
    public List<List<Integer>> combinationSum(int[] candidates, int target) {
      return new ArrayList<>(); // TODO
    }

    record TestCase(int[] candidates, int target, List<List<Integer>> expected) {}

    // order doesn't matter: sort each combo, then the list of combos
    static List<List<Integer>> normalize(List<List<Integer>> res) {
        List<List<Integer>> out = new ArrayList<>();
        for (List<Integer> combo : res) {
            List<Integer> c = new ArrayList<>(combo);
            Collections.sort(c);
            out.add(c);
        }
        out.sort((a, b) -> {
            for (int i = 0; i < Math.min(a.size(), b.size()); i++) {
                int cmp = Integer.compare(a.get(i), b.get(i));
                if (cmp != 0) return cmp;
            }
            return Integer.compare(a.size(), b.size());
        });
        return out;
    }

    public static void main(String[] args) {
        Solution s = new Solution();

        List<TestCase> tests = List.of(
            new TestCase(new int[]{2, 3, 6, 7}, 7, List.of(List.of(2, 2, 3), List.of(7))),
            new TestCase(new int[]{2, 3, 5}, 8, List.of(List.of(2, 2, 2, 2), List.of(2, 3, 3), List.of(3, 5))),
            new TestCase(new int[]{2}, 1, List.of())
        );

        int correct = 0;
        for (int i = 0; i < tests.size(); i++) {
            TestCase t = tests.get(i);
            List<List<Integer>> actual = s.combinationSum(t.candidates(), t.target());
            actual = normalize(actual);
            boolean passed = actual.equals(t.expected());
            correct += passed ? 1 : 0;

            System.out.printf("Test %d: %s%n", i, passed ? "PASS" : "FAIL");
            System.out.printf("\tExpected: %s%n", t.expected());
            System.out.printf("\tActual:   %s%n", actual);
        }

        System.out.printf("%n%d / %d correct.%n", correct, tests.size());
    }
}
