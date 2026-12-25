# Optimization



import time
from functools import wraps



def Timer(func):
    @wraps(func)
    def Wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()

        execution_time = end - start
        print(f'Task time "{func.__name__}": {execution_time:.9f} seconds')
        return result
    return Wrapper



class SUM:
    def __init__(self):
        print('SUM')

        sum = 1_000_000_000
        print(f'Sum: {self.Sum(sum)}')
        print(f'Optimized Sum: {self.Optimized_Sum(sum)}')

    @Timer
    def Sum(self, n: int) -> int:
        result = 0
        for i in range(n):
            result += i
        return result

    @Timer
    def Optimized_Sum(self, n: int) -> int:
        return (n * (n - 1)) // 2

class AGE:
    def __init__(self):
        print('\nAGE')

        age = 16
        print(f'Age: {self.Age(age)}')
        print(f'Optimized Age: {self.Optimized_Age(age)}')

    @Timer
    def Age(self, age: int) -> bool:
        if age >= 18:
            return True
        else:
            return False

    @Timer
    def Optimized_Age(self, age: int) -> bool:
        return age >= 18

class LIST:
    def __init__(self):
        print('\nLIST')

        count = 1000
        print(f'List: {self.List(count)}')
        print(f'Optimized List: {self.Optimized_List(count)}')

    @Timer
    def List(self, count):
        result = []
        for x in range(count):
            result.append(x)
        return result

    @Timer
    def Optimized_List(self, count):
        return [x for x in range(count)]

# class UNPACK:
#     def __init__(self):
#         lists = [1, 2, [3, 4], [[5, 6, [7, 8]], 9]]
#         print(f'Lists: {self.Lists(lists)}')
#         print(f'Optimized_Lists: {self.Optimized_Lists(lists)}')
#
#         sets = [{1, 2}, {2, 3, 4}, {3, 4, 5, 6}, {5, 7}]
#         print(f'Sets: {self.Sets(sets)}')
#         print(f'Optimized_Sets: {self.Optimized_Sets(sets)}')
#
#         dicts = [{'a': 1}, {'b': 2}, {'c': 3}, {'d': 4}, {'e': 5}]
#         print(f'Dicts: {self.Dicts(dicts)}')
#         print(f'Optimized_Dicts: {self.Optimized_Dicts(dicts)}')
#
#     @Timer
#     def Lists(self, lists: list[...]) -> list[int]:
#         return [x for l in lists for x in l]
#
#     @Timer
#     def Optimized_Lists(self, lists: list[...]) -> list[int]:
#         return [*l for l in lists]
#
#     @Timer
#     def Sets(self, sets: list[int]) -> set[int]:
#         return [x for s in sets for x in s]
#
#     @Timer
#     def Optimized_Sets(self, sets: list[int]) -> set[int]:
#         return [*s for s in sets]
#
#     @Timer
#     def Dicts(self, dicts: list[int]) -> dict[str, int]:
#         return {k: v for d in dicts for k, v in d.items()}
#
#     @Timer
#     def Optimized_Dicts(self, dicts: list[int]) -> dict[str, int]:
#         return {**d for d in dicts}



SUM()
AGE()
LIST()
# UNPACK() # in python 3.15 !
