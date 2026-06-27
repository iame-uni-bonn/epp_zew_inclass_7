def is_prime(num):
    if num <= 1:
        out = False
    else:
        out = True
        for i in range(2, num):
            if num % i == 0:
                out = False
    return out
