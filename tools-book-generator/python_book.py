P = []
def page(title, version, concept, flow, code, output, out_type="terminal", run=True,
         level=None, refs=None):
    P.append(dict(title=title, version=version, concept=concept, flow=flow,
                  code=code.strip("\n"), output=output.strip("\n"), outputType=out_type,
                  language="python", _run=run,
                  level=level, refs=refs or []))

page("Hello, Python!", "Python 3",
 "Python runs your file line by line — no compiling step, no class, no main method needed.",
 ["hello.py", "python", "interpreter", "Output"],
 """
print("Hello, World!")
print("Welcome to Python 🐍")
""", """
$ python hello.py
Hello, World!
Welcome to Python 🐍
""",
 level='basic', refs=[
  {"title": 'Tutorial: Using the Python Interpreter', "url": 'https://docs.python.org/3/tutorial/interpreter.html'},
  {"title": 'Tutorial: An Informal Introduction', "url": 'https://docs.python.org/3/tutorial/introduction.html'}])

page("Variables & Types", "Python 3",
 "No type declarations: a name simply points to a value, and the value knows its own type.",
 ["name", "→ points to", "value (has a type)"],
 """
name = "Ajay"
age = 21
height = 5.9
is_student = True

print(name, age, height, is_student)
print(type(name).__name__, type(age).__name__, type(height).__name__, type(is_student).__name__)

age = "twenty-one"          # same name, new type — that's fine
print(type(age).__name__)
""", """
Ajay 21 5.9 True
str int float bool
str
""",
 level='basic', refs=[
  {"title": 'Tutorial: Python as a Calculator', "url": 'https://docs.python.org/3/tutorial/introduction.html#using-python-as-a-calculator'},
  {"title": 'Built-in Types', "url": 'https://docs.python.org/3/builtins/stdtypes.html'}])

page("f-strings", "Python 3.6 (2016)",
 "Put an f before the quotes and drop any expression inside { } — the cleanest way to build text.",
 ['f"...{x}..."', "evaluate {x}", "final string"],
 """
name = "Neha"
marks = 92.456
print(f"{name} scored {marks:.1f}%")
print(f"{name.upper()} has {len(name)} letters")
print(f"{2 ** 10 = }")        # = shows the expression too (3.8+)
""", """
Neha scored 92.5%
NEHA has 4 letters
2 ** 10 = 1024
""",
 level='basic', refs=[
  {"title": 'Tutorial: Formatted String Literals', "url": 'https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals'}])

page("Strings & Slicing", "Python 3",
 "Strings are sequences: index from 0, count from the end with -1, and slice with [start:stop:step].",
 ["P y t h o n", "[0:3]", "Pyt"],
 """
word = "Python"
print(word[0], word[-1])
print(word[0:3])
print(word[::-1])
print(word.lower(), word.replace("thon", "pi"))
print("-".join(["a", "b", "c"]))
""", """
P n
Pyt
nohtyP
python Pypi
a-b-c
""",
 level='basic', refs=[
  {"title": 'Tutorial: Text', "url": 'https://docs.python.org/3/tutorial/introduction.html#text'},
  {"title": 'String Methods', "url": 'https://docs.python.org/3/builtins/stdtypes.html#string-methods'}])

page("Lists", "Python 3",
 "A list is an ordered, changeable collection — Python's everyday container.",
 ["[ ]", "append / insert", "sort / slice"],
 """
langs = ["Java", "SQL"]
langs.append("Python")
langs.insert(0, "React")
print(langs)
print(len(langs), langs[1:3])
langs.sort()
print(langs)
print("Python" in langs)
""", """
['React', 'Java', 'SQL', 'Python']
4 ['Java', 'SQL']
['Java', 'Python', 'React', 'SQL']
True
""",
 level='basic', refs=[
  {"title": 'Tutorial: Lists', "url": 'https://docs.python.org/3/tutorial/introduction.html#lists'},
  {"title": 'Tutorial: More on Lists', "url": 'https://docs.python.org/3/tutorial/datastructures.html#more-on-lists'}])

