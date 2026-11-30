import os
import ssl
import urllib.request
from common.utils import print_header, print_toc_entry, print_sub_section
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import ttest_ind, chi2_contingency, f_oneway
from sklearn.linear_model import LinearRegression


def interpret_p_value(p_val, reject_msg, fail_msg, alpha=0.05):
    if p_val <= alpha:
        return f"Reject H0: {reject_msg}"
    return f"Fail to reject H0: {fail_msg}"


def generate_offline_tips_dataset(n_rows=244):
    """Generates a realistic offline replica of the 244-row Seaborn tips dataset."""
    rng = np.random.default_rng(42)

    size = rng.choice(["1", "2", "3", "4", "5", "6"], size=n_rows, p=[0.02, 0.64, 0.16, 0.15, 0.02, 0.01]).astype(int)
    total_bill = np.round(np.clip(rng.normal(loc=14.0 + 2.8 * size, scale=6.5), 3.07, 50.81), 2)
    tip = np.round(np.clip(0.92 + 0.105 * total_bill + rng.normal(0, 0.85, size=n_rows), 1.00, 10.00), 2)

    sex = rng.choice(["Male", "Female"], size=n_rows, p=[0.64, 0.36])
    smoker = rng.choice(["No", "Yes"], size=n_rows, p=[0.62, 0.38])
    day = rng.choice(["Thur", "Fri", "Sat", "Sun"], size=n_rows, p=[0.25, 0.08, 0.36, 0.31])
    time = np.where(np.isin(day, ["Sat", "Sun"]), "Dinner", rng.choice(["Lunch", "Dinner"], size=n_rows, p=[0.75, 0.25]))

    return pd.DataFrame({
        "total_bill": total_bill,
        "tip": tip,
        "sex": sex,
        "smoker": smoker,
        "day": day,
        "time": time,
        "size": size,
    })


def load_tips_dataset():
    local_file = os.path.join(os.path.dirname(__file__), "tips.csv")
    if os.path.exists(local_file):
        return pd.read_csv(local_file)

    url = "https://githubusercontent.com"
    try:
        ssl_context = ssl._create_unverified_context()
        with urllib.request.urlopen(url, context=ssl_context, timeout=5) as response:
            df = pd.read_csv(response)
    except Exception:
        print("Notice: GitHub unreachable offline. Generating local tips.csv dataset...")
        df = generate_offline_tips_dataset(n_rows=244)

    df.to_csv(local_file, index=False)
    return df


