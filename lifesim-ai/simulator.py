import numpy as np

def simulate_growth(salary, expenses, years=10, growth_rate=0.08, salary_growth=0.07, inflation=0.05):
    results = []
    total = 0
    current_salary = salary
    current_expenses = expenses

    for i in range(years):
        savings = current_salary - current_expenses
        
        total += savings * 12
        total *= (1 + growth_rate)

        results.append(total)

        # update yearly
        current_salary *= (1 + salary_growth)
        current_expenses *= (1 + inflation)

    return results


def monte_carlo_simulation(salary, expenses, years=10, simulations=100):
    all_results = []

    for _ in range(simulations):
        growth_rate = np.random.uniform(0.06, 0.12)
        salary_growth = np.random.uniform(0.05, 0.10)

        result = simulate_growth(
            salary,
            expenses,
            years,
            growth_rate,
            salary_growth
        )

        all_results.append(result[-1])

    return {
        "best": int(max(all_results)),
        "worst": int(min(all_results)),
        "average": int(sum(all_results) / len(all_results))
    }