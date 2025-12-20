# Find all the subsets of N=1,2,...9


# My Algorithmic way
"""
def create_subset_size(size):
    result=set()
    last_number=int("9"*size)
    for x in range(last_number,0,-1):
        subset={int(d) for d in str(x)}
        if len(subset)==size and 0 not in subset:
            result.add(frozenset(subset))
    return result
print(sorted(create_subset_size(2)))
print(len(create_subset_size(2)))
"""

import itertools

def all_subsets(iterable):
    s = list(iterable)
    return {
        frozenset(c)
        for r in range(len(s) + 1)
        for c in itertools.combinations(s, r)
    }

subsets = all_subsets(range(1, 10))
print(subsets)


