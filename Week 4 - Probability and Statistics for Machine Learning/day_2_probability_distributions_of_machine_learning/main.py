from common.utils import print_header, print_toc_entry, print_sub_section
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import norm, binom, poisson, uniform, skew, kurtosis, truncnorm
from sklearn.datasets import load_iris


def main():
    print_header("Week 4, Day 2: Probability Distributions in Machine Learning")

    # =========================================================================
    # SECTION 1: COMMON PROBABILITY DISTRIBUTIONS (PDF & PMF EXAMPLES)
    # =========================================================================
    print_toc_entry(1, "Common Probability Distributions")

    # Sub-section 1: Gaussian (Normal) Distribution
    print_sub_section(1, "Gaussian (Normal) Distribution")
    x_norm = np.linspace(-4, 4, 100)
    pdf_norm = norm.pdf(x_norm, loc=0, scale=1)
    print("Gaussian (mu=0, sigma=1) peak PDF at x=0:", round(float(norm.pdf(0, loc=0, scale=1)), 4))

    # Sub-section 2: Binomial Distribution
    print_sub_section(2, "Binomial Distribution")
    n, p = 10, 0.5
    x_binom = np.arange(0, n + 1)
    pmf_binom = binom.pmf(x_binom, n, p)
    print(f"Binomial (n={n}, p={p}) PMF at k=5:", round(float(binom.pmf(5, n, p)), 4))

    # Sub-section 3: Poisson Distribution
    print_sub_section(3, "Poisson Distribution")
    lam = 3
    x_poisson = np.arange(0, 10)
    pmf_poisson = poisson.pmf(x_poisson, lam)
    print(f"Poisson (lambda={lam}) PMF at k=3:", round(float(poisson.pmf(3, lam)), 4))

    # Sub-section 4: Uniform Distribution
    print_sub_section(4, "Uniform Distribution")
    a, b = 0, 10
    x_unif = np.linspace(a, b, 100)
    pdf_unif = uniform.pdf(x_unif, loc=a, scale=b - a)
    print(f"Uniform (a={a}, b={b}) constant PDF:", round(float(pdf_unif[0]), 4))

    # =========================================================================
    # SECTION 2: HANDS-ON EXERCISES
    # =========================================================================
    print_toc_entry(2, "Hands-on Exercises")

    # Sub-section 1: Exercise 1 - Plot and Explore Various Distributions
    print_sub_section(1, "Exercise 1: Plotting Probability Distributions")
    np.random.seed(42)

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # Left subplot: Combined Overlay (Matches Instructor's Combined Plot)
    axes[0].plot(x_norm, pdf_norm, label="Gaussian (mu=0, sigma=1)")
    axes[0].bar(x_binom, pmf_binom, alpha=0.7, label="Binomial (n=10, p=0.5)")
    axes[0].bar(x_poisson, pmf_poisson, alpha=0.7, label="Poisson (lambda=3)")

    # Uniform random sample histogram with KDE (from Instructor's Exercise 1)
    unif_samples = np.random.uniform(low=0, high=10, size=1000)
    sns.histplot(
        unif_samples,
        kde=True,
        stat="density",
        label="Uniform (0 to 10)",
        color="red",
        alpha=0.3,
        ax=axes[0],
    )
    axes[0].set_title("Probability Distributions Overlay")
    axes[0].set_xlabel("Value")
    axes[0].set_ylabel("Density / Probability")
    axes[0].legend()

    # Sub-section 2: Exercise 2 - Analyze Dataset Distribution (Iris Sepal Length)
    print_sub_section(2, "Exercise 2: Skewness & Kurtosis of Iris Dataset")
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

    feature = df["sepal_length"]

    feature_skew = skew(feature)
    feature_kurt = kurtosis(feature)

    print("Feature Analyzed: sepal_length")
    print("Skewness:", round(float(feature_skew), 4))
    print("Kurtosis:", round(float(feature_kurt), 4))

    # Right subplot: Histogram + KDE of Sepal Length
    sns.histplot(feature, kde=True, ax=axes[1], color="teal")
    axes[1].set_title(
        f"Distribution of Sepal Length\n(Skew: {feature_skew:.2f}, Kurtosis: {feature_kurt:.2f})"
    )
    axes[1].set_xlabel("Sepal Length")
    axes[1].set_ylabel("Count")

    plt.tight_layout()
    plt.show()

    # =========================================================================
    # SECTION 3: ADDITIONAL PRACTICE
    # =========================================================================
    print_toc_entry(3, "Additional Practice")

    # Sub-section 1: Compare Skewness & Kurtosis Across All Iris Features
    print_sub_section(1, "Practice 1: Comparing Skewness & Kurtosis Across Iris Features")
    numeric_cols = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
    for col in numeric_cols:
        s = skew(df[col])
        k = kurtosis(df[col])
        print(f"{col:<15} | Skewness: {s:>7.4f} | Kurtosis: {k:>7.4f}")

    # Sub-section 2: Custom Distribution Simulation (Truncated Normal)
    print_sub_section(2, "Practice 2: Simulating Truncated Normal Random Variables")
    lower, upper = -2, 2
    mu, sigma = 0, 1
    a_trunc, b_trunc = (lower - mu) / sigma, (upper - mu) / sigma
    trunc_samples = truncnorm.rvs(a_trunc, b_trunc, loc=mu, scale=sigma, size=1000)

    print("Truncated Normal [-2, 2] Sample Mean:", round(float(np.mean(trunc_samples)), 4))
    print("Truncated Normal [-2, 2] Sample Min :", round(float(np.min(trunc_samples)), 4))
    print("Truncated Normal [-2, 2] Sample Max :", round(float(np.max(trunc_samples)), 4))


if __name__ == "__main__":
    main()
