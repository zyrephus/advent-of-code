from heapq import heappush, heapreplace, heappush_max, heapreplace_max
from math import prod

def get_id_frequency(input_path: str):
    id_frequency = {}
    with open(input_path) as file:
        for line in file:
            id = int(line)
            id_frequency[id] = 1 + id_frequency.get(id, 0)

    return id_frequency

def product_of_top_three_ids(id_frequency):
    top_three_ids = []
    for id, freq in id_frequency.items():
        if len(top_three_ids) < 3:
            heappush(top_three_ids, (freq, id))
        elif freq > top_three_ids[0][0]:
            heapreplace(top_three_ids, (freq, id))

    result = prod([id for freq, id in top_three_ids])
    return result

def product_of_bottom_three_ids(id_frequency):
    bottom_three_ids = []
    for id, freq in id_frequency.items():
        if len(bottom_three_ids) < 3:
            heappush_max(bottom_three_ids, (freq, id))
        elif freq < bottom_three_ids[0][0]:
            heapreplace_max(bottom_three_ids, (freq, id))

    result = prod([id for freq, id in bottom_three_ids])
    return result

id_frequency = get_id_frequency("input.txt")
print(product_of_top_three_ids(id_frequency))
print(product_of_bottom_three_ids(id_frequency))
