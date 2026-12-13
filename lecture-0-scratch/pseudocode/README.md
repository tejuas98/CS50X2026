# Lecture 0 — Pseudocode chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **1:04:45 – 1:14:09**
> Previous: [Algorithms](../algorithms/README.md) · Next: [Scratch](../scratch/README.md) (1:14:09)

## Start here: write the recipe before the code

An **algorithm** is the idea. **Code** is that idea written in a language a computer can execute.

Between those two things there is a useful middle step: **pseudocode**. It is a human-readable version of the algorithm, written in terse English rather than the strict syntax of a programming language.

Pseudocode is not one official format. The lecture is explicit about this: every person develops their own style. What matters is that the steps are **precise enough to follow**, and that a reader can see the logic without getting distracted by semicolons, curly braces, or indentation rules.

Think of it as a recipe. A recipe is not the meal, and it is not written in the language of the stove. It is a clear set of instructions that a cook — or, eventually, a computer — can carry out.

This chapter writes the phone-book binary search as pseudocode, then uses that one example to introduce the four building blocks behind every program you will write in CS50: **functions, conditionals, boolean expressions, and loops**.

---

## 1. The phone book, in 13 lines

Here is the binary-search algorithm from the previous chapter, written out step by step.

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

![The 13-line phone-book pseudocode with functions in blue, conditionals in purple, boolean expressions in green, and loops in orange](visuals/pseudocode_anatomy.svg)

*Color is not part of the pseudocode. It is here to show that four different ideas are mixed together in the same 13 lines.*

Read it the way a computer would: start at line 1 and move down, one line at a time.

- **Lines 1–3** get the book and open it to the middle.
- **Line 4** asks a question. If the answer is yes, line 5 makes the call, and the job is done.
- **Line 6** asks a different question. If the person comes earlier in the alphabet, line 7 opens the middle of the left half. Then line 8 sends us **back to line 3**.
- **Line 9** handles the opposite case: the person comes later, so line 10 opens the middle of the right half, and line 11 goes back to line 3.
- **Line 12** is the remaining possibility. If none of the questions was true, line 13 quits.

### Why doesn't it loop forever?

"Go back to line 3" looks like an infinite loop. It is not, because something changes each time: the search range gets **smaller**.

- First pass: about 1,000 pages remain.
- Next pass: about 500.
- Then 250, 125, 63, and so on.

Eventually only one page is left. If the person is there, line 4 succeeds. If not, the final `Else` quits. The loop terminates because the problem is shrinking, not because the program counts passes.

This is the same reason binary search is fast. The loop is not doing the same amount of work each time; it is doing **half** as much work each time.

### The case everyone forgets

What if John Harvard is **not in the phone book at all**?

Without the final `Else`, the program would keep opening halves and going back to line 3 forever. There would be no page left to check, but no instruction telling the program to stop. The lecture calls this a **corner case** — an uncommon but possible situation that the programmer failed to anticipate.

That is why line 12 exists:

```text
Else
    Quit
```

Now the program has **defined behavior** for every input: found, earlier, later, or not present. This is not a small detail. The lecture points out that when a phone or laptop freezes, spins a beach ball, or reboots unexpectedly, a human somewhere probably forgot a case like this. The computer did exactly what it was told — and what it was told did not cover the situation.

Precision is the whole job. Pseudocode is where you notice the missing case **before** you spend time debugging it in code.

---

## 2. The four building blocks

The lecture names the ideas highlighted in the phone-book program. They appear in Scratch, in C, in Python, and in almost every other language.

### Functions

A **function** is a verb — an action that gets a small piece of work done.

In the phone book: *pick up*, *open*, *look*, *call*, *quit*.

Functions let you name a job and then use the name instead of repeating the details. `Open to middle of phone book` is a function. You do not care, at this level, how the book opens; you care that it does.

### Conditionals

A **conditional** is a fork in the road: *if this, do that; otherwise, do something else.*

In the phone book: `If`, `Else if`, `Else`.

A conditional chooses **one** path. When line 4 is true, the program calls the person and does not also execute the `Else if` branches. When line 6 is true, it opens the left half and skips the right-half branch. The final `Else` catches everything that did not match.

### Boolean expressions

A **boolean expression** is a question with a yes/no — true/false — answer. It is named after the mathematician George Boole.

In the phone book: *Is the person on this page? Is the person earlier in the book? Is the person later?*

Every `If` and `Else if` needs one. If the question cannot be answered yes or no, the computer cannot decide which branch to take.

