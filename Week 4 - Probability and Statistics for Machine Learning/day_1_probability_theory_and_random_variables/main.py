from common.utils import print_header, print_toc_entry, print_sub_section
from itertools import product
import numpy as np
from scipy.stats import uniform, norm, binom
import matplotlib.pyplot as plt


def main():
    print_header("Week 4, Day 1: Probability Theory and Random Variables")

    # =========================================================================
    # SECTION 1: BASIC PROBABILITY CONCEPTS (SAMPLE SPACE & EVENTS)
    # =========================================================================
    print_toc_entry(1, "Basic Probability Concepts")

    # Sub-section 1: Sample Space and Even Numbers
    print_sub_section(1, "Sample Space & Events (Die Roll)")
    sample_space = list(range(1, 7))
    even_numbers = [2, 4, 6]
    odd_numbers = [1, 3, 5]

    p_even = len(even_numbers) / len(sample_space)
    print("Sample Space S =", sample_space)
    print("Even Numbers Event =", even_numbers)
    print("Odd Numbers Event =", odd_numbers)
    print("P(Even) =", p_even)

    # Sub-section 2: Conditional Probability & Independence
    print_sub_section(2, "Conditional Probability & Independence")
    # Example: Rolling > 3 given that the roll is even
    greater_than_3_and_even = [x for x in even_numbers if x > 3]
    p_gt3_given_even = len(greater_than_3_and_even) / len(even_numbers)
    print("P(Roll > 3 | Even) =", p_gt3_given_even)

    # Independence Example: Two separate coin tosses using itertools.product
    coin = ["H", "T"]
    two_tosses = list(product(coin, repeat=2))
    p_head_1 = 0.5
    p_head_2 = 0.5
    p_both_heads = len([t for t in two_tosses if t == ("H", "H")]) / len(two_tosses)
    print("Two Coin Tosses Sample Space =", two_tosses)
    print(f"P(H1) * P(H2) = {p_head_1 * p_head_2} == P(H1 and H2) = {p_both_heads}")

    # =========================================================================
    # SECTION 2: RANDOM VARIABLES, EXPECTATION, VARIANCE & STD DEV
    # =========================================================================
    print_toc_entry(2, "Random Variables & Statistical Properties")

    # Sub-section 1: Discrete Random Variable (Die Roll)
    print_sub_section(1, "Expectation, Variance, and Standard Deviation")
    outcomes = np.array([1, 2, 3, 4, 5, 6])
    probabilities = np.array([1 / 6] * 6)

    expectation = np.sum(outcomes * probabilities)
    variance = np.sum(((outcomes - expectation) ** 2) * probabilities)
    std_dev = np.sqrt(variance)

    print("Outcomes =", outcomes)
    print("Probabilities =", np.round(probabilities, 4))
    print("Expectation (Mean) =", expectation)
    print("Variance =", round(variance, 4))
    print("Standard Deviation =", round(std_dev, 4))

    # =========================================================================
    # SECTION 3: HANDS-ON EXERCISES
    # =========================================================================
    print_toc_entry(3, "Hands-on Exercises")

    # Sub-section 1: Exercise 1 - Simulate 10,000 Dice Rolls
    print_sub_section(1, "Exercise 1: Simulating 10,000 Dice Rolls")
    np.random.seed(42)  # Included for reproducibility
    rolls = np.random.randint(1, 7, size=10000)

    sim_p_even = np.sum(rolls % 2 == 0) / len(rolls)
    sim_p_greater_than_4 = np.sum(rolls > 4) / len(rolls)

    print("Simulated P(Even) =", sim_p_even)
    print("Simulated P(Greater than 4) =", sim_p_greater_than_4)

    # Sub-section 2: Exercise 2 - Discrete vs. Continuous Random Variables
    print_sub_section(2, "Exercise 2: Discrete PMF & Continuous Uniform PDF")
    print("Generating plots for Discrete PMF (Die Roll) and Continuous PDF (Uniform 0 to 1)...")

    fig, axes = plt.subplots(1, 2, figsize=(12, 4))

    # Discrete PMF Bar Diagram
    axes[0].bar(outcomes, probabilities, color="blue", alpha=0.7)
    axes[0].set_title("PMF of a Dice Roll")
    axes[0].set_xlabel("Outcomes")
    axes[0].set_ylabel("Probability")

    # Continuous Uniform PDF Line Plot
    x = np.linspace(0, 1, 100)
    pdf = uniform.pdf(x, loc=0, scale=1)
    axes[1].plot(x, pdf, color="red")
    axes[1].set_title("PDF of Uniform (0 to 1)")
    axes[1].set_xlabel("x")
    axes[1].set_ylabel("f(x)")

    plt.tight_layout()
    plt.show()

    # =========================================================================
    # SECTION 4: ADDITIONAL PRACTICE
    # =========================================================================
    print_toc_entry(4, "Additional Practice")

    # Sub-section 1: Simulate Flipping a Coin 10,000 Times
    print_sub_section(1, "Practice 1: Simulating 10,000 Coin Flips")
    # 0 = Tails, 1 = Heads
    flips = np.random.randint(0, 2, size=10000)
    p_heads = np.sum(flips == 1) / len(flips)
    p_tails = np.sum(flips == 0) / len(flips)
    print("Simulated P(Heads) =", p_heads)
    print("Simulated P(Tails) =", p_tails)

    # Sub-section 2: Weighted Die Expectation and Variance
    print_sub_section(2, "Practice 2: Weighted Die Statistics")
    biased_probs = np.array([0.1, 0.1, 0.1, 0.1, 0.2, 0.4])
    weighted_exp = np.sum(outcomes * biased_probs)
    weighted_var = np.sum(((outcomes - weighted_exp) ** 2) * biased_probs)
    print("Biased Probabilities =", biased_probs)
    print("Weighted Die Expectation =", round(weighted_exp, 4))
    print("Weighted Die Variance =", round(weighted_var, 4))

    # Sub-section 3: Exploring Normal & Binomial Distributions
    print_sub_section(3, "Practice 3: Normal & Binomial Distributions")
    # Normal distribution (mean=0, std=1) at x=0
    norm_pdf_0 = norm.pdf(0, loc=0, scale=1)
    # Binomial distribution (n=10 trials, p=0.5 probability) for k=5 successes
    binom_pmf_5 = binom.pmf(5, n=10, p=0.5)
    print("Standard Normal PDF at x=0:", round(norm_pdf_0, 4))
    print("Binomial PMF (n=10, p=0.5) at k=5:", round(binom_pmf_5, 4))


if __name__ == "__main__":
    main()
