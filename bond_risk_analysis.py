import numpy as np
import matplotlib.pyplot as plt

def bond_price(face, coupon_rate, maturity, yield_rate):

    coupon = face *coupon_rate
    price = 0
    for t in range(1, maturity +1):
        price += coupon/(1+ yield_rate) ** t
    price += face / (1 + yield_rate) ** maturity
    return price

def macaulay_duration(face, coupon_rate, maturity, yield_rate):
    coupon = face * coupon_rate
    price = bond_price(face, coupon_rate, maturity, yield_rate)

    weighted_sum = 0
    for t in range(1, maturity +1):
        cash_flow = coupon
        if t ==maturity:
            cash_flow += face
        pv = cash_flow / (1 + yield_rate) ** t
        weighted_sum += t* pv
    duration = weighted_sum / price

    return duration

def modified_duration(face, coupon_rate, maturity, yield_rate):
    mac_dur = macaulay_duration(face, coupon_rate, maturity, yield_rate)
    return mac_dur / (1+ yield_rate)

def  convexity(face, coupon_rate, maturity, yield_rate):
    coupon = face *coupon_rate
    price = bond_price(face, coupon_rate, maturity, yield_rate)

    weighted_sum = 0
    for t in range(1, maturity +1):
        cash_flow = coupon
        if t ==maturity:
            cash_flow += face
        pv = cash_flow / (1 +yield_rate) ** t
        weighted_sum += t*(t+1)* pv
    return weighted_sum / (price * (1+yield_rate)**2)

def portfolio_value(portfolio, yield_rate):
    total_value = 0

    for bond in portfolio:
        total_value += bond_price(
            bond["face"],
            bond["coupon_rate"],
            bond["maturity"],
            yield_rate
        )
    return total_value

def portfolio_duration(portfolio, yield_rate):

    total_value = portfolio_value(portfolio, yield_rate)
    weighted_duration = 0

    for bond in portfolio:
        price = bond_price(
            bond["face"],
            bond["coupon_rate"],
            bond["maturity"],
            yield_rate
        )

    duration = macaulay_duration(
        bond["face"],
        bond["coupon_rate"],
        bond["maturity"],
        yield_rate
    )
    weight = price / total_value

    weighted_duration += weight*duration
    return weighted_duration

def get_rate(t, yield_curve):
    if t in yield_curve:
        return yield_curve[t]

    larger_maturities = [k for k in yield_curve.keys() if k>t]

    if larger_maturities:
        return yield_curve[min(larger_maturities)]
    return yield_curve[max(yield_curve.keys())]
def bond_price_curve(face, coupon_rate, maturity, yield_curve):

    coupon = face * coupon_rate
    price = 0

    for t in range(1, maturity + 1):
        r = get_rate(t, yield_curve)

        price += coupon / (1 + r) ** t

    r = get_rate(maturity, yield_curve)
    price += face /(1+r) ** maturity
    return price

face = 1000
coupon_rate = 0.05
maturity = 10
yield_rate = 0.05

yield_curve = {
    1: 0.03,
    2:0.032,
    3: 0.034,
    5:0.037,
    10: 0.04,
    20: 0.045
}

portfolio = [
    {"face": 1000, "coupon_rate": 0.04, "maturity": 5},
    {"face": 1000, "coupon_rate": 0.05, "maturity": 10},
    {"face": 1000, "coupon_rate": 0.06, "maturity": 20},
]


price = bond_price(face, coupon_rate, maturity, yield_rate)

print("Bond Price:", price)

curve_price = bond_price_curve(face, coupon_rate, maturity, yield_curve)
print("Bond Price Using Yield Curve:", curve_price)

duration = macaulay_duration(face, coupon_rate, maturity, yield_rate)
print("Duration:", duration)

portfolio_dur = portfolio_duration(portfolio, yield_rate)
print("Portfolio Duration", portfolio_dur)

rate_shocks = np.linspace(-0.03,0.03,50)

prices = []

for shock in rate_shocks:
    new_rate = yield_rate + shock
    price = bond_price(face, coupon_rate, maturity, new_rate)
    prices.append(price)

rates = yield_rate + rate_shocks

mod_duration = modified_duration(face, coupon_rate, maturity, yield_rate)
base_price = bond_price(face, coupon_rate, maturity, yield_rate)

approx_prices = []

for shock in rate_shocks:
    approx_price = base_price *(1 - mod_duration * shock)
    approx_prices.append(approx_price)

bond_convexity = convexity(face, coupon_rate, maturity, yield_rate)
convexity_prices = []

for shock in rate_shocks:
    convexity_price = base_price* (
        1 - mod_duration * shock + 0.5 * bond_convexity * shock ** 2
    )
    convexity_prices.append(convexity_price)

portfolio_values = []

for shock in rate_shocks:
    shocked_rate = yield_rate + shock
    value = portfolio_value(portfolio, shocked_rate)
    portfolio_values.append(value)

portfolio_durations = []
for shock in rate_shocks:
    shocked_rate = yield_rate + shock
    dur = portfolio_duration(portfolio, shocked_rate)
    portfolio_durations.append(dur)

plt.figure()
plt.plot(rates, prices, label= "Actual Bond Price")
plt.plot(rates, approx_prices, label = "Duration Approximation")
plt.plot(rates, convexity_prices, label = "Duration + Convexity Approximation")

plt.xlabel("Interest Rate")
plt.ylabel("Bond Price")
plt.title("Bond Price vs Interest Rate")
plt.legend()



plt.figure()

plt.plot(rates, portfolio_values, label = "Portfolio Value")
plt.xlabel("Interest Rate")
plt.ylabel("Portfolio Value")
plt.title("Bond Portfolio Value Sensitivity to Interest Rates")

plt.figure()

plt.plot(rates, portfolio_durations, label = "Portfolio DUration")

plt.xlabel("Interest Rate")
plt.ylabel("Portfolio Duration")
plt.title("Portfolio Duration Sensitivity to Interest Rates")

plt.legend()


plt.show()

