def print_indices_and_elements(elements) -> None:
    for index, element in enumerate(elements):
        print(index, element)


def get_even_numbers_between(start: int, end: int) -> list[int]:

    return [i for i in range(start,end + 1) if i % 2==0 ]


def get_char_set_from(s: str) -> set[str]:
    return {l for l in s}


def get_perfect_squares_between(start: int, end: int) -> dict[int,int]:
    return {i:int(i**0.5) for i in range(start,end+1) if i**0.5 == int(i**0.5)}


def filter_even_from(numbers: list[int]) -> list[int]:
    return [i for i in numbers if i%2 == 0]


def get_number_or_minus_one(n: int) -> int:
    return n if n % 2 == 0 else -1


def transform_multiples_of_5(numbers: list[int]) -> list[int]:
    return [ n if n%2==0 else -1 for n in numbers if n%5==0]


def length(s:str)-> int:
    i=0
    for _ in s:
        i+=1
    return i
    
def str_lengths(strings: list[str]) -> list[int]:
    return [length(s) for s in strings]


def get_fibonacci_type(version: int) -> str:
    return "<class 'generator'>" if version==1 else "<class 'list'>" 


def difference_between_fibonacci1_and_fibonacci2() -> str:
    return 'The first one is a better implementation because that implements the yield implementation only excuting when is needed avoiding to allocate all the values in memory, but in smaller execution that can be heavier and unperformatic.'


class SkipIterator:
    def __init__(self, elements):
        self.elements = elements
        self.index = 0
    def __iter__(self):
        return self
        
    def __next__(self):
        if self.index >= len(self.elements):
            raise StopIteration()
        n = self.elements[self.index]
        self.index += 2
        return n

def my_avg(e1: float, e2: float, *others: tuple[float]) -> float:
    numbers = [e1,e2]
    numbers.extend(list(others))
    return sum(numbers)/len(numbers)


def keys_with_different_value() -> list[int]:
    a = dict(zip(range(10), range(10)))
    b = dict(zip(range(5, 15), range(15, 25)))
    c = {**a, **b}
    d = {**b, **a}
    return sorted([k for k, vc in c.items() if vc != d[k]])


def print_out_in(*numbers) -> None:
    while len(numbers) > 1:
        x,numbers,y = numbers[0],numbers[1:-1], numbers[len(numbers)-1]
        print(x,y)


    if numbers:
        print(numbers[0])
        pass

# Default args are evaluted when the function is declared due to that the list will be shared between the calls if the value isn't declared.
def append_range(start, end, step=1, to=None):
    to = []
    for i in range(start, end, step):
        to.append(i)
    return to


global_var = 10

def global_var_func1(n: int):
    for i in range(n):
        print(global_var)


def global_var_func2(n: int):
    #python always assign to local variables avoiding to assign to global variable unless you declare that variable locally signaling is a global variable.
    global global_var
    for i in range(n):
        global_var += i
        print(global_var)

def value_is_None(value):
    return value is None

