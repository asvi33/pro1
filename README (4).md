# 🌟 Interactive Personal Data Collector

<div align="center">

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active-00C853?style=for-the-badge)
![Type](https://img.shields.io/badge/Type-Beginner%20Project-FF6F00?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-9C27B0?style=for-the-badge)

> *A fun, beginner-friendly Python program that collects personal data and reveals the magic behind Python's data types, memory management, and type introspection!*

</div>

---

## 🎯 What Is This?

The **Interactive Personal Data Collector** is a colourful Python console application that:

- 📥 Collects personal information through interactive prompts
- 🔍 Reveals **data types** for each value using `type()`
- 🧠 Shows **memory addresses** using `id()`
- 📅 Calculates an approximate **birth year** from age
- 🎓 Teaches core Python concepts through real-world examples

---

## ✨ Features

| Feature | Description |
|--------|-------------|
| 🗣️ Interactive Input | Friendly prompts guide the user step by step |
| 🔢 Type Detection | Shows `str`, `int`, `float` types in real time |
| 📍 Memory Addresses | Displays memory location of each variable using `id()` |
| 📅 Birth Year Calculator | Automatically estimates birth year from entered age |
| 🧾 Summary Report | Prints a clean summary of all collected data |

---

## 🚀 How to Run

### Prerequisites
Make sure you have **Python 3.x** installed on your machine.

```bash
python --version
```

### Run the Program

```bash
python pro1.py
```

That's it! No external libraries needed. Pure Python. 🐍

---

## 💻 Sample Output

Here's what the program looks like in action:

![Program Output](output_screenshot.png)

> *The program collects your name, age, height, and favourite number — then displays each value with its data type and memory address!*

---

## 🧠 Concepts Demonstrated

### 📌 Data Types Used

```python
name      = "yashvi"   # str   → text/string data
age       = 22         # int   → whole numbers
height    = 4.7        # float → decimal numbers
fav_num   = 3          # int   → whole numbers
```

### 🔬 Type Introspection with `type()`

```python
type(name)    # <class 'str'>
type(age)     # <class 'int'>
type(height)  # <class 'float'>
```

### 🧩 Memory Addresses with `id()`

```python
id(name)    # e.g. 2175159443904
id(age)     # e.g. 140737026426648
```

> 💡 **Fun Fact:** Small integers in Python are cached, so `id()` values for common integers like `22` or `3` may be the same across different runs!

---

## 📂 Project Structure

```
pro1/
│
├── pro1.py          # Main Python script
└── README.md        # Project documentation (you're here!)
```

---

## 🛠️ Code Walkthrough

```python
# Step 1: Greet the user
print("welcome to the interactive personal data collector!\n")

# Step 2: Collect inputs (with type casting)
name       = input("please enter your name:")          # str (default)
age        = int(input("please enter your age:"))      # cast to int
height     = float(input("please enter your height in meters:"))  # cast to float
fav_number = int(input("please enter your favourite number:"))    # cast to int

# Step 3: Display results with type() and id()
print(f"name: {name} (type:{type(name)}, memory address:{id(name)})")
print(f"age: {age} (type:{type(age)}, memory address:{id(age)})")
```

---

## 🌈 Key Python Takeaways

> 🟢 `input()` always returns a **string** — cast it with `int()` or `float()` when needed.

> 🔵 `type()` returns the **data type** of any variable or value.

> 🟣 `id()` returns the **unique memory address** where a value is stored.

> 🟠 **f-strings** (`f"..."`) make it easy to embed variables and expressions inside strings.

---

## 👩‍💻 Author

Made with ❤️ as a **Python learning project**.

Perfect for:
- 🏫 Students learning Python basics
- 🧪 Experimenting with data types
- 🔍 Understanding memory management in Python

---

## 📜 License

This project is open-source and available under the [MIT License](LICENSE).

---

<div align="center">

Ambaliya yashvi

</div>
