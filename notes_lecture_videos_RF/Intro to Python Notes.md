# Intro to Python Notes
- PEP 8 standards_
- https://docs.python.org 
- https://pypi.org
  - Python Package index.
  - anaconda has its own forge


### Lesson 2: Python and Programming Basics

dynamically typed 
snake_case
Here's the text content of this screenshot:

# Keywords

| | | | | |
|---|---|---|---|---|
| **False** | await | **else** | **import** | **pass** |
| **None** | **break** | except | **in** | raise |
| **True** | **class** | finally | **is** | **return** |
| **and** | **continue** | **for** | lambda | try |
| as | **def** | **from** | nonlocal | **while** |
| assert | **del** | global | **not** | with |
| async | **elif** | **if** | **or** | yield |

This is Python's list of reserved keywords (35 total). In the slide, the **bold** ones appear to be the "core" keywords covered so far in the course, while the grayed-out ones (await, except, finally, raise, lambda, try, as, assert, async, global, nonlocal, with, yield) are presumably covered later or left as advanced topics.

_You can verify the full list anytime with:_

```python
import keyword
print(keyword.kwlist)
```

> **NOTE**: built in functions
>    • You can reassign these but it will break the language!!!
>    • "del print" will remove your programs reference to 'print' if you do


### HISTORY
Guido Van Rossum : name after Monte Python whom he loved
    • Source code: https://github.com/python/cpython
    • /steering-council  

Python enhancement proposals (PEPs)
•  Index: https://peps.python.org/pep-0000/
•  PEP 13 – Python Language Governance
•  PEP 602 – Annual Release Cycle for Python


Pep8.org : PEP8 style guide 

Zen of Python (PEP 20)

    • Beautiful is better than ugly
    • Explicit is better than implicit
    • Simple is better than complex
    • Complex is better than complicated
    • Readability counts



    •  Readability



Python version history
•  0.9 released in 1991
•  2.0 released in 2000
•  3.0 released in 2008
•  2.7 support ended in 2020
•  3.13 released in 2024

https://en.wikipedia.org/wiki/History_of_Python 

New Version released every October

—————————————————————

Lesson 3: Control Flow with Conditionals

Problem solving
•  Understand the problem
•  Break it down into smaller problems
•  Write it out using pseudo-code
 • If, else, not, or, and, loop
•  Translate to code
•  Iterate, find bugs, get feedback, improve


Working with AI
•  Can get AI to help with:
  • Starting a project from a framework
  • Writing code for small pieces
  • Write tests
  • Explain code

•  You should still:
  • Know how to read the language
  • Break down into smaller steps
  • Provide inputs and desired output of code
  • Stitch together
  • Run frequently and debug
  • Iterate/replace/refactor as needed

Resilience 😁



Love of Learning: (Learning Resources) : 
• Courses (online, bootcamp, degree)
•  Tutorials (videos, websites, books, e-books)
•  Documentation
•  Q&A/programming websites
•  Mentors, peers
•  AI
•  Podcasts, blogs

Empathy
• How are they likely going to use my program
      • Is it easy to make mistakes?
      • Is it a joy to use?
• Is anyone being harmed?



CONDITIONAL IF STATEMENTS (Video 3.4) 
(4 Space indentation)
if True:
    elif False
   else:

while num_guesses_left > 0:


LISTS (Important Note) (Video 4.4)
•    Ordered
•     Access items by index
•     Can have duplicate values
•     Mutable

#  Points to same memory space 
letters2=letters

#  Makes a new memory space 
letters3 = list(letters)


————————————————————

Enumerate function in a FOR loop


primes = [2, 3, 5, 7, 11, 13]

for i, prime in enumerate(primes):
    print(f"{i}: {prime} squared is {prime ** 2}")

——————
	•	Uses enumerate() to get both the index and value in each loop iteration
	•	Prints each prime's index, value, and its square using an f-string

0: 2 squared is 4
1: 3 squared is 9
2: 5 squared is 25
3: 7 squared is 49
4: 11 squared is 121
5: 13 squared is 169

Additional Notes:
for i, prime in reversed(primes):
for i, prime in sorted(primes):


—————
Code smells
Here's the text content of this screenshot:

	•	Confusing names
	•	Unused code
	•	Duplicated code
	•	Long methods/functions
	•	Comments
	•	High cyclomatic complexity
This looks like a presentation slide listing common code smells — indicators that code may be hard to maintain and could benefit from refactoring. Would you like me to explain any of these, or save this to a file?

---

Next Python Class:

Here's the text content of this screenshot:
	•	More intermediate/advanced Python concepts:
	◦	Comprehensions
	◦	Lambda functions
	◦	Functional programming with map/filter
	◦	Decorators
	◦	Generators
	◦	Asynchronous programming
	◦	CPython interpreter

- Scripting
  - os, shutil, pathlib, datetime, smtplib
  - Requests, Beautiful Soup
- Data analysis
  - Jupyter, Numpy, Pandas, Matplotlib
  - Lesson 6
- Web applications
  - Flask (lesson 7), Django, FastAPI

This extends the previous slide — it appears to be a course outline showing three tracks: **Scripting** (standard library + Requests/Beautiful Soup), **Data analysis** (Jupyter, NumPy, Pandas, Matplotlib in Lesson 6), and **Web applications** (Flask in Lesson 7, plus Django and FastAPI).


---- 

Lesson 5
Here's the text content of this screenshot:
dHere's the text content of this screenshot:

## dict vs list

- Labeled data (keys)
- Cannot have duplicate keys
- Cannot alter order

A quick note on the third bullet: "cannot alter order" was true historically, but since **Python 3.7 dicts officially preserve insertion order** (and 3.6 as an implementation detail). So the more accurate takeaway is that a dict's order is tied to *insertion order* and isn't meaningful for lookups — keys are for labeling, not for positional access like lists provide. You can't do `d[2]` to mean "the third item" the way `lst[2]` works with a list.


Good instinct on the "no duplicates" part, but actually a Python `dict` is closer to a Java **`Map`** (e.g., `HashMap`) than a `Set`:

| Python | Java | Key characteristic |
|--------|------|-------------------|
| `dict` | `Map` / `HashMap` | **key → value pairs** (labeled data) |
| `set` | `Set` / `HashSet` | unique values only, **no values stored** |

The distinction:
- A Java `Set` stores **single values** and enforces uniqueness — Python's `set` type maps to that exactly.
- The slide's point about "labeled data (keys)" is about **keyed access** — that's what makes it a Map. You look up a value *by* its key: `d['name']` ≈ `map.get("name")`.

So the slide's "cannot have duplicate keys" is really just the Map property that `map.put("a", 1)` followed by `map.put("a", 2)` overwrites the entry. Python does the same thing:

```python
d = {'a': 1, 'a': 2}   # silently keeps {'a': 2}
```

Fun parallel: Python's `set` is actually *built on* dict mechanics internally — a set is essentially a dict with dummy values.


Tuple vs List
•    Immutable
•     Cannot alter order
m    y_tuple = (1,2) 


Set vs List
•    No Duplicates
•     Unordered









---
