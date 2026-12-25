# Guide



# ASCII
R = '\033[0m'
T1 = '\033[1;4;92m'
T2 = '\033[32m'
NAME = '\033[35m'
NN = f'\033[37m'
VALUE = '\033[34m'
TYPE = '\033[36m'



def Typing():
    '''Typing'''
    print(f'{T1}TYPES{R}')

    types = {
        'Integer': 1000,
        'Negative integer': -1000,
        'Float': 1234.5678,
        'Complex number': 2 + 4j,
        'String': 'Acknowledgment',
        'F-string': f'This is "Acknowledgment"',
        'Raw string': r'C:\Windows\Boot',
        'Raw F-string': fr'C:\Users\Desktop',
        'Boolean': True,
        'NoneType': None,
        'List': ['1', '2', '3'],
        'Tuple': (223, 83, 109),
        'Set': {10, 20, 30},
        'Frozenset': frozenset({10, 20, 30}),
        'Dictionary': {'100': 100, '200': 200, '300': 300},
        'Bytes': b'Python',
        'Bytearray': bytearray(b'Python'),
        'Range': range(1, 5)
    }
    for label, value in types.items():
        print(f'{NAME}{label:<18}{R} | {NN}Value:{R} {VALUE}{value!r:<36}{R} | {NN}Type:{R} {TYPE}{type(value).__name__}{R}')

def Operators():
    '''Operators'''
    print(f'\n\n\n{T1}OPERATORS{R}')

    arithmetic = {
        'Addition (+)': 5 + 2,
        'Subtraction (-)': 5 - 2,
        'Multiplication (*)': 5 * 2,
        'Division (/)': 5 / 2,
        'Integer division (//)': 5 // 2,
        'Remainder (%)': 5 % 2,
        'Power (**)': 5 ** 2,
        'Absolute': abs(-5),
        'Rounding': round(1.23456, 2),
        'Minimum': min(1, 2, 3),
        'Maximum': max(1, 2, 3),
        'Sum': sum([1, 2, 3]),
        'Modular power': pow(3, 2, 1)
    }
    print(f'{T2}ARITHMETIC{R}')
    for label, value in arithmetic.items():
        print(f'{NAME}{label:<21}{R} | {NN}Value:{R} {VALUE}{value}{R}')

    logical = {
        'And': True and True,
        'Or': True or False,
        'Not': not False
    }
    print(f'\n{T2}LOGICAL{R}')
    for label, value in logical.items():
        print(f'{NAME}{label:<21}{R} | {NN}Value:{R} {VALUE}{value}{R}')

    comparison = {
        'Equal (==)': 5 == 5,
        'Not equal (!=)': 5 != 2,
        'Greater than (>)': 5 > 2,
        'Less than (<)': 2 < 5,
        'Greater or equal (>=)': 5 >= 5,
        'Less or equal (<=)': 2 <= 5
    }
    print(f'\n{T2}COMPARISON{R}')
    for label, value in comparison.items():
        print(f'{NAME}{label:<21}{R} | {NN}Value:{R} {VALUE}{value}{R}')

    membership_identity = {
        'In': 'a' in 'abcdefg',
        'Not in': 'h' not in 'abcdefg',
        'Is': None is None,
        'Is not': 'W' is not 'w'
    }
    print(f'\n{T2}MEMBERSHIP IDENTITY{R}')
    for label, value in membership_identity.items():
        print(f'{NAME}{label:<21}{R} | {NN}Value:{R} {VALUE}{value}{R}')

    bitwise = {
        'Bitwise and (&)': 5 & 2,
        'Bitwise or (|)': 5 | 2,
        'Bitwise xor (^)': 5 ^ 2,
        'Bitwise not (~)': ~5,
        'Left shift (<<)': 5 << 2,
        'Right shift (>>)': 5 >> 2
    }
    print(f'\n{T2}BITWISE{R}')
    for label, value in bitwise.items():
        print(f'{NAME}{label:<21}{R} | {NN}Value:{R} {VALUE}{value}{R}')

