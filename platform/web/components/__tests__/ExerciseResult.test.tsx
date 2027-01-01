import { render, screen } from "@testing-library/react";
import ExerciseResult from "@/components/ExerciseResult";

const make = (passed: number, failed: number) => [
  ...Array.from({ length: passed }, (_, i) => ({ name: `test_ok_${i}`, passed: true })),
  ...Array.from({ length: failed }, (_, i) => ({ name: `test_bad_${i}`, passed: false })),
];

describe("ExerciseResult", () => {
  it("does not claim all tests passed when the pass mark is met but one failed", () => {
    render(
      <ExerciseResult result={{ score: 93, passed: true, tests: make(12, 1), feedback: "" }} />
    );
    expect(screen.queryByText("All Tests Passed!")).toBeNull();
    expect(screen.getByText("12/13 Tests Passed")).toBeTruthy();
    expect(screen.getByText("Failed (1)")).toBeTruthy();
    expect(screen.getByText("bad 0")).toBeTruthy();
  });

  it("says all tests passed when none failed", () => {
    render(
      <ExerciseResult result={{ score: 98, passed: true, tests: make(13, 0), feedback: "" }} />
    );
    expect(screen.getByText("All Tests Passed!")).toBeTruthy();
  });

  it("does not mention tests when a pass had no tests", () => {
    render(<ExerciseResult result={{ score: 80, passed: true, tests: [], feedback: "" }} />);
    expect(screen.getByText("Passed!")).toBeTruthy();
  });
});
