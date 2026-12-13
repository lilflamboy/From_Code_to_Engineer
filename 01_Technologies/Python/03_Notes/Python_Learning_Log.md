# Day 1 — Python Fundamentals

## 1. print() — Displaying Output

The `print()` function displays information on the screen.

Example:
```python
print("Hello, World!")
print(20 + 10)
```

## 2. Data Types

A data type tells Python what kind of value we are working with.

- String (`str`): Text enclosed in quotation marks.
- Integer (`int`): Whole numbers without decimal points.

Example:
```python
name = "Pratik"
age = 21

print(type(name))
print(type(age))
```

## 3. Variables

A variable is a name used to store a value that we can use later.

Example:
```python
student_name = "Pratik"
student_age = 21

future_age = student_age + 5
print(future_age)
```

## 4. input() — Taking User Input

The `input()` function allows users to enter information into a program.

Important: `input()` always returns a string (`str`), even when we enter numbers.

Example:
```python
student_name = input("Enter your name: ")
print("Hello", student_name)
```

## 5. int() — Type Conversion

The `int()` function converts a suitable value into an integer.

Example:
```python
age = int(input("Enter your age: "))
future_age = age + 5

print(future_age)
```

## 6. String Concatenation vs Integer Addition

The `+` operator behaves differently depending on the data type.

String concatenation joins text:
```python
print("10" + "20")
```
Output: `1020`

Integer addition performs mathematical addition:
```python
print(10 + 20)
```
Output: `30`

## Exercises Completed

1. Basic input
2. Multiple inputs
3. Converting input into an integer
4. Adding two numbers using user input

## What I Learned Today

I learned how to display output, work with variables and data types, take user input, convert strings into integers, and perform basic calculations.

## What I Need to Practise

- Understanding data types.
- Knowing when to use `int()`.
- Understanding the difference between string concatenation and addition.

## Next Topic

`float()` — Working with decimal numbers.