> A boolean is a **binary** state: true or false, yes or no, 1 or 0. That is the same on/off idea that underlies the bits from the beginning of the lecture.

### Loops

A **loop** is behavior that repeats.

In the phone book: `Go back to line 3`.

A loop needs a reason to stop. Here, the reason is that each pass halves the remaining pages, so the search space eventually reaches one page. In other programs, the reason might be a counter reaching a limit, a user quitting, or a file ending.

![An animation cycling through functions, conditionals, boolean expressions, and loops, highlighting the matching lines in the phone-book pseudocode](visuals/building_blocks.gif)

*The same 13 lines contain all four ideas. The labels change; the program does not.*

These four constructs are the vocabulary of programming. Syntax changes between languages. The need for actions, decisions, yes/no questions, and repetition does not.

---

## 3. From zeros and ones to `hello, world`

Pseudocode is for humans. Eventually the instructions have to become bits.

The lecture shows a screen full of zeros and ones and asks what the program does. The answer: it prints **`hello, world`**. That is possible because computers standardize **instructions**, not just data.

Companies such as Intel, AMD, and Nvidia decide which bit patterns mean:

- add two numbers
- subtract
- multiply
- load data from disk into memory
- store data somewhere else
- print something to the screen

Somewhere in that binary program is a pattern meaning **print**, and somewhere else are the ASCII codes for `H`, `E`, `L`, `L`, `O`, and the rest. The bits do not announce their meaning. The **instruction set** and the **data encoding** supply it.

### The same program in C

Here is the same idea in C, the language CS50 uses for the first several weeks:

```c
#include <stdio.h>

int main(void)
{
    printf("hello, world\n");
}
```

To a new programmer, this looks like clutter: `#include`, `int main(void)`, curly braces, `\n`. But the important part is visible even if the details are not:

```c
printf("hello, world\n");
```

`printf` is a function. `"hello, world\n"` is the text to print. The rest is scaffolding that C requires before it will run the function.

### The same program in Python

Later in the course, the same job takes one line:

```python
print("hello, world")
```

That is not because Python is "better." It is because someone wrote software that hides more of the lower-level details.

### Compilers and abstraction

A **compiler** is a program that translates one language into another.

The first compiler let programmers write something more readable than raw zeros and ones, and translated it into the instructions the machine understands. C came later, with its own compiler. Python is a further layer: the lecture calls the common description a **white lie**, because Python is typically translated to an intermediate form or to C rather than straight to machine code. The direction is the same, though — each layer translates downward.

This is **abstraction**:

```text
zeros and ones  →  C  →  Python  →  libraries  →  the apps you use
```

At every level, someone solved a hard problem once, then gave everyone else a simpler interface. You do not need to know how `printf` draws pixels on a screen to print a greeting. You only need to know how to call it.

The lecture's closing image is standing on the shoulders of others. You are not starting from switches and wire. You are starting from building blocks that earlier programmers assembled — and your job is to learn how to **use and combine** them.

---

## 4. Why pseudocode is worth the effort

Pseudocode feels like extra work because it is not executable. The computer cannot run it. So why bother?

1. **It separates thinking from syntax.** You can get the logic right without fighting a compiler.
2. **It exposes missing cases.** The forgotten `Else` is easy to spot in English and expensive to discover in production.
3. **It is language-independent.** The same pseudocode can become C, Python, JavaScript, or Scratch.
4. **It communicates.** Another person can review your plan before you write a thousand lines of code.

The lecture's phone-book program is a good example of the payoff. In 13 lines, you can see the search strategy, the loop, the three outcomes, and the corner case. No semicolon hides any of it.

---

## 5. Common confusions

| Confusion | The fix |
|---|---|
| "Pseudocode is a programming language." | It is an **informal, human-readable** description. There is no standard syntax and no compiler. |
| "The computer runs pseudocode." | It does not. Pseudocode is for **people**; code is for the machine. |
| "`Go back to line 3` means the program is stuck." | It repeats, but the search range **halves** each pass, so it terminates. |
| "A boolean expression can have three answers." | It has **two**: true or false. That is why it maps to 1 and 0. |
| "`Else if` runs after a true `If`." | No. The chain chooses **one** branch; the first true condition wins. |
| "The final `Else` is optional." | It handles the **not-found** case. Without it, the program can loop forever. |
| "Python runs directly on the CPU." | Usually it is translated through intermediate layers. The lecture calls the simple story a white lie. |
| "A compiler is the same as an interpreter." | Both translate, but a compiler usually translates ahead of time; an interpreter works as the program runs. |

---

## 6. Check yourself

**1.** What is pseudocode?

