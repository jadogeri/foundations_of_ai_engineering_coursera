from common.utils import print_header, print_toc_entry, print_sub_section
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import pearsonr, spearmanr
from sklearn.datasets import load_iris, fetch_california_housing
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split


def main():
    print_header("Week 4, Day 6: Basics of Correlation and Regression Analysis")

    # =========================================================================
    # SECTION 1: LESSON DEMONSTRATIONS (CORRELATION & SIMPLE LINEAR REGRESSION)
    # =========================================================================
    print_toc_entry(1, "Lesson Demonstrations (Correlation & Linear Regression)")

    # Sub-section 1: Pearson vs. Spearman Correlation
    print_sub_section(1, "Demo 1: Pearson & Spearman Correlation Coefficients")
    x_corr = (1, 2, 3, 4, 5)
    y_corr = (2, 4, 6, 8, 10)

    r_pearson, p_pearson = pearsonr(x_corr, y_corr)
    rho_spearman, p_spearman = spearmanr(x_corr, y_corr)

    print("X =", x_corr)
    print("Y =", y_corr)
    print(f"Pearson Correlation (r)  = {round(float(r_pearson), 4)} (p = {round(float(p_pearson), 4)})")
    print(f"Spearman Correlation (ρ) = {round(float(rho_spearman), 4)} (p = {round(float(p_spearman), 4)})")

    # Sub-section 2: Simple Linear Regression Basics
    print_sub_section(2, "Demo 2: Simple Linear Regression (Slope, Intercept & R-Squared)")
    x_reg = pd.DataFrame({"x": (1, 2, 3, 4, 5)})
    y_reg = pd.Series((2, 4, 5, 8, 10))

    demo_model = LinearRegression()
    demo_model.fit(x_reg, y_reg)

    slope_demo = float(demo_model.coef_[0])
    intercept_demo = float(demo_model.intercept_)
    r2_demo = float(demo_model.score(x_reg, y_reg))

    print("X =", tuple(x_reg["x"]))
    print("Y =", tuple(y_reg))
    print("Slope (B1)     =", round(slope_demo, 4))
    print("Intercept (B0) =", round(intercept_demo, 4))
    print("R-Squared      =", round(r2_demo, 4))

    # =========================================================================
    # SECTION 2: HANDS-ON EXERCISES
    # =========================================================================
    print_toc_entry(2, "Hands-on Exercises")

    # Sub-section 1: Exercise 1 - Calculate & Visualize Feature Correlations
    print_sub_section(1, "Exercise 1: Iris Feature Correlation Matrix & Heatmap")
    iris = load_iris()
    df_iris = pd.DataFrame(
        iris.data,
        columns=("sepal_length", "sepal_width", "petal_length", "petal_width"),
    )
    df_iris["species"] = tuple(iris.target_names[i] for i in iris.target)

    # Drop categorical 'species' column before computing Pearson correlation
    numeric_iris = df_iris.drop(columns="species")
    correlation_matrix = numeric_iris.corr(method="pearson")

    print("Correlation Matrix:")
    print(correlation_matrix.round(4))

    plt.figure(figsize=(7, 5))
    sns.heatmap(correlation_matrix, annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Feature Correlations (Iris Dataset)")
    plt.tight_layout()
    plt.show()

    # Sub-section 2: Exercise 2 - Fit & Visualize Simple Linear Regression Model
    print_sub_section(2, "Exercise 2: Simple Linear Regression on Generated Data")
    np.random.seed(42)
    x_sim = np.random.rand(100, 1) * 10
    y_sim = 3 * x_sim + np.random.randn(100, 1) * 2

    sim_model = LinearRegression()
    sim_model.fit(x_sim, y_sim)

    slope_ex2 = float(sim_model.coef_[0][0])
    intercept_ex2 = float(sim_model.intercept_[0])
    r2_ex2 = float(sim_model.score(x_sim, y_sim))

    print("Slope (B1)     =", round(slope_ex2, 4))
    print("Intercept (B0) =", round(intercept_ex2, 4))
    print("R-Squared      =", round(r2_ex2, 4))

    plt.figure(figsize=(7, 5))
    plt.scatter(x_sim, y_sim, color="blue", alpha=0.7, label="Data")
    plt.plot(x_sim, sim_model.predict(x_sim), color="red", linewidth=2, label="Regression Line")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.title("Linear Regression")
    plt.legend()
    plt.tight_layout()
    plt.show()

    # =========================================================================
    # SECTION 3: ADDITIONAL PRACTICE
    # =========================================================================
    print_toc_entry(3, "Additional Practice")

    # Sub-section 1: Practice 1 - Correlation & Regression on Non-Linear Data
    print_sub_section(1, "Practice 1: Comparing Correlation & Regression on Non-Linear Data")
    x_nonlin = np.linspace(1, 10, 50)
    y_nonlin = np.exp(0.5 * x_nonlin)

    r_nonlin, _ = pearsonr(x_nonlin, y_nonlin)
    rho_nonlin, _ = spearmanr(x_nonlin, y_nonlin)

    nonlin_model = LinearRegression()
    nonlin_model.fit(x_nonlin.reshape(-1, 1), y_nonlin)
    r2_nonlin = float(nonlin_model.score(x_nonlin.reshape(-1, 1), y_nonlin))

    print(f"Pearson (r)  [Linear]    = {round(float(r_nonlin), 4)}")
    print(f"Spearman (ρ) [Monotonic] = {round(float(rho_nonlin), 4)} (captures monotonic curve better)")
    print(f"Linear Regression R^2    = {round(r2_nonlin, 4)}")

    # Sub-section 2: Practice 2 - Multiple Linear Regression on Housing Dataset
    print_sub_section(2, "Practice 2: Multiple Linear Regression (California Housing Dataset)")
    housing = fetch_california_housing()
    df_housing = pd.DataFrame(housing.data, columns=housing.feature_names)
    target_price = pd.Series(housing.target, name="MedHouseVal")

    # Use top 4 intuitive features for multiple linear regression
    selected_features = ("MedInc", "HouseAge", "AveRooms", "AveBedrms")
    x_train, x_test, y_train, y_test = train_test_split(
        df_housing.loc[:, selected_features],
        target_price,
        test_size=0.2,
        random_state=42,
    )

    multi_model = LinearRegression()
    multi_model.fit(x_train, y_train)

    print("Intercept (B0) =", round(float(multi_model.intercept_), 4))
    for feature_name, coef_val in zip(selected_features, multi_model.coef_):
        print(f"Slope for {feature_name:<10} = {round(float(coef_val), 4)}")
    print("Test R-Squared =", round(float(multi_model.score(x_test, y_test)), 4))


if __name__ == "__main__":
    main()
