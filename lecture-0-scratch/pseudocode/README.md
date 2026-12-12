# Lecture 0 — Pseudocode chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **1:04:45 – 1:14:09**
> Previous: [Algorithms](../algorithms/README.md) · Next: [Scratch](../scratch/README.md)

## Overview

An algorithm is the idea; **code** is one implementation of that idea in a language a computer can execute. Before writing code, it helps to write **pseudocode** — a human-readable, English-like version of the steps.

This chapter writes the phone-book binary search as pseudocode, then uses it to introduce the four building blocks of programming: **functions, conditionals, boolean expressions, and loops**. It ends by showing how those ideas travel from raw binary to C to Python through **abstraction** and **compilers**.

---

## 1. What is pseudocode?

- **Pseudocode** is a human-readable description of an algorithm's steps.
- It is **not one formal language**; everyone can develop their own style.
- It uses terse English (or any human language) rather than the strict syntax of a programming language.
- It lets you **think through the logic** before you write code, and later explains your decisions to other people.

> The official notes call pseudocoding "central to one's success in both this class and in computer programming."

---

## 2. The phone-book algorithm in pseudocode

This is the binary-search approach from the previous chapter, written out step by step:

```text
1   Pick up phone book
2   Open to middle of phone book
3   Look at page
4   If person is on page
5       Call person
6   Else if person is earlier in book
7       Open to middle of left half of book
8       Go back to line 3
9   Else if person is later in book
10      Open to middle of right half of book
11      Go back to line 3
12  Else
13      Quit
```

A copy is also in [`code/phonebook_pseudocode.txt`](code/phonebook_pseudocode.txt).

### Why the loop stops

Lines 8 and 11 send us **back to line 3**, which looks like an infinite loop. It is not:

- Each pass **halves** the remaining part of the book.
- The problem gets smaller and smaller.
- Eventually only one page remains, and the person is either on it or not.

### The corner case: the name is missing

Without line 12–13, the algorithm has no defined behavior when the name is not in the book at all. A real program could hang, crash, or do something unpredictable.

The `Else → Quit` branch makes the behavior **well defined**. The lecture connects this to real software freezes and crashes: someone failed to anticipate an uncommon but possible case.

> **Lesson:** think about edge cases — empty input, missing values, the last page — before they become bugs.

---

## 3. The four building blocks

The pseudocode contains the same ideas you will use in Scratch, C, Python, and almost every language.

| Building block | What it is | In the pseudocode |
|---|---|---|
| **Function** | A verb or action that performs a small piece of work | `Pick up`, `Open`, `Look at`, `Call` |
| **Conditional** | A fork in the road; choose a path based on a question | `If`, `Else if`, `Else` |
| **Boolean expression** | A question with a yes/no (true/false) answer | "person is on page", "person is earlier in book" |
| **Loop** | Repetition; going back to an earlier step | "Go back to line 3" |

These are the fundamentals that underlie all of the code in the course.

### Boolean expressions

Named after mathematician **George Boole**, a boolean expression evaluates to **true** or **false** — or, in binary, **1** or **0**. Examples:

- Is the person on this page?
- Is the person earlier in the book?
- Is this number greater than that number?

Conditionals use boolean expressions to decide which branch to take.

---

## 4. From pseudocode to machine code

Computers only understand patterns of zeros and ones. So how does `hello, world` become something a computer can run?

### 4.1 Machine code

A CPU's **instruction set** defines which bit patterns mean which operations:

- add two numbers
- subtract
- multiply
- load data from storage into memory
- store data
- print something to the screen

Companies such as **Intel, AMD, and Nvidia** define these low-level instructions for their hardware. Somewhere inside a binary `hello, world` program are the instruction for "print" and the ASCII codes for `H`, `E`, `L`, `L`, `O`, and the rest — but reading that directly is tedious and error-prone.

### 4.2 C and compilers

A more readable version is C:

```c
#include <stdio.h>

int main(void)
{
    printf("hello, world\n");
}
```

This is still cryptic in places — `#include`, `int main(void)`, curly braces, semicolons — but at least a human can recognize `hello, world`.

A **compiler** is a program that translates one language into another. It converts C into the machine code the CPU can execute. The first compilers were an enormous act of abstraction: instead of writing raw bit patterns, programmers could write in a higher-level language.

### 4.3 Python and layers of abstraction

C is fundamental, but it becomes verbose. Learning C will also prepare you for Python and other languages. Python lets you write:

```python
print("hello, world")
```

Python itself is implemented in C (a simplification the lecture calls a "white lie"), and that C is compiled down toward machine code. Each layer hides the layer below:

```
machine code  →  C  →  Python  →  libraries and APIs (e.g., OpenAI)
```

This is **abstraction**: standing on the shoulders of others. You can use a chatbot API without implementing the neural network, just as you can use `print` without writing the CPU instruction that draws the letters.

---

## 5. Why pseudocode matters

1. **It forces clarity.** You cannot hand-wave a missing branch when you write the steps down.
2. **It exposes edge cases.** The missing-name case became obvious only when the algorithm was written out.
3. **It is language-independent.** The same pseudocode can become Scratch, C, or Python.
4. **It communicates.** Teammates can review the logic before anyone debugs syntax.

---

## 6. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Pseudocode** | A human-readable, English-like description of an algorithm. |
| **Function** | A named action or procedure that performs a piece of work. |
| **Conditional** | A control structure that chooses a branch based on a condition (`if` / `else`). |
| **Boolean expression** | An expression that is either true or false (yes/no, 1/0). |
| **Loop** | Repetition of steps, often by jumping back to an earlier line. |
| **Edge case** | An uncommon but valid input that can break an algorithm if unhandled. |
| **Machine code** | The binary instructions a CPU executes directly. |
| **Instruction set** | The set of operations a particular CPU understands. |
| **Compiler** | A program that translates source code into another language, often machine code. |
| **Abstraction** | Hiding lower-level details behind a simpler interface. |
| **Syntax** | The strict grammar of a programming language. |

---

## 7. Key takeaways

1. **Pseudocode** is English-like steps for an algorithm — precise enough to expose logic and edge cases, free of a language's syntax.
2. The four building blocks are **functions, conditionals, boolean expressions, and loops**.
3. A loop is safe only if the problem shrinks or a condition eventually stops it.
4. Always handle the **corner cases**, such as a missing name, so behavior is defined.
5. Computers execute **machine code**; **compilers** translate higher-level languages into it.
6. **Abstraction** lets us build C on machine code, Python on C, and modern libraries on Python.

## What's next

- **[Scratch](../scratch/README.md)** (1:14:09) — a visual programming language where these building blocks become drag-and-drop blocks.
- Then Hello World, Hello You, Meow/loops/abstraction, conditionals, Oscartime, and Ivy's Hardest Game.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