page("Tuples & Unpacking", "Python 3",
 "A tuple is a fixed list. Unpacking pulls its values into separate names in one line.",
 ["(3, 4)", "unpack", "x = 3, y = 4"],
 """
point = (3, 4)
x, y = point
print(x, y)

a, b = 1, 2
a, b = b, a                  # swap without a temp variable
print(a, b)

first, *rest = [10, 20, 30, 40]
print(first, rest)
""", """
3 4
2 1
10 [20, 30, 40]
""",
 level='basic', refs=[
  {"title": 'Tutorial: Tuples and Sequences', "url": 'https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences'}])

page("Dictionaries", "Python 3",
 "A dict maps keys to values — like a real dictionary maps words to meanings.",
 ["key", "→", "value"],
 """
student = {"name": "Ravi", "city": "Mumbai"}
student["marks"] = 88
print(student["name"])
print(student.get("email", "no email"))
for key, value in student.items():
    print(f"{key:>6}: {value}")
""", """
Ravi
no email
  name: Ravi
  city: Mumbai
 marks: 88
""",
 level='basic', refs=[
  {"title": 'Tutorial: Dictionaries', "url": 'https://docs.python.org/3/tutorial/datastructures.html#dictionaries'}])

page("Sets", "Python 3",
 "A set keeps only unique items and does fast math like union and intersection.",
 ["A", "∩", "B", "common items"],
 """
java_fans = {"Ajay", "Neha", "Ravi"}
python_fans = {"Neha", "Sara", "Ravi"}
print(sorted(java_fans & python_fans))   # in both
print(sorted(java_fans | python_fans))   # in either
print(sorted(java_fans - python_fans))   # only Java
print(len({1, 1, 2, 2, 3}))
""", """
['Neha', 'Ravi']
['Ajay', 'Neha', 'Ravi', 'Sara']
['Ajay']
3
""",
 level='basic', refs=[
  {"title": 'Tutorial: Sets', "url": 'https://docs.python.org/3/tutorial/datastructures.html#sets'}])

page("if / elif / else", "Python 3",
 "Indentation is the syntax: the indented block belongs to the condition above it.",
 ["condition?", "True → block", "else → other block"],
 """
marks = 72
if marks >= 90:
    print("Grade A+ 🏆")
elif marks >= 60:
    print("Grade B 👍")
else:
    print("Keep practising 💪")

status = "pass" if marks >= 40 else "fail"   # one-line if
print(status)
""", """
Grade B 👍
pass
""",
 level='basic', refs=[
  {"title": 'Tutorial: if Statements', "url": 'https://docs.python.org/3/tutorial/controlflow.html#if-statements'}])

page("Loops: for, while, range", "Python 3",
 "for walks over any sequence; range() makes number sequences; while repeats until False.",
 ["range(1, 6)", "for i in ...", "body", "↺ next"],
 """
for i in range(1, 6):
    print("*" * i)

for index, lang in enumerate(["Java", "Python"], start=1):
    print(index, lang)

n = 3
while n > 0:
    print("T-minus", n)
    n -= 1
print("Lift off! 🚀")
""", """
*
**
***
****
*****
1 Java
2 Python
T-minus 3
T-minus 2
T-minus 1
Lift off! 🚀
""",
 level='basic', refs=[
  {"title": 'Tutorial: for Statements', "url": 'https://docs.python.org/3/tutorial/controlflow.html#for-statements'},
  {"title": 'Tutorial: The range() Function', "url": 'https://docs.python.org/3/tutorial/controlflow.html#the-range-function'}])

page("Functions", "Python 3",
 "def creates a function. Parameters can have defaults, and callers can pass arguments by name.",
 ["args", "def body", "return value"],
 """
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

def total(*numbers, **options):
    result = sum(numbers)
    return round(result, options.get("digits", 0))

print(greet("Ajay"))
print(greet("Neha", greeting="Namaste"))
print(total(1.25, 2.5, 3, digits=1))
""", """
Hello, Ajay!
Namaste, Neha!
6.8
""",
 level='basic', refs=[
  {"title": 'Handbook: More on Functions', "url": 'https://www.typescriptlang.org/docs/handbook/2/functions.html'}])