<details>
<summary>Answer</summary>

A **human-readable, English-like description** of an algorithm's steps. It is not a formal language and is not executed by the computer.

</details>

**2.** Why does `Go back to line 3` not create an infinite loop?

<details>
<summary>Answer</summary>

Each pass searches a **smaller range** — the book is halved every time. Eventually one page remains, and the program either finds the person or reaches the final `Else` and quits.

</details>

**3.** What happens if the phone book does not contain the name and there is no final `Else`?

<details>
<summary>Answer</summary>

The program can keep halving and going back to line 3 with no stopping condition — an infinite loop. The `Else / Quit` gives it **defined behavior** for the not-found case.

</details>

**4.** Name the four building blocks and give the phone-book example of each.

<details>
<summary>Answer</summary>

- **Functions:** pick up, open, look, call, quit.
- **Conditionals:** `If`, `Else if`, `Else`.
- **Boolean expressions:** "Is the person on the page?", "Earlier?", "Later?"
- **Loops:** `Go back to line 3`.

</details>

**5.** What is a boolean expression, and why does it only need two possible answers?

<details>
<summary>Answer</summary>

A question with a **yes/no (true/false)** answer. A computer chooses between two branches, so two states are enough — the same binary idea as 1 and 0.

</details>

**6.** What does a compiler do?

<details>
<summary>Answer</summary>

It **translates one language into another** — for example, C into the machine instructions the CPU can execute.

</details>

**7.** Why can the same algorithm be written in C, Python, and Scratch?

<details>
<summary>Answer</summary>

Because the **algorithm is the idea**, independent of syntax. Each language is a different way of expressing the same steps, and abstraction hides the lower-level translation.

</details>

---

## 7. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Pseudocode** | A human-readable, informal description of an algorithm's steps. |
| **Function** | A named action that performs a small piece of work. |
| **Conditional** | A fork in the road: `if` / `else if` / `else`. |
| **Boolean expression** | A question with a true/false (yes/no) answer. |
| **Boolean** | A value that is either true or false; named after George Boole. |
| **Loop** | Repeated behavior, with some condition that eventually stops it. |
| **Corner case** | An uncommon but possible input or situation that must still be handled. |
| **Defined behavior** | A specified result for every possible input, including edge cases. |
| **Instruction set** | The agreed bit patterns that mean specific operations for a CPU. |
| **Compiler** | A program that translates one language into another. |
| **Abstraction** | Hiding lower-level details behind a simpler interface. |
| **`hello, world`** | The traditional first program: print a short greeting. |

---

## 8. Key takeaways

1. **Pseudocode is the bridge between an algorithm and code** — precise English, no syntax requirements.
2. The phone-book program is only **13 lines**, but it contains all four building blocks.
3. **Functions** are verbs, **conditionals** are forks, **boolean expressions** are yes/no questions, and **loops** repeat.
4. A loop needs a **terminating condition**. Here, the search range halves until one page remains.
5. Always handle the **corner case**. The final `Else / Quit` is what makes the program correct when the name is missing.
6. Computers standardize **instructions** as well as data; a compiler translates readable code into those instructions.
7. **Abstraction** lets each generation build on the last: bits → C → Python → libraries → applications.

## 9. Revision card

A one-screen summary for revision. No exercises — just the method and the facts worth remembering.

### The method

1. Write each action as a plain-English line: pick up, open, look, call.
2. Use `If`, `Else if`, `Else` for each fork; the first true branch wins.
3. Make every question answerable yes or no.
4. Use `Go back to line 3` for repetition, and add the final `Else` for not found.

```text
4   If person is on page
5       Call person
6   Else if person is earlier in book
7       Open to middle of left half of book
8       Go back to line 3
```

### Rules to remember

| Idea | Value |
|---|---|
| Pseudocode | Human-readable steps; the computer cannot run it |
| Phone-book program | 13 lines |
| Four building blocks | functions, conditionals, boolean expressions, loops |
| Boolean answers | 2: true or false, like 1 and 0 |
| A loop needs | something that shrinks or stops it |
| Missing final `Else` | can loop forever on a missing name |
| `hello, world` in Python | one `print` line |
| Compiler | translates one language into another |

### The one sentence

> Write the steps in plain English first; if you cannot say it clearly, you cannot code it clearly.

## What's next

- **[Scratch](../scratch/README.md)** (1:14:09) — a graphical programming environment where these same building blocks are drag-and-drop puzzle pieces.
- Then [Hello World](../scratch/hello-world/README.md) and the rest of the Scratch projects.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
