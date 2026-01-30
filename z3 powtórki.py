# Kacper Latkowski index 10173
def WskażPowtórki(liczby):

    n = len(liczby)
    if n < 6:
        return (-1, -1)

    first_index_for_sum = {}

    for i in range(0, n - 2):
        s = liczby[i] + liczby[i + 1] + liczby[i + 2]

        if s in first_index_for_sum:
            return (first_index_for_sum[s], i)

        first_index_for_sum[s] = i

    return (-1, -1)


# ===== WYWOŁANIE =====

print(WskażPowtórki([1, 2, 3, 4, 5, 6]))
print(WskażPowtórki([1, 2, 3, 3, 2, 1]))
print(WskażPowtórki([5, 0, 1, 2, 2, 2, 10]))