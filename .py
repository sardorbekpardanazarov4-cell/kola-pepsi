def sum_odd_and_even(nums):
    even_sum = 0   # juftlar yig'indisi
    odd_sum = 0    # toqlar yig'indisi

    for n in nums:
        if n % 2 == 0:     # juft
            even_sum += n
        else:              # toq
            odd_sum += n

    return [even_sum, odd_sum]