def main():
    print_header("Week 4, Day 7: Statistical Analysis Project - Analyzing Real-World Data")

    # =========================================================================
    # SECTION 1: EXPLORATORY DATA ANALYSIS (EDA)
    # =========================================================================
    print_toc_entry(1, "Exploratory Data Analysis (Tips Dataset)")

    # Sub-section 1: Load, Inspect & Check Missing Data
    print_sub_section(1, "Step 1: Dataset Structure & Summary Statistics")
    df_tips = load_tips_dataset()

    print("Dataset Shape:", df_tips.shape)
    print("\nMissing Values per Column:")
    print(df_tips.isnull().sum())

    print("\nDataset Info:")
    df_tips.info()

    print("\nSummary Statistics (Numerical):")
    print(df_tips.describe().round(4))

    # Sub-section 2: Visualize Distributions & Correlations
    print_sub_section(2, "Step 2: Distribution of Total Bill & Feature Correlation Heatmap")
    plt.figure(figsize=(7, 5))
    sns.histplot(df_tips["total_bill"], kde=True, color="steelblue")
    plt.title("Distribution of Total Bill")
    plt.xlabel("Total Bill ($)")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.show()

    # Keep only numerical columns for Pearson correlation
    numeric_tips = df_tips.select_dtypes(include="number")
    corr_matrix = numeric_tips.corr(method="pearson")

    print("\nCorrelation Matrix (Numerical Features):")
    print(corr_matrix.round(4))

    plt.figure(figsize=(6, 5))
    sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Correlation Heatmap (Tips Dataset)")
    plt.tight_layout()
    plt.show()

    # =========================================================================
    # SECTION 2: HYPOTHESIS TESTING
    # =========================================================================
    print_toc_entry(2, "Hypothesis Testing on Real-World Data")

    # Sub-section 1: Two-Sample T-Test (Tips by Gender)
    print_sub_section(1, "Test 1: Independent T-Test (Male vs. Female Tip Amounts)")
    male_tips = df_tips.loc[df_tips["sex"] == "Male", "tip"]
    female_tips = df_tips.loc[df_tips["sex"] == "Female", "tip"]

    t_stat, p_val_t = ttest_ind(male_tips, female_tips)
    print(f"Male Mean Tip   = ${male_tips.mean():.2f} (n={len(male_tips)})")
    print(f"Female Mean Tip = ${female_tips.mean():.2f} (n={len(female_tips)})")
    print("T-Statistic =", round(float(t_stat), 4))
    print("P-Value     =", round(float(p_val_t), 4))
    print(
        "Conclusion  :",
        interpret_p_value(
            p_val_t,
            reject_msg="Significant difference in tips between genders.",
            fail_msg="No significant difference in tips between genders.",
        ),
    )

    # Sub-section 2: Chi-Square Test of Independence (Smoking Status vs. Time of Day)
    print_sub_section(2, "Test 2: Chi-Square Test (Smoker Status vs. Time of Day)")
    contingency_table = pd.crosstab(df_tips["smoker"], df_tips["time"])
    chi2_stat, p_val_chi2, dof, expected_freq = chi2_contingency(contingency_table)

    print("Contingency Table (Observed):\n", contingency_table)
    print("\nExpected Frequencies:\n", pd.DataFrame(
        np.round(expected_freq, 2),
        index=contingency_table.index,
        columns=contingency_table.columns,
    ))
    print("\nChi-Square Statistic =", round(float(chi2_stat), 4))
    print("Degrees of Freedom   =", dof)
    print("P-Value              =", round(float(p_val_chi2), 4))
    print(
        "Conclusion           :",
        interpret_p_value(
            p_val_chi2,
            reject_msg="Variables are dependent (association exists).",
            fail_msg="Variables are independent (no significant association).",
        ),
    )

    # =========================================================================
    # SECTION 3: REGRESSION ANALYSIS
    # =========================================================================
    print_toc_entry(3, "Linear Regression Analysis (Total Bill vs. Tip)")

    # Sub-section 1: Simple Linear Regression Fit & Visualization
    print_sub_section(1, "Simple Linear Regression: Predicting Tip from Total Bill")
    x_bill = df_tips[["total_bill"]]
    y_tip = df_tips["tip"]

    reg_model = LinearRegression()
    reg_model.fit(x_bill, y_tip)

    slope = float(reg_model.coef_[0])
    intercept = float(reg_model.intercept_)
    r_squared = float(reg_model.score(x_bill, y_tip))

    print(f"Equation       : Tip = {intercept:.4f} + ({slope:.4f} * Total_Bill)")
    print("Slope (B1)     =", round(slope, 4))
    print("Intercept (B0) =", round(intercept, 4))
    print("R-Squared      =", round(r_squared, 4))

    plt.figure(figsize=(7, 5))
    sns.scatterplot(data=df_tips, x="total_bill", y="tip", color="blue", alpha=0.7, label="Actual Tips")
    plt.plot(
        df_tips["total_bill"],
        reg_model.predict(x_bill),
        color="red",
        linewidth=2,
        label="Regression Line",
    )
    plt.title("Total Bill vs. Tip (Simple Linear Regression)")
    plt.xlabel("Total Bill ($)")
    plt.ylabel("Tip ($)")
    plt.legend()
    plt.tight_layout()
    plt.show()

    # =========================================================================
    # SECTION 4: ADDITIONAL PRACTICE
    # =========================================================================
    print_toc_entry(4, "Additional Practice")

    # Sub-section 1: One-Way ANOVA (Tip Amount Across Days of the Week)
    print_sub_section(1, "Practice 1: One-Way ANOVA (Tip Amount by Day of the Week)")
    day_groups = [
        df_tips.loc[df_tips["day"] == day_name, "tip"]
        for day_name in ["Thur", "Fri", "Sat", "Sun"]
    ]
    f_stat_day, p_val_day = f_oneway(*day_groups)

    print("Mean Tip by Day:")
    print(df_tips.groupby("day", observed=False)["tip"].mean().round(4))
    print("\nF-Statistic =", round(float(f_stat_day), 4))
    print("P-Value     =", round(float(p_val_day), 4))
    print(
        "Conclusion  :",
        interpret_p_value(
            p_val_day,
            reject_msg="Tip amounts differ significantly across days of the week.",
            fail_msg="No significant difference in tip amounts across days of the week.",
        ),
    )

    # Sub-section 2: Multiple Linear Regression (Adding Size & Smoker Status)
    print_sub_section(2, "Practice 2: Multiple Linear Regression (Total Bill, Size & Smoker)")
    df_encoded = df_tips.copy()
    df_encoded["smoker_num"] = (df_encoded["smoker"] == "Yes").astype(int)

    feature_cols = ["total_bill", "size", "smoker_num"]
    x_multi = df_encoded[feature_cols]
    y_multi = df_encoded["tip"]

    multi_model = LinearRegression()
    multi_model.fit(x_multi, y_multi)

    print("Intercept (B0) =", round(float(multi_model.intercept_), 4))
    for feat, coef in zip(feature_cols, multi_model.coef_):
        print(f"Slope ({feat:<10}) = {round(float(coef), 4)}")
    print("R-Squared      =", round(float(multi_model.score(x_multi, y_multi)), 4))


if __name__ == "__main__":
    main()
