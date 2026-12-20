"""
Real-world use:
Monotonic Stack → Price/stock monitoring.

Used when we need to find the next larger value for
each item while processing values from left to right.
"""

def next_greater_prices(prices):
    stack = []
    result = [-1] * len(prices)

    for i, price in enumerate(prices):
        while stack and price > prices[stack[-1]]:
            previous = stack.pop()
            result[previous] = price

        stack.append(i)

    return result


prices = [100, 120, 90, 95, 110]

print(next_greater_prices(prices))