page("List Comprehensions", "Python 3",
 "Build a new list in one readable line: [expression for item in items if condition].",
 ["items", "filter (if)", "transform", "new list"],
 """
nums = [1, 2, 3, 4, 5, 6, 7, 8]
squares_of_even = [n * n for n in nums if n % 2 == 0]
print(squares_of_even)

names = ["ajay", "neha", "ravi"]
print({name: len(name) for name in names})      # dict comprehension
print(sum(n for n in nums))                      # generator expression
""", """
[4, 16, 36, 64]
{'ajay': 4, 'neha': 4, 'ravi': 4}
36
""",
 level='basic', refs=[
  {"title": 'Tutorial: List Comprehensions', "url": 'https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions'}])

page("Lambda, map, filter, sorted", "Python 3",
 "lambda is a tiny unnamed function — handy as a sort key or for map/filter.",
 ["lambda x:", "expression", "result"],
 """
students = [("Ajay", 88), ("Neha", 92), ("Ravi", 67)]
by_marks = sorted(students, key=lambda s: s[1], reverse=True)
print(by_marks[0])

doubled = list(map(lambda x: x * 2, [1, 2, 3]))
passed = list(filter(lambda s: s[1] >= 70, students))
print(doubled)
print(passed)
""", """
('Neha', 92)
[2, 4, 6]
[('Ajay', 88), ('Neha', 92)]
""",
 level='advanced', refs=[
  {"title": 'Tutorial: Lambda Expressions', "url": 'https://docs.python.org/3/tutorial/controlflow.html#lambda-expressions'},
  {"title": 'HOWTO: Sorting Techniques', "url": 'https://docs.python.org/3/howto/sorting.html'}])

page("Classes & Objects", "Python 3",
 "A class is a blueprint; __init__ sets up each new object, and self is the object itself.",
 ["class Car", "Car(...)", "object with state"],
 """
class Car:
    wheels = 4                       # shared by all cars

    def __init__(self, model):
        self.model = model
        self.speed = 0

    def accelerate(self, by):
        self.speed += by
        print(f"{self.model} → {self.speed} km/h")

c1, c2 = Car("Tesla"), Car("Nexon")
c1.accelerate(50)
c2.accelerate(30)
c1.accelerate(20)
print(Car.wheels)
""", """
Tesla → 50 km/h
Nexon → 30 km/h
Tesla → 70 km/h
4
""",
 level='basic', refs=[
  {"title": 'Tutorial: A First Look at Classes', "url": 'https://docs.python.org/3/tutorial/classes.html#a-first-look-at-classes'}])

page("Inheritance & Dunder Methods", "Python 3",
 "A child class reuses and overrides its parent. Special __dunder__ methods plug objects into Python's syntax.",
 ["Animal", "Dog(Animal)", "speak() overridden", "__str__ for print"],
 """
class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        return "..."
    def __str__(self):
        return f"{self.name} says {self.speak()}"

class Dog(Animal):
    def speak(self):
        return "Woof 🐶"

class Cat(Animal):
    def speak(self):
        return "Meow 🐱"

for pet in [Dog("Bruno"), Cat("Kitty"), Animal("Blob")]:
    print(pet)
""", """
Bruno says Woof 🐶
Kitty says Meow 🐱
Blob says ...
""",
 level='advanced', refs=[
  {"title": 'Tutorial: Inheritance', "url": 'https://docs.python.org/3/tutorial/classes.html#inheritance'},
  {"title": 'Data Model: Special Method Names', "url": 'https://docs.python.org/3/reference/datamodel.html#special-method-names'}])

