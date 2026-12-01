def balance_after(principal, rate, years):
    if years == 0:
        return principal
    previous = balance_after(principal, rate, years - 1)
    return previous + previous * rate // 100


def history(principal, rate, years):
    if years == 0:
        return [principal]
    lst = history(principal, rate, years - 1)
    previous = lst[-1]
    lst.append(previous + previous * rate // 100)
    return lst


print("Gửi 10.000.000đ, lãi 6%/năm, sau 1 năm:", balance_after(10000000, 6, 1))
print("Gửi 10.000.000đ, lãi 6%/năm, sau 3 năm:", balance_after(10000000, 6, 3))
print("Lịch sử 3 năm:", history(10000000, 6, 3))
print("Rút ngay trong năm đầu (0 năm):", balance_after(10000000, 6, 0))
