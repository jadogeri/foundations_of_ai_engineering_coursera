from common.utils import print_header, print_toc_entry, print_sub_section
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import norm, t, chi2
from sklearn.datasets import load_iris


def main():
    print_header("Week 4, Day 3: Statistical Inference - Estimation and Confidence Intervals")

    # =========================================================================
    # SECTION 1: CONFIDENCE INTERVALS FOR SMALL SAMPLES (T-DISTRIBUTION)
    # =========================================================================
    print_toc_entry(1, "Confidence Intervals (Small Samples & Proportions)")

    # Sub-section 1: Sample Data (n < 30 using T-distribution)
    print_sub_section(1, "95% Confidence Interval Using T-Distribution")
    data = np.array([12, 14, 15, 16, 17, 18, 19])
    mean = np.mean(data)
    std_dev = np.std(data, ddof=1)  # ddof=1 for sample standard deviation

    n = len(data)
    t_value = t.ppf(0.975, df=n - 1)
    margin_of_error = t_value * (std_dev / np.sqrt(n))
    ci = (float(mean - margin_of_error), float(mean + margin_of_error))

    print("Sample Data =", data)
    print("Sample Mean =", round(float(mean), 4))
    print("Sample Std Dev =", round(float(std_dev), 4))
    print("95% Confidence Interval (T-dist) =", (round(ci[0], 2), round(ci[1], 2)))

    # Sub-section 2: Confidence Interval for Proportions
    print_sub_section(2, "95% Confidence Interval for Proportions")
    n_prop = 200
    successes = 120
    p_hat = successes / n_prop
    z_prop = norm.ppf(0.975)
    me_prop = z_prop * np.sqrt((p_hat * (1 - p_hat)) / n_prop)
    ci_prop = (float(p_hat - me_prop), float(p_hat + me_prop))

    print(f"Sample Proportion (p_hat = {successes}/{n_prop}) =", p_hat)
    print("95% Proportion CI =", (round(ci_prop[0], 4), round(ci_prop[1], 4)))

    # =========================================================================
    # SECTION 2: HANDS-ON EXERCISES
    # =========================================================================
    print_toc_entry(2, "Hands-on Exercises")

    # Sub-section 1: Exercise 1 - Confidence Intervals for Simulated Sample Data
    print_sub_section(1, "Exercise 1: 95% CI for Random Normal Sample Data")
    np.random.seed(42)
    sim_data = np.random.normal(loc=50, scale=10, size=100)

    ex1_mean = np.mean(sim_data)
    ex1_std = np.std(sim_data, ddof=1)
    ex1_n = len(sim_data)

    z_value = norm.ppf(0.975)
    ex1_moe = z_value * (ex1_std / np.sqrt(ex1_n))
    ex1_ci = (float(ex1_mean - ex1_moe), float(ex1_mean + ex1_moe))

    print("Sample Mean =", round(float(ex1_mean), 4))
    print("95% Confidence Interval =", (round(ex1_ci[0], 2), round(ex1_ci[1], 2)))

    # Sub-section 2: Exercise 2 - Random Sampling & Report on Iris Dataset
    print_sub_section(2, "Exercise 2: Sampling & Confidence Interval Report (Iris Dataset)")
    try:
        url = "https://githubusercontent.com"
        df = pd.read_csv(url)
    except Exception:
        # 100% offline fallback using scikit-learn's built-in Iris dataset
        iris = load_iris()
        df = pd.DataFrame(
            iris.data,
            columns=["sepal_length", "sepal_width", "petal_length", "petal_width"],
        )
        df["species"] = [iris.target_names[i] for i in iris.target]

    sample = df["sepal_length"].sample(30, random_state=42)
    sample_mean = sample.mean()
    sample_std = sample.std()  # pandas .std() defaults to ddof=1
    sample_n = len(sample)

    z_val_iris = norm.ppf(0.975)
    moe_iris = z_val_iris * (sample_std / np.sqrt(sample_n))
    ci_iris = (float(sample_mean - moe_iris), float(sample_mean + moe_iris))

    print("Sample Size (n) =", sample_n)
    print("Sample Mean (sepal_length) =", round(float(sample_mean), 4))
    print("95% Confidence Interval =", (round(ci_iris[0], 2), round(ci_iris[1], 2)))
    print(
        f"Interpretation: We are 95% confident the true population mean of sepal_length lies between {ci_iris[0]:.2f} and {ci_iris[1]:.2f}."
    )

    # =========================================================================
    # SECTION 3: ADDITIONAL PRACTICE
    # =========================================================================
    print_toc_entry(3, "Additional Practice")

    # Sub-section 1: Confidence Interval for Variance (Chi-Square Distribution)
    print_sub_section(1, "Practice 1: 95% Confidence Interval for Variance")
    sample_var = float(sample.var())
    df_chi2 = sample_n - 1
    chi2_lower = chi2.ppf(0.025, df=df_chi2)
    chi2_upper = chi2.ppf(0.975, df=df_chi2)
    var_ci = (
        float((df_chi2 * sample_var) / chi2_upper),
        float((df_chi2 * sample_var) / chi2_lower),
    )
    print("Sample Variance =", round(sample_var, 4))
    print("95% Variance CI =", (round(var_ci[0], 4), round(var_ci[1], 4)))

    # Sub-section 2: Stratified Sampling Across Species
    print_sub_section(2, "Practice 2: Stratified Sampling & Intervals by Species")
    if "species" in df.columns:
        for species_name, group in df.groupby("species"):
            strat_sample = group["sepal_length"].sample(15, random_state=42)
            s_mean = strat_sample.mean()
            s_std = strat_sample.std()
            s_t = t.ppf(0.975, df=len(strat_sample) - 1)
            s_moe = s_t * (s_std / np.sqrt(len(strat_sample)))
            print(
                f"{species_name:<12} | Mean: {s_mean:.2f} | 95% CI: ({s_mean - s_moe:.2f}, {s_mean + s_moe:.2f})"
            )

    # Sub-section 3: Visualizing Confidence Intervals for Multiple Samplings
    print_sub_section(3, "Practice 3: Visualizing Confidence Intervals Across 20 Samples")
    pop_mean = float(df["sepal_length"].mean())
    num_trials = 20
    means, lower_bounds, upper_bounds = [], [], []

    for seed in range(num_trials):
        s = df["sepal_length"].sample(30, random_state=seed)
        m = float(s.mean())
        moe = norm.ppf(0.975) * (float(s.std()) / np.sqrt(30))
        means.append(m)
        lower_bounds.append(m - moe)
        upper_bounds.append(m + moe)

    plt.figure(figsize=(10, 5))
    for i in range(num_trials):
        color = "steelblue" if lower_bounds[i] <= pop_mean <= upper_bounds[i] else "crimson"
        plt.plot([i, i], [lower_bounds[i], upper_bounds[i]], color=color, marker="_", markersize=8)
        plt.plot(i, means[i], "o", color=color, markersize=4)

    plt.axhline(pop_mean, color="black", linestyle="--", label=f"True Population Mean ({pop_mean:.2f})")
    plt.title("95% Confidence Intervals Across 20 Random Samples (Iris Sepal Length)")
    plt.xlabel("Sample Trial")
    plt.ylabel("Sepal Length")
    plt.legend()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
