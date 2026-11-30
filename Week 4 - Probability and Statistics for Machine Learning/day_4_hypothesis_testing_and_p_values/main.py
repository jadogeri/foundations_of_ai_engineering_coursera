from common.utils import print_header, print_toc_entry, print_sub_section
import numpy as np
import pandas as pd
from scipy.stats import ttest_1samp, ttest_ind, norm, binomtest
from sklearn.datasets import load_iris


def interpret_p_value(p_val, alpha=0.05):
    if p_val <= alpha:
        return "Reject the null hypothesis (significant difference)."
    return "Fail to reject the null hypothesis (no significant difference)."


def main():
    print_header("Week 4, Day 4: Hypothesis Testing and P-Values")

    # =========================================================================
    # SECTION 1: HYPOTHESIS TESTING CONCEPTS & ERROR TYPES
    # =========================================================================
    print_toc_entry(1, "Hypothesis Testing Concepts & Error Types")

    # Sub-section 1: Error Matrix Summary
    print_sub_section(1, "Decision Matrix (Type I & Type II Errors)")
    error_table = [
        ("H0 is True", "Reject H0", "Type I Error (Alpha - False Positive)"),
        ("H0 is True", "Fail to Reject H0", "Correct Decision"),
        ("H0 is False", "Reject H0", "Correct Decision"),
        ("H0 is False", "Fail to Reject H0", "Type II Error (Beta - False Negative)"),
    ]
    for reality, decision, conclusion in error_table:
        print(f"Reality: {reality:<12} | Decision: {decision:<18} | Conclusion: {conclusion}")

    # =========================================================================
    # SECTION 2: HANDS-ON EXERCISES
    # =========================================================================
    print_toc_entry(2, "Hands-on Exercises")

    # Sub-section 1: Exercise 1 - One-Sample T-Test
    print_sub_section(1, "Exercise 1: One-Sample T-Test")
    data = np.array([12, 14, 15, 16, 17, 18, 19])
    population_mean = 15

    t_stat_1, p_value_1 = ttest_1samp(data, population_mean)
    print("Sample Data =", data)
    print("Hypothesized Population Mean =", population_mean)
    print("T-Statistic =", round(float(t_stat_1), 4))
    print("P-Value =", round(float(p_value_1), 4))
    print("Result:", interpret_p_value(p_value_1, alpha=0.05))

    # Sub-section 2: Exercise 2 - Two-Sample T-Test
    print_sub_section(2, "Exercise 2: Two-Sample Independent T-Test")
    group_1 = np.array([12, 14, 15, 16, 17, 18, 19])
    group_2 = np.array([11, 13, 14, 15, 16, 17, 18])

    t_stat_2, p_value_2 = ttest_ind(group_1, group_2)
    print("Group 1 Scores =", group_1)
    print("Group 2 Scores =", group_2)
    print("T-Statistic =", round(float(t_stat_2), 4))
    print("P-Value =", round(float(p_value_2), 4))
    print("Result:", interpret_p_value(p_value_2, alpha=0.05))

    # =========================================================================
    # SECTION 3: ADDITIONAL PRACTICE
    # =========================================================================
    print_toc_entry(3, "Additional Practice")

    # Sub-section 1: Z-Test for Large Sample Size
    print_sub_section(1, "Practice 1: One-Sample Z-Test (Large Sample Size n >= 30)")
    np.random.seed(42)
    large_sample = np.random.normal(loc=52, scale=10, size=100)
    null_mean = 50
    sample_mean = float(np.mean(large_sample))
    sample_std = float(np.std(large_sample, ddof=1))
    n_large = len(large_sample)

    z_stat = (sample_mean - null_mean) / (sample_std / np.sqrt(n_large))
    # Two-tailed p-value using standard normal CDF
    p_value_z = float(2 * (1 - norm.cdf(abs(z_stat))))

    print(f"Sample Mean (n={n_large}) =", round(sample_mean, 4))
    print("Z-Statistic =", round(z_stat, 4))
    print("P-Value =", round(p_value_z, 4))
    print("Result:", interpret_p_value(p_value_z, alpha=0.05))

    # Sub-section 2: Two-Sample T-Test on Iris Dataset Species
    print_sub_section(2, "Practice 2: Comparing Sepal Length Between Iris Species")
    iris = load_iris()
    df = pd.DataFrame(
        iris.data,
        columns=["sepal_length", "sepal_width", "petal_length", "petal_width"],
    )
    df["species"] = [iris.target_names[i] for i in iris.target]

    setosa_sepal = df[df["species"] == "setosa"]["sepal_length"]
    versicolor_sepal = df[df["species"] == "versicolor"]["sepal_length"]

    t_iris, p_iris = ttest_ind(setosa_sepal, versicolor_sepal)
    print(f"Setosa Mean: {setosa_sepal.mean():.2f} vs. Versicolor Mean: {versicolor_sepal.mean():.2f}")
    print("T-Statistic =", round(float(t_iris), 4))
    print("P-Value =", f"{float(p_iris):.4e}")
    print("Result:", interpret_p_value(p_iris, alpha=0.05))

    # Sub-section 3: Hypothesis Testing on Proportions (Binomial Distribution)
    print_sub_section(3, "Practice 3: Binomial Proportion Hypothesis Test")
    # Example: Testing if a coin is fair (p = 0.5) after observing 62 heads in 100 flips
    k_successes = 62
    n_trials = 100
    expected_p = 0.5

    binom_result = binomtest(k=k_successes, n=n_trials, p=expected_p, alternative="two-sided")
    print(f"Observed Successes: {k_successes}/{n_trials} (Expected p = {expected_p})")
    print("Estimated Proportion =", round(float(binom_result.proportion_estimate), 4))
    print("P-Value =", round(float(binom_result.pvalue), 4))
    print("Result:", interpret_p_value(binom_result.pvalue, alpha=0.05))


if __name__ == "__main__":
    main()
