# Section 5.2 — ChatGPT Conversation

> Source: https://chatgpt.com/g/g-cKXjWStaE-python/c/6733d01c-18b0-8013-a113-a77da90bb204
>
> Note: This shared ChatGPT conversation requires an authenticated session to view.
> Save the content here from your browser if you have access.

## Code smells (transcribed from screenshots)

- Confusing names
- Unused code
- Duplicated code
- Long methods/functions
- Comments
- High cyclomatic complexity

## Code snippets discussed in the conversation

### For-loop example (`example_13_for_loops.py`)

```python
for i in range(10):
    print('hello')
```

### Building a list of prime squares

```python
primes = [2, 3, 5, 7, 11, 13]
prime_squares = []

for prime in primes:
    prime_squares.append(prime ** 2)
print(prime_squares)
```

### Using `enumerate` in a for loop

```python
primes = [2, 3, 5, 7, 11, 13]

for i, prime in enumerate(primes):
    print(f"{i}: {prime} squared is {prime ** 2}")
```

#### How `enumerate` works

`enumerate` is a built-in *function* (not a keyword) that wraps an iterable and
yields `(index, value)` pairs on each iteration. Python's `for` loop unpacks each
tuple into the variables named in the loop header (`i, prime`), so `i` receives a
counter (0 by default) and `prime` receives the element itself. It works with any
iterable and supports a custom start index: `enumerate(primes, start=1)`.

## Notes

<!-- Add your own notes from the ChatGPT conversation here -->