page("Exceptions", "Python 3",
 "try runs risky code, except handles the error, else runs on success, finally always runs.",
 ["try", "💥 raise", "except", "finally"],
 """
def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError as e:
        print("Caught:", e)
    else:
        print("Result:", result)
    finally:
        print("done ✅")

divide(10, 2)
divide(1, 0)
""", """
Result: 5.0
done ✅
Caught: division by zero
done ✅
""",
 level='basic', refs=[
  {"title": 'Tutorial: Handling Exceptions', "url": 'https://docs.python.org/3/tutorial/errors.html#handling-exceptions'}])

page("Files with 'with'", "Python 3",
 "open() reads and writes files; the with block closes the file for you automatically.",
 ["open()", "read / write", "auto close"],
 """
with open("notes.txt", "w") as f:
    f.write("Java\\nSQL\\nPython\\n")

with open("notes.txt") as f:
    for number, line in enumerate(f, start=1):
        print(number, line.strip())

print(f.closed)
""", """
1 Java
2 SQL
3 Python
True
""",
 level='advanced', refs=[
  {"title": 'Tutorial: Reading and Writing Files', "url": 'https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files'},
  {"title": 'Built-in open()', "url": 'https://docs.python.org/3/builtins/functions.html#open'}])

page("Modules & Imports", "Python 3",
 "import brings in code from Python's huge standard library — or from your own .py files.",
 ["import math", "math.sqrt()", "result"],
 """
import math
import random
from datetime import date
from collections import Counter

print(math.sqrt(144), math.pi.__round__(4))
random.seed(7)
print(random.randint(1, 6))
print(date(2026, 12, 25).strftime("%A"))
print(Counter("banana").most_common(2))
""", """
12.0 3.1416
3
Friday
[('a', 3), ('n', 2)]
""",
 level='advanced', refs=[
  {"title": 'Tutorial: Modules', "url": 'https://docs.python.org/3/tutorial/modules.html'},
  {"title": 'Tutorial: Tour of the Standard Library', "url": 'https://docs.python.org/3/tutorial/stdlib.html'}])

page("Generators & yield", "Python 3",
 "A generator makes values one at a time with yield — it pauses between values, saving memory.",
 ["next()", "run to yield", "⏸ pause", "next() resumes"],
 """
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for x in countdown(3):
    print(x)

gen = (i * i for i in range(1_000_000))   # nothing computed yet
print(next(gen), next(gen), next(gen))
""", """
3
2
1
0 1 4
""",
 level='advanced', refs=[
  {"title": 'Tutorial: Generators', "url": 'https://docs.python.org/3/tutorial/classes.html#generators'},
  {"title": 'Functional HOWTO: Generators', "url": 'https://docs.python.org/3/howto/functional.html#generators'}])

page("Decorators", "Python 3",
 "A decorator wraps a function to add behaviour (timing, logging, checks) without changing it.",
 ["@decorator", "wrapper()", "original function"],
 """
import functools

def shout(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"→ calling {func.__name__}")
        return func(*args, **kwargs).upper()
    return wrapper

@shout
def greet(name):
    return f"hello {name}"

print(greet("ajay"))
""", """
→ calling greet
HELLO AJAY
""",
 level='advanced', refs=[
  {"title": 'TypeScript 5.0 release notes', "url": 'https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-0.html'}])

page('Context Managers', 'Python 3',
 'A context manager runs setup code when a with block starts and cleanup code when it ends, even after an error. Write one as a class or with @contextmanager.',
 ['with ...', '__enter__ / code before yield', 'your block', '__exit__ / code after yield'],
 """
from contextlib import contextmanager

class Timer:
    def __enter__(self):
        print("start ⏱")
        return self
    def __exit__(self, exc_type, exc, tb):
        print("stop ⏹" + (" (error)" if exc else ""))
        return False          # don't hide errors

with Timer():
    print("working...")

@contextmanager
def tag(name):
    print(f"<{name}>")
    try:
        yield name.upper()    # value for 'as'
    finally:
        print(f"</{name}>")   # runs even on error

with tag("p") as t:
    print("  inside", t)

try:
    with tag("div"):
        raise ValueError("boom")
except ValueError as e:
    print("caught:", e)
""", """
start ⏱
working...
stop ⏹
<p>
  inside P
</p>
<div>
</div>
caught: boom
""",
 level='advanced', refs=[
  {"title": 'Tutorial: Predefined Clean-up Actions', "url": 'https://docs.python.org/3/tutorial/errors.html#predefined-clean-up-actions'},
  {"title": 'contextlib module', "url": 'https://docs.python.org/3/library/contextlib.html'},
  {"title": 'PEP 343: The with Statement', "url": 'https://peps.python.org/pep-0343/'}])

