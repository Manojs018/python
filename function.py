def net_sal(basic, allowance, deduction):
    net = basic + allowance - deduction
    return net

n = net_sal(6000,8000,2000)

print(n)