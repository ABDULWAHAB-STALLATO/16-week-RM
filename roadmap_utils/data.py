"""Educational simulations; these records do not represent real people."""
import numpy as np
import pandas as pd


def house_data(n=400):
    if n < 10:
        raise ValueError("Use at least 10 houses.")
    rng = np.random.default_rng(42)
    x = pd.DataFrame({"area_m2": rng.uniform(40, 240, n),
                      "bedrooms": rng.integers(1, 6, n),
                      "age_years": rng.uniform(0, 60, n)})
    # Arbitrary currency units: this is not a property valuation tool.
    y = 30000 + 1900*x.area_m2 + 12000*x.bedrooms - 1100*x.age_years
    return x, pd.Series(y + rng.normal(0, 18000, n), name="price")


def titanic_style(n=700):
    """Synthetic Titanic-style schema, NOT historical passenger data."""
    rng = np.random.default_rng(42)
    df = pd.DataFrame({"age": rng.uniform(1, 80, n),
                       "fare": rng.lognormal(3.2, .8, n),
                       "pclass": rng.choice([1, 2, 3], n),
                       "sex": rng.choice(["female", "male"], n),
                       "embarked": rng.choice(["C", "Q", "S"], n)})
    logit = 1.2 - .025*df.age - .65*(df.pclass-1) + 1.6*(df.sex == "female")
    df["survived"] = rng.binomial(1, 1/(1+np.exp(-logit)))
    df.loc[rng.choice(n, n//12, replace=False), "age"] = np.nan
    df.loc[rng.choice(n, n//20, replace=False), "embarked"] = np.nan
    return df


def bank_data(n=650):
    rng = np.random.default_rng(42)
    x = pd.DataFrame({"age": rng.integers(18, 80, n),
                      "balance": rng.normal(5000, 3500, n),
                      "contacts": rng.integers(1, 10, n),
                      "tenure_years": rng.uniform(0, 20, n)})
    logit = -.7 + .00016*x.balance - .22*x.contacts + .045*x.tenure_years
    return x, pd.Series(rng.binomial(1, 1/(1+np.exp(-logit))), name="subscribed")


def churn_data(n=800):
    rng = np.random.default_rng(42)
    x = pd.DataFrame({"tenure_months": rng.integers(1, 73, n),
                      "monthly_charge": rng.uniform(20, 130, n),
                      "support_calls": rng.poisson(2, n),
                      "month_to_month": rng.integers(0, 2, n)})
    logit = -1.5 - .035*x.tenure_months + .015*x.monthly_charge
    logit += .4*x.support_calls + .8*x.month_to_month
    return x, pd.Series(rng.binomial(1, 1/(1+np.exp(-logit))), name="churned")