page('functools: Cache, Partial, Reduce', 'Python 3',
 'functools gives ready-made tools for functions: lru_cache remembers earlier answers, partial pre-fills arguments, and reduce folds a list into one value.',
 ['fib(80)', 'cache hit?', 'reuse answer', 'fast result'],
 """
from functools import lru_cache, partial, reduce
import operator

@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(80))
print(fib.cache_info())

def power(base, exp):
    return base ** exp

square = partial(power, exp=2)    # freeze exp
cube = partial(power, exp=3)
print(square(9), cube(3))

nums = [1, 2, 3, 4, 5]
print(reduce(operator.mul, nums))          # 1*2*3*4*5
print(reduce(lambda a, b: a if a > b else b, nums))
""", """
23416728348467685
CacheInfo(hits=78, misses=81, maxsize=None, currsize=81)
81 27
120
5
""",
 level='advanced', refs=[
  {"title": 'Functional HOWTO: functools', "url": 'https://docs.python.org/3/howto/functional.html#the-functools-module'},
  {"title": 'functools module', "url": 'https://docs.python.org/3/library/functools.html'}])

page("Dataclasses", "Python 3.7 (2018)",
 "@dataclass writes __init__, __repr__ and __eq__ for you — perfect for plain data objects.",
 ["@dataclass", "auto __init__", "auto __repr__"],
 """
from dataclasses import dataclass, field

@dataclass
class Student:
    name: str
    marks: int = 0
    skills: list[str] = field(default_factory=list)

s = Student("Neha", 92, ["Python", "SQL"])
print(s)
print(s == Student("Neha", 92, ["Python", "SQL"]))
""", """
Student(name='Neha', marks=92, skills=['Python', 'SQL'])
True
""",
 level='advanced', refs=[
  {"title": 'dataclasses module', "url": 'https://docs.python.org/3/library/dataclasses.html'},
  {"title": 'PEP 557: Data Classes', "url": 'https://peps.python.org/pep-0557/'}])

page("Type Hints", "Python 3.5+ (2015)",
 "Type hints document what a function expects and returns. Python doesn't enforce them, but editors and checkers (mypy) do.",
 ["name: str", "-> str", "editor checks ✓"],
 """
def average(scores: list[float]) -> float:
    return sum(scores) / len(scores)

def find(names: dict[str, int], key: str) -> int | None:   # 3.10 union syntax
    return names.get(key)

print(average([88, 92, 67]))
print(find({"ajay": 1}, "ajay"), find({"ajay": 1}, "ravi"))
""", """
82.33333333333333
1 None
""",
 level='advanced', refs=[
  {"title": 'typing module', "url": 'https://docs.python.org/3/library/typing.html'},
  {"title": 'PEP 484: Type Hints', "url": 'https://peps.python.org/pep-0484/'}])

page("Walrus Operator :=", "Python 3.8 (2019)",
 ":= assigns a value and uses it in the same expression — no separate line needed.",
 ["compute", ":= assign", "use right away"],
 """
data = [3, 8, 1, 9, 4]
if (n := len(data)) > 3:
    print(f"List is long ({n} items)")

results = [y for x in data if (y := x * 10) > 30]
print(results)
""", """
List is long (5 items)
[80, 90, 40]
""",
 level='advanced', refs=[
  {"title": "What's New in Python 3.8", "url": 'https://docs.python.org/3/whatsnew/3.8.html'},
  {"title": 'PEP 572: Assignment Expressions', "url": 'https://peps.python.org/pep-0572/'}])

