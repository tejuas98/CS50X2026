# Lecture 0 — Conditionals chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **1:37:55 – 1:40:05**
> Previous: [Abstractions](../abstractions/README.md) · Next: [Oscartime](../oscartime/README.md)

## Overview

This chapter makes the cat react to the mouse: move the pointer over the cat, and it meows. The program introduces **conditionals** — `if` blocks that run only when a condition is true — and shows why a **`forever` loop** is needed to keep checking.

It is also a lesson in debugging: the version without `forever` looks correct but fails because the condition is checked only once, at the instant the green flag is clicked.

---

## 1. The goal: pet the cat

```scratch
when green flag clicked
forever
    if <touching [mouse-pointer v]?> then
        play sound [Meow v] until done
```

Read it in English:

> Forever, check whether the cat is touching the mouse pointer. If it is, play the meow sound.

Move the mouse over the cat and it meows — like petting a cat. Leave the pointer there and it keeps meowing, because the `forever` loop keeps rechecking.

---

## 2. The pieces

| Block | Category | Role |
|---|---|---|
| `when green flag clicked` | Events | Starts the script. |
| `forever` | Control | Repeats its body endlessly. |
| `if <...> then` | Control | Runs its body only when the condition is true. |
| `touching [mouse-pointer v]?` | Sensing | A **boolean expression**: true or false. |
| `play sound [Meow v] until done` | Sound | The side effect. |

### Conditionals

A **conditional** is a fork in the road:

- If the condition is **true**, run the blocks inside.
- If it is **false**, skip them.

In Scratch, the condition is a hexagonal **boolean** slot. In pseudocode, this was `If person is on page`; in C, it will be `if (...) { ... }`.

### Boolean expressions

A **boolean expression** evaluates to **true** or **false** (yes/no, 1/0). Examples:

- Is the cat touching the mouse pointer?
- Is the score greater than 10?
- Is the up arrow pressed?

The `touching ...?` block is a boolean reporter; it plugs into the hexagonal slot of the `if`.

---

## 3. The bug: no `forever`

A tempting simpler version is:

```scratch
when green flag clicked
if <touching [mouse-pointer v]?> then
    play sound [Meow v] until done
```

Click the green flag, then move the mouse over the cat: **nothing happens**.

Why?

- The script runs **once**, immediately after the green flag is clicked.
- At that instant, the mouse is probably not touching the cat.
- The condition is false, so the `if` body is skipped.
- The script is already finished; it never checks again.

The `forever` loop is what makes the program keep **polling** the condition. Without it, the program is too fast for the human.

> This is a timing/logic bug: the code does exactly what it says, but it does not do what you meant.

---

## 4. Debugging mindset

The official notes offer a practical checklist for when a program misbehaves:

- What is the **specific problem** right now?
- What **is** working?
- What is **not** working?
- Talk yourself through the steps; programming is often trial and error.

In this case:

- Working: the `if` and the sound.
- Not working: the condition is never re-evaluated.
- Fix: wrap the `if` in `forever`.

---

## 5. Video sensing (from the official notes)

The official notes also show a camera-based trigger:

```scratch
when video motion > (10)
    play sound [Meow v] until done
```

This is an **event** driven by the camera: when Scratch detects motion above a threshold, it meows. It requires a webcam and the video sensing extension, and it raises privacy questions — but it is another example of a condition/event triggering a side effect.

---

## 6. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Conditional** | A control structure that runs code only when a condition is true. |
| **`if ... then`** | Scratch's basic conditional block. |
| **Condition** | The true/false question a conditional checks. |
| **Boolean expression** | An expression that evaluates to true or false. |
| **`forever`** | A loop that repeats its body endlessly. |
| **Polling** | Repeatedly checking a condition. |
| **`touching ...?`** | A Sensing boolean that reports whether a sprite touches something. |
| **Video sensing** | Using a camera feed as input to a program. |
| **Event-driven** | A program whose behavior is triggered by events. |
| **Debugging** | Finding and fixing the cause of incorrect behavior. |

---

## 7. Key takeaways

1. An **`if`** block runs its body only when its condition is true.
2. A **boolean expression** answers a yes/no question.
3. A **`forever`** loop is needed to keep checking a condition over time.
4. Without the loop, the condition is evaluated once — often before the user is ready.
5. Debug by isolating what works, what does not, and what the program is actually doing.
6. The same conditional idea appears in pseudocode, C, Python, and Scratch.

## What's next

- **[Oscartime](../oscartime/README.md)** (1:40:05) — costumes, falling sprites, collision detection, custom blocks, and a score variable.
- Then Ivy's Hardest Game.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
