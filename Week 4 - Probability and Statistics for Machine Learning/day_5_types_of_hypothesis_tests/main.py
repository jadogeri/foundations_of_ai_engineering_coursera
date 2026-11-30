from common.utils import print_header, print_toc_entry, print_sub_section
import numpy as np
import pandas as pd
from scipy.stats import ttest_1samp, ttest_ind, ttest_rel, chi2_contingency, f_oneway
import statsmodels.api as sm
from statsmodels.formula.api import ols


def interpret_p_value(p_val, alpha=0.05):
    if p_val <= alpha:
        return "Reject the null hypothesis (significant difference / association)."
    return "Fail to reject the null hypothesis (no significant difference / association)."


def main():
    print_header("Week 4, Day 5: Types of Hypothesis Tests")

    # =========================================================================
    # SECTION 1: LESSON DEMONSTRATIONS (CHI-SQUARE & ONE-WAY ANOVA)
    # =========================================================================
    print_toc_entry(1, "Lesson Demonstrations (Chi-Square & One-Way ANOVA)")

    # Sub-section 1: Chi-Square Test of Independence
    print_sub_section(1, "Demo 1: Chi-Square Test of Independence (2x2 Contingency Table)")
    contingency_data = pd.DataFrame(
        {
            "Prefer_A": (50, 20),
            "Prefer_B": (30, 40),
        },
        index=("Group_1", "Group_2"),
    )
    chi2_stat, p_val_chi2, dof, expected_freq = chi2_contingency(contingency_data)

    print("Contingency Table:\n", contingency_data)
    print("Chi-Square Statistic =", round(float(chi2_stat), 4))
    print("P-Value =", round(float(p_val_chi2), 4))
    print("Degrees of Freedom =", dof)
    print("Expected Frequencies:\n", np.round(expected_freq, 2))
    print("Result:", interpret_p_value(p_val_chi2))

    # Sub-section 2: One-Way ANOVA
    print_sub_section(2, "Demo 2: One-Way ANOVA (Comparing Three Group Means)")
    group_1_demo = (12, 14, 15, 16, 17)
    group_2_demo = (11, 13, 14, 15, 16)
    group_3_demo = (10, 12, 13, 14, 15)

    f_stat_demo, p_val_anova_demo = f_oneway(group_1_demo, group_2_demo, group_3_demo)

    print("Group 1:", group_1_demo)
    print("Group 2:", group_2_demo)
    print("Group 3:", group_3_demo)
    print("F-Statistic =", round(float(f_stat_demo), 4))
    print("P-Value =", round(float(p_val_anova_demo), 4))
    print("Result:", interpret_p_value(p_val_anova_demo))

    # =========================================================================
    # SECTION 2: HANDS-ON EXERCISES
    # =========================================================================
    print_toc_entry(2, "Hands-on Exercises")

    # Sub-section 1: Exercise 1 - One-Sample, Two-Sample & Paired T-Tests
    print_sub_section(1, "Exercise 1: Conducting T-Tests (One-Sample, Two-Sample, Paired)")

    # 1A. One-Sample T-Test
    data_1samp = (12, 14, 15, 16, 17)
    pop_mean = 15
    t_stat_1, p_val_1 = ttest_1samp(data_1samp, pop_mean)
    print(f"[One-Sample T-Test] Data: {data_1samp} | Pop Mean: {pop_mean}")
    print(f"T-Statistic = {round(float(t_stat_1), 4)} | P-Value = {round(float(p_val_1), 4)}")
    print("Result:", interpret_p_value(p_val_1), "\n")

    # 1B. Two-Sample (Independent) T-Test
    group_1_t = (12, 14, 15, 16, 17)
    group_2_t = (11, 13, 14, 15, 16)
    t_stat_2, p_val_2 = ttest_ind(group_1_t, group_2_t)
    print(f"[Two-Sample T-Test] Group 1: {group_1_t} | Group 2: {group_2_t}")
    print(f"T-Statistic = {round(float(t_stat_2), 4)} | P-Value = {round(float(p_val_2), 4)}")
    print("Result:", interpret_p_value(p_val_2), "\n")

    # 1C. Paired-Sample T-Test
    pre_test = (12, 14, 15, 16, 17)
    post_test = (13, 14, 16, 17, 18)
    t_stat_rel, p_val_rel = ttest_rel(pre_test, post_test)
    print(f"[Paired T-Test] Pre-Test: {pre_test} | Post-Test: {post_test}")
    print(f"T-Statistic = {round(float(t_stat_rel), 4)} | P-Value = {round(float(p_val_rel), 4)}")
    print("Result:", interpret_p_value(p_val_rel))

    # Sub-section 2: Exercise 2 - Chi-Square Test (2x3 Contingency Table)
    print_sub_section(2, "Exercise 2: Performing a Chi-Square Test (2x3 Table)")
    contingency_ex2 = pd.DataFrame(
        {
            "Category_A": (50, 30),
            "Category_B": (30, 40),
            "Category_C": (20, 30),
        },
        index=("Row_1", "Row_2"),
    )
    chi2_ex2, p_val_ex2, dof_ex2, expected_ex2 = chi2_contingency(contingency_ex2)

    print("Contingency Table (2x3):\n", contingency_ex2)
    print("Chi-Square Statistic =", round(float(chi2_ex2), 4))
    print("P-Value =", round(float(p_val_ex2), 4))
    print("Expected Frequencies:\n", np.round(expected_ex2, 2))
    print("Result:", interpret_p_value(p_val_ex2))

    # Sub-section 3: Exercise 3 - One-Way ANOVA
    print_sub_section(3, "Exercise 3: Conducting a One-Way ANOVA")
    group_1_ex3 = (10, 12, 14, 16, 18)
    group_2_ex3 = (9, 11, 13, 15, 17)
    group_3_ex3 = (8, 10, 12, 14, 16)

    f_stat_ex3, p_val_ex3 = f_oneway(group_1_ex3, group_2_ex3, group_3_ex3)

    print("Group 1:", group_1_ex3)
    print("Group 2:", group_2_ex3)
    print("Group 3:", group_3_ex3)
    print("F-Statistic =", round(float(f_stat_ex3), 4))
    print("P-Value =", round(float(p_val_ex3), 4))
    print("Result:", interpret_p_value(p_val_ex3))

    # =========================================================================
    # SECTION 3: ADDITIONAL PRACTICE
    # =========================================================================
    print_toc_entry(3, "Additional Practice")

    # Sub-section 1: Two-Way ANOVA for Interaction Effects
    print_sub_section(1, "Practice 1: Two-Way ANOVA (Testing Interaction Effects)")
    df_scores = pd.DataFrame({
        "teaching_method": np.repeat(("Lecture", "Hands-On"), 12),
        "study_mode": np.tile(np.repeat(("Solo", "Group"), 6), 2),
        "score": (
            72, 75, 70, 74, 71, 73,
            78, 80, 76, 79, 77, 81,
            82, 85, 80, 84, 83, 81,
            90, 92, 88, 94, 91, 89,
        ),
    })

    model = ols("score ~ C(teaching_method) * C(study_mode)", data=df_scores).fit()
    anova_table = sm.stats.anova_lm(model, typ=2)

    print("Two-Way ANOVA Summary Table:")
    print(anova_table.round(4))

    interaction_p = float(anova_table.loc["C(teaching_method):C(study_mode)", "PR(>F)"])
    print("\nInteraction Effect P-Value =", round(interaction_p, 4))
    print("Interaction Result:", interpret_p_value(interaction_p))


if __name__ == "__main__":
    main()