page("match / case", "Python 3.10 (2021)",
 "Structural pattern matching: compare a value against shapes, pull pieces out, and add guards.",
 ["value", "match shape", "capture parts", "run case"],
 """
def handle(command):
    match command.split():
        case ["go", direction]:
            return f"Walking {direction} 🚶"
        case ["pick", "up", item]:
            return f"Picked up {item} 🎒"
        case ["quit" | "exit"]:
            return "Bye 👋"
        case _:
            return "Unknown command 🤔"

for cmd in ["go north", "pick up key", "exit", "dance"]:
    print(handle(cmd))
""", """
Walking north 🚶
Picked up key 🎒
Bye 👋
Unknown command 🤔
""",
 level='advanced', refs=[
  {"title": 'Tutorial: match Statements', "url": 'https://docs.python.org/3/tutorial/controlflow.html#match-statements'},
  {"title": 'PEP 636: Pattern Matching Tutorial', "url": 'https://peps.python.org/pep-0636/'},
  {"title": "What's New in Python 3.10", "url": 'https://docs.python.org/3/whatsnew/3.10.html'}])

page("Exception Groups & Faster Python", "Python 3.11 (2022)",
 "3.11 made Python up to ~25% faster, pinpoints errors with ^^^ markers, and can raise many errors at once with except*.",
 ["several errors", "ExceptionGroup", "except* by type"],
 """
def validate(age, email):
    errors = []
    if age < 0:
        errors.append(ValueError("age can't be negative"))
    if "@" not in email:
        errors.append(TypeError("email needs an @"))
    if errors:
        raise ExceptionGroup("invalid form", errors)

try:
    validate(-5, "ajay.mail.com")
except* ValueError as group:
    print("Value problems:", [str(e) for e in group.exceptions])
except* TypeError as group:
    print("Type problems:", [str(e) for e in group.exceptions])
""", """
Value problems: ["age can't be negative"]
Type problems: ['email needs an @']
""",
 level='advanced', refs=[
  {"title": 'Tutorial: Multiple Unrelated Exceptions', "url": 'https://docs.python.org/3/tutorial/errors.html#raising-and-handling-multiple-unrelated-exceptions'},
  {"title": "What's New in Python 3.11", "url": 'https://docs.python.org/3/whatsnew/3.11.html'},
  {"title": 'PEP 654: Exception Groups and except*', "url": 'https://peps.python.org/pep-0654/'}])

page('Properties, Descriptors & __slots__', 'Python 3',
 'A property turns a method into a computed attribute. A descriptor is a reusable object that controls get/set for many attributes. __slots__ fixes the allowed attributes and saves memory.',
 ['p.qty = 0', 'descriptor __set__', 'validate', 'store or raise'],
 """
class Positive:                    # a descriptor
    def __set_name__(self, owner, name):
        self.name = "_" + name
    def __get__(self, obj, objtype=None):
        return getattr(obj, self.name)
    def __set__(self, obj, value):
        if value <= 0:
            raise ValueError(f"{self.name[1:]} must be > 0")
        setattr(obj, self.name, value)

class Product:
    __slots__ = ("name", "_price", "_qty")   # no __dict__
    price = Positive()
    qty = Positive()

    def __init__(self, name, price, qty):
        self.name, self.price, self.qty = name, price, qty

    @property
    def total(self):               # computed, read-only
        return self.price * self.qty

p = Product("Pen", 10, 3)
print(p.total)
try:
    p.qty = 0
except ValueError as e:
    print("Error:", e)
try:
    p.color = "blue"
except AttributeError:
    print("No new attributes: __slots__")
print(hasattr(p, "__dict__"))
""", """
30
Error: qty must be > 0
No new attributes: __slots__
False
""",
 level='expert', refs=[
  {"title": 'Descriptor Guide', "url": 'https://docs.python.org/3/howto/descriptor.html'},
  {"title": 'Built-in property()', "url": 'https://docs.python.org/3/builtins/functions.html#property'},
  {"title": 'Data Model: __slots__', "url": 'https://docs.python.org/3/reference/datamodel.html#slots'}])

