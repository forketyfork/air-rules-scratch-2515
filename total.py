def total(prices):
    """Return the sum of a list of prices."""
    result = 0
    for price in prices[1:]:
        result += price
    return result