def Strings():
    '''Strings'''
    print(f'\n\n\n{T1}STRINGS{R}')

    word = 'ACknOWleDGmeNT 12345 😀'
    amount = 123456789.123456789
    color = 128

    formatting = {
        'Center align': word.center(30, '-'),
        'Left align': word.ljust(30, '-'),
        'Right align': word.rjust(30, '-'),
        'Zero fill': word.zfill(30)
    }
    print(f'{T2}FORMATTING{R}')
    for label, value in formatting.items():
        print(f'{NAME}{label:<23}{R} | {NN}Value:{R} {VALUE}{value}{R}')

    f_strings = {
        'Center align': f'{word:-^30}',
        'Left align': f'{word:-<30}',
        'Right align': f'{word:->30}',
        'Zero fill': f'{word:0>30}',
        'Percent': f'{amount:.3%}',
        'Thousand separator': f'{amount:_}',
        'Explicit plus sign': f'{amount:+}',
        'Repr (!r)': f'{word!r}',
        'Ascii (!a)': f'{word!a}',
        'Hex (#x)': f'{color:#x}',
        'Hex (#X)': f'{color:#X}',
        'Binary (#b)': f'{color:#b}'
    }
    print(f'\n{T2}F-STRINGS{R}')
    for label, value in f_strings.items():
        print(f'{NAME}{label:<23}{R} | {NN}Value:{R} {VALUE}{value}{R}')

    indexing = {
        'First character': word[0],
        'Last character': word[-1],
        'Slice [start:stop:step]': word[2:5:2],
        'Reversed string': word[::-1],
        'Length': len(word)
    }
    print(f'\n{T2}INDEXING{R}')
    for label, value in indexing.items():
        print(f'{NAME}{label:<23}{R} | {NN}Value:{R} {VALUE}{value}{R}')

    case_methods = {
        'Uppercase': word.upper(),
        'Lowercase': word.lower(),
        'Capitalize': word.capitalize(),
        'Title': word.title(),
        'Swapcase': word.swapcase()
    }
    print(f'\n{T2}CASE METHODS{R}')
    for label, value in case_methods.items():
        print(f'{NAME}{label:<23}{R} | {NN}Value:{R} {VALUE}{value}{R}')

    modification = {
        'Replace': word.replace('OW', '__'),
        'Split by delimiter': word.split('e'),
        'Join iterable': word.join(['--']),
        'Count occurrences': word.count('e'),
        'Find index': word.find('Wl'),
        'Index (strict)': word.index('Wl'),
        'Strip whitespaces': word.strip(),
        'Left strip': word.lstrip(),
        'Right strip': word.rstrip()
    }
    print(f'\n{T2}MODIFICATION{R}')
    for label, value in modification.items():
        print(f'{NAME}{label:<23}{R} | {NN}Value:{R} {VALUE}{value}{R}')

    checks = {
        'Startswith': word.startswith('ACk'),
        'Endswith': word.endswith('😀'),
        'Is alphabetic': word.isalpha(),
        'Is digit': word.isdigit(),
        'Is alphanumeric': word.isalnum(),
        'Is lower': word.islower(),
        'Is upper': word.isupper(),
        'Is space': word.isspace()
    }
    print(f'\n{T2}CHECKS{R}')
    for label, value in checks.items():
        print(f'{NAME}{label:<23}{R} | {NN}Value:{R} {VALUE}{value}{R}')





def _():
    fruits = ['apple', 'banana', 'cherry']
    fruits[0]          # 'apple'
    fruits[-1]         # 'cherry'
    fruits[1:]         # ['banana', 'cherry']
    len(fruits)        # 3

    fruits.append('date')      # добавить в конец
    fruits.insert(0, 'kiwi')   # вставить по индексу
    fruits.remove('banana')    # удалить по значению
    popped = fruits.pop()      # удалить последний со значением
    fruits.sort()              # сортировка
    fruits.reverse()           # реверс
    'apple' in fruits          # True — поиск

    # Вложенные списки
    matrix = [[1, 2], [3, 4]]
    matrix[1][0]  # 3

    # ============ Кортежи (неизменяемые) ============

    point = (10, 20)
    point[0]     # 10
    x, y = point # распаковка
    point = ()   # пустой
    tuple([1, 2])  # (1, 2) из списка

    # ============ Словари ============

    person = {'name': 'Anna', 'age': 25}
    person['name']          # 'Anna'
    person.get('age', 0)    # 25, с значением по умолчанию
    person.keys()           # ключи
    person.values()         # значения
    person.items()          # пары (ключ, значение)
    'name' in person        # True
    person.setdefault('city', 'Moscow')  # добавить если нет
    del person['age']       # удалить ключ

    # Обход словаря
    for k, v in person.items():
        print(k, v)

    # ============ Множества ============

    s = {1, 2, 3, 3}  # {1, 2, 3} — дубликаты убираются
    s.add(4)
    s.remove(2)
    {1, 2} | {2, 3}  # объединение: {1, 2, 3}
    {1, 2} & {2, 3}  # пересечение: {2}
    {1, 2} - {2, 3}  # разность: {1}
    len(set('hello'))  # 4 — уникальные символы

    # ============ Циклы ============

    for i in range(5):      # 0..4
        print(i)

    for i in range(2, 8, 2):  # 2, 4, 6
        print(i)

    for fruit in fruits:
        print(fruit)

    for idx, fruit in enumerate(fruits):  # с индексами
        print(idx, fruit)

    while x > 0:            # пока условие истинно
        x -= 1

    # break / continue / else циклов
    for i in range(10):
        if i == 3:
            continue  # пропустить итерацию
        if i == 7:
            break     # выйти из цикла
    else:
        print('не было break')

    # ============ Функции ============

    def greet(name, greeting='Привет'):
        """Докстринга — описание функции."""
        return f'{greeting}, {name}!'

    greet('Anna')
    greet('Anna', 'Здравствуй')

    # Позиционные и именованные
    greet(greeting='Hi', name='Bob')

    # args / kwargs (произвольное число аргументов)
    def summary(*args, **kwargs):
        return sum(args), kwargs

    # Лямбдаs
    square = lambda x: x ** 2
    square(5)  # 25



# Вызов
Typing()
Operators()
Strings()