page("Generic Type Syntax & Better f-strings", "Python 3.12 (2023)",
 "3.12 adds simple generic syntax (def first[T]) and the type statement, and f-strings can now reuse the same quotes inside.",
 ["def first[T]", "list[T] in", "T out"],
 """
type Scores = dict[str, list[int]]        # type alias statement

def first[T](items: list[T]) -> T:       # generic function, no TypeVar import
    return items[0]

marks: Scores = {"ajay": [88, 91], "neha": [92]}
print(first(["Java", "Python"]))
print(f"Ajay's best: {max(marks["ajay"])}")   # same quotes inside — new in 3.12
""", """
Java
Ajay's best: 91
""",
 level='expert', refs=[
  {"title": "What's New in Python 3.12", "url": 'https://docs.python.org/3/whatsnew/3.12.html'},
  {"title": 'PEP 695: Type Parameter Syntax', "url": 'https://peps.python.org/pep-0695/'},
  {"title": 'PEP 701: f-strings in the Grammar', "url": 'https://peps.python.org/pep-0701/'}])

page('Protocols & Generic Classes', 'Python 3.8+ / 3.12+',
 'A Protocol describes what an object can do, not what it inherits from: any class with a matching area() method fits (duck typing that type checkers understand). Box[T] shows a 3.12 generic class.',
 ['Shape protocol', 'Square has area()', 'fits Shape ✓', 'no inheritance'],
 """
from typing import Protocol, runtime_checkable

@runtime_checkable
class Shape(Protocol):
    def area(self) -> float: ...

class Square:                  # no inheritance needed
    def __init__(self, side: float):
        self.side = side
    def area(self) -> float:
        return self.side ** 2

class Circle:
    def __init__(self, r: float):
        self.r = r
    def area(self) -> float:
        return round(3.14159 * self.r ** 2, 2)

class Box[T]:                  # generic class (3.12+)
    def __init__(self, item: T):
        self.item = item
    def get(self) -> T:
        return self.item

def total_area(shapes: list[Shape]) -> float:
    return round(sum(s.area() for s in shapes), 2)

print(total_area([Square(2), Circle(1)]))
print(isinstance(Square(3), Shape))
print(isinstance("text", Shape))
print(Box[int](42).get(), Box("hi").get())
""", """
7.14
True
False
42 hi
""",
 level='expert', refs=[
  {"title": 'typing module', "url": 'https://docs.python.org/3/library/typing.html'},
  {"title": 'PEP 544: Protocols', "url": 'https://peps.python.org/pep-0544/'}])

page('asyncio: async / await', 'Python 3.11+ (asyncio.timeout)',
 'async def makes a coroutine; await pauses it so other tasks run while it waits. asyncio.gather runs many at once and returns results in call order.',
 ['gather(a, b, c)', 'all start', 'await sleep → switch', 'results in order'],
 """
import asyncio

async def download(name, seconds):
    print(f"start {name}")
    await asyncio.sleep(seconds)   # pause, let others run
    print(f"done  {name}")
    return f"{name}.zip"

async def main():
    files = await asyncio.gather(
        download("a", 0.3),
        download("b", 0.1),
        download("c", 0.2),
    )
    print(files)                   # in call order

    try:
        async with asyncio.timeout(0.05):
            await download("slow", 1)
    except TimeoutError:
        print("slow timed out ⏰")

asyncio.run(main())
""", """
start a
start b
start c
done  b
done  c
done  a
['a.zip', 'b.zip', 'c.zip']
start slow
slow timed out ⏰
""",
 level='expert', refs=[
  {"title": 'Coroutines and Tasks', "url": 'https://docs.python.org/3/library/asyncio-task.html'},
  {"title": 'asyncio module', "url": 'https://docs.python.org/3/library/asyncio.html'}])

