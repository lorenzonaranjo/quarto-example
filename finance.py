"""Formulas shared by every page of the site."""


def fv(c, r, n):
    """Future value of c after n periods at the rate r per period."""
    return c * (1 + r) ** n


def pv(c, r, n):
    """Present value of c received in n periods at the rate r per period."""
    return c / (1 + r) ** n


def annuity_pv(c, r, n):
    """Present value of n payments of c, the first one period from today."""
    return c * (1 - (1 + r) ** -n) / r


def annuity_payment(p, r, n):
    """Payment that repays a loan of p in n equal payments."""
    return p * r / (1 - (1 + r) ** -n)


def money(x):
    """A number with commas and two decimals, for use in a sentence."""
    return f"{x:,.2f}"