page('concurrent.futures: Thread Pools', 'Python 3.2+',
 'ThreadPoolExecutor runs a function on several threads, which suits slow I/O like web calls. map() keeps input order; submit() gives Future objects you can collect as they finish.',
 ['tasks', 'pool of 4 threads', 'run in parallel', 'collect results'],
 """
from concurrent.futures import (
    ThreadPoolExecutor, as_completed)

def fetch(page):
    # imagine a slow network call here
    return page, len(page) * 100

pages = ["home", "about", "courses", "faq"]

with ThreadPoolExecutor(max_workers=4) as pool:
    # map: results come back in input order
    for page, size in pool.map(fetch, pages):
        print(f"{page:>8}: {size} bytes")

    # submit: get Future objects
    futures = [pool.submit(fetch, p) for p in pages]
    done = [f.result() for f in as_completed(futures)]
    print(sorted(done))
""", """
    home: 400 bytes
   about: 500 bytes
 courses: 700 bytes
     faq: 300 bytes
[('about', 500), ('courses', 700), ('faq', 300), ('home', 400)]
""",
 level='expert', refs=[
  {"title": 'Tutorial: Multi-threading', "url": 'https://docs.python.org/3/tutorial/stdlib2.html#multi-threading'},
  {"title": 'concurrent.futures module', "url": 'https://docs.python.org/3/library/concurrent.futures.html'}])

page("copy.replace & the New REPL", "Python 3.13 (2024)",
 "3.13 ships a colourful new interactive shell (multi-line editing, history) and copy.replace() to clone an object with a few fields changed.",
 ["original", "copy.replace(...)", "changed copy"],
 """
import copy
from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    theme: str = "dark"
    font_size: int = 14

base = Settings()
big = copy.replace(base, font_size=20)
print(base)
print(big)
""", """
Settings(theme='dark', font_size=14)
Settings(theme='dark', font_size=20)

$ python
>>> 2 + 3        # new REPL: colours, multi-line edit, 'exit' works
5
""",
 level='expert', refs=[
  {"title": "What's New in Python 3.13", "url": 'https://docs.python.org/3/whatsnew/3.13.html'},
  {"title": 'copy module', "url": 'https://docs.python.org/3/library/copy.html'}])

page("Template Strings (t-strings)", "Python 3.14 (2025)",
 "A t-string looks like an f-string but returns a Template object instead of text, so code can safely process the values (e.g. escape HTML or SQL) before joining them.",
 ['t"...{x}..."', "Template (parts + values)", "safe processing", "final text"],
 """
from string.templatelib import Template, Interpolation
import html

def safe_html(template: Template) -> str:
    parts = []
    for part in template:
        if isinstance(part, Interpolation):
            parts.append(html.escape(str(part.value)))   # escape user input
        else:
            parts.append(part)
    return "".join(parts)

user = "<script>alert('hi')</script>"
print(safe_html(t"<p>Hello {user}</p>"))
print("You finished the Python notebook! 🎓")
""", """
$ python3.14 page.py
<p>Hello &lt;script&gt;alert(&#x27;hi&#x27;)&lt;/script&gt;</p>
You finished the Python notebook! 🎓
""", run=False,
 level='expert', refs=[
  {"title": "What's New in Python 3.14", "url": 'https://docs.python.org/3/whatsnew/3.14.html'},
  {"title": 'string.templatelib module', "url": 'https://docs.python.org/3/library/string.templatelib.html'},
  {"title": 'PEP 750: Template Strings', "url": 'https://peps.python.org/pep-0750/'}])

# order pages basic -> advanced -> expert (stable: keeps order inside a level)
LEVELS = ("basic", "advanced", "expert")
P.sort(key=lambda p: LEVELS.index(p["level"]))

BOOK = dict(slug="python", title="Python Notebook", subtitle="From basics to Python 3.14",
            color="#3776ab", accent="#ffd43b", icon="🐍", language="python", sortOrder=4, pages=P)
