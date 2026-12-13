# Lecture 0 — Conditionals chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **1:37:55 – 1:40:05**
> Previous: [Abstractions](../abstractions/README.md) · Next: [Oscartime](../oscartime/README.md) (1:40:05)

## Start here: petting the cat

A program that runs straight through does exactly one thing, once. Real programs need to **react**: if the mouse is here, do this; if the score is high enough, do that.

This chapter makes the cat respond to the mouse. Move the pointer over the cat, and it meows. Move away, and it stops. The program is a first taste of **conditionals** — code that runs only when a question answers **yes**.

It also contains a classic bug. The version without a loop looks right, but it fails for a reason that will follow you into every language: **the computer checks once, and it checks too early.**

---

## 1. The goal

We want this behavior:

> Whenever the mouse pointer touches the cat, meow.

In Scratch, that becomes:

```scratch
when green flag clicked
forever
    if <touching [mouse-pointer v]?> then
        play sound [Meow] until done
```

Read it in plain English:

> When the green flag is clicked, do this forever: if the cat is touching the mouse pointer, play the meow sound.

Run it. Move the pointer over the cat and it meows — like petting a cat. Hold the pointer there and it keeps meowing, because the loop keeps checking and the answer keeps being yes.

![A flowchart of the forever loop and the if fork: touching mouse pointer? yes leads to play sound, no skips the body; beside it, one-check versus forever timelines](visuals/conditional_fork.svg)

*A conditional decides once per check. The loop decides how often to check.*

---

## 2. The three new pieces

| Block | Category | Role |
|---|---|---|
| `forever` | Control (orange) | Repeats its body endlessly. |
| `if <...> then` | Control (orange) | Runs its body only when the condition is true. |
| `touching [mouse-pointer v]?` | Sensing (light blue) | A boolean question: true or false. |
| `play sound [Meow] until done` | Sound (pink) | The side effect. |

The event block is the same one from Hello, World.

### The `if` block

An **`if`** is a fork in the road:

- If the condition is **true**, run the blocks inside.
- If the condition is **false**, skip them and continue below.

The condition plugs into the hexagonal notch at the top of the `if`. Only a **boolean** — a true/false value — fits there. You cannot plug in a number or a word; Scratch enforces the types by shape.

### The `forever` block

A **`forever`** loop is a C-shaped block that repeats its body **without end**. Unlike `repeat (3)`, it has no counter and no exit. It runs until the red stop sign or the script is stopped some other way.

For this program, "forever" is exactly right. The cat should keep listening for the mouse for as long as the program runs.

---

## 3. What is a boolean expression?

A **boolean expression** is a question with exactly two possible answers: **true** or **false**. In Scratch, boolean blocks have pointed ends and fit into hexagonal slots.

Examples:

- `touching [mouse-pointer]?` — is this sprite touching the pointer?
- `touching [edge]?` — is it touching the edge of the stage?
- `key [space] pressed?` — is the space bar down?
- `(score) > (10)` — is the score greater than ten?
- `not <touching [edge]?>` — invert the answer.

The lecture calls `touching mouse pointer?` a "very angled puzzle piece." The angles are the visual cue that this block **reports a boolean**, not a number or a string.

> **A condition is not a command.** It does not *do* anything. It only answers a question. The `if` block decides what to do with that answer.

---

## 4. The bug: forgetting `forever`

Here is the tempting simpler version:

```scratch
when green flag clicked
if <touching [mouse-pointer v]?> then
    play sound [Meow] until done
```

Click the green flag. Now move the mouse over the cat.

**Nothing happens.**

This surprises almost everyone. The blocks look correct. The `if` is there, the condition is there, the sound is there. Why doesn't it meow when you pet the cat?

### What the computer actually did

Trace the script in order:

1. You click the green flag.
2. The script starts.
3. It evaluates `touching mouse pointer?` **once**, at that instant.
4. At that instant, your pointer is probably not on the cat. The answer is **false**.
5. The `if` body is skipped.
6. The script ends.

By the time you move the pointer onto the cat, the program is already over. It is not watching anymore.

This is not a syntax error or a crash. The program did exactly what it was told. The problem is that **what it was told is not what you meant**. You meant "whenever," and the code says "once, right now."

> **The lecture's phrasing:** the program is "so darn fast" that it already ran through the sequence before you could move the mouse.

### The fix

Wrap the `if` in `forever`:

```scratch
when green flag clicked
forever
    if <touching [mouse-pointer v]?> then
        play sound [Meow] until done
```

Now the condition is evaluated again and again, for as long as the program runs. The moment the answer becomes true, the body runs. The moment it becomes false, the body is skipped, and the loop keeps checking.

This repeated checking is called **polling**. The program is constantly asking: *"Now? ... Now? ... Now?"*

---

## 5. Watch the loop check

The animation below shows the same program with the condition made visible. The pointer approaches, the check stays false, then turns true when it reaches the cat, and the meow fires. When the pointer leaves, the check returns to false and the sound stops.

![An animation of a pointer approaching a cat, with a forever loop repeatedly checking touching mouse pointer, turning true and meowing on contact, then false again](visuals/pet_cat.gif)

*Checks 1–5 are false. Check 6 is true, so the body runs. The loop never stops checking.*

Notice:

- The **checks counter** keeps rising. The loop does not sleep between checks; it runs as fast as Scratch allows.
- The **condition chip** flips between NO and YES. That value is the boolean.
- The **`if` body only runs on YES**. On NO, the loop immediately starts the next check.
- The script stays **highlighted** while it runs. A `forever` loop never finishes, so the script is always active.

This is the **event loop** pattern in miniature. A game, a web server, and a chat app all spend most of their time waiting for a condition to become true, then reacting.

---

## 6. A debugging habit

When a program misbehaves, the official notes suggest a short checklist:

- What is the **specific problem** right now?
- What **is** working?
- What is **not** working?
- Walk through the steps out loud.

Apply it here:

| Question | Answer |
|---|---|
| Specific problem? | The cat does not meow when petted. |
| What works? | The `if`, the condition, and the sound all work in isolation. |
| What does not? | The condition is never re-checked after the flag click. |
| Fix? | Put the `if` inside `forever`. |

This is more useful than staring at the blocks and hoping. Name the symptom, isolate the cause, change one thing, run again.

> **Debugging is not proofreading.** The code can be spelled perfectly and still do the wrong thing. You debug by comparing what the program *does* with what you *meant*.

---

## 7. Variations

### `if ... then ... else`

Scratch also has a two-branch `if`:

```scratch
if <touching [mouse-pointer v]?> then
    say [that tickles!]
else
    say [come closer...]
```

Exactly one branch runs. The **else** branch is not "otherwise do nothing" — it is the path taken when the condition is false.

### Checking the keyboard

```scratch
forever
    if <key [space v] pressed?> then
        play sound [Meow] until done
```

Same shape, different boolean. The condition does not have to involve the mouse.

### Video sensing

The official notes show a camera-driven event:

```scratch
when video motion > (10)
    play sound [Meow] until done
```

This uses the **Video Sensing** extension and a webcam. When Scratch detects motion above a threshold, the hat block fires. It is an **event**, not a polled `if`, but the idea is the same: a condition triggers a side effect. It also raises an obvious privacy question — a program that watches through your camera should be added deliberately, not by accident.

---

## 8. Conditionals everywhere

The shape you just built reappears in every language:

```text
Scratch:   if <condition> then { ... }
Pseudocode: if condition then
C:         if (condition) { ... }
Python:    if condition:
```

The syntax changes. The semantics do not: evaluate a boolean, choose a branch, continue.

The same is true of loops. `forever` is Scratch's infinite loop. In C it might be `while (true)`, and in Python `while True:`. The words differ; the control flow is identical.

---

## 9. Common confusions

| Confusion | The fix |
|---|---|
| "The `if` should react whenever I touch the cat." | The `if` runs when the **script reaches it**. Without a loop, that happens once. |
| "The program is broken because nothing happens." | It ran correctly and finished before you moved the mouse. Add `forever`. |
| "`forever` means the `if` is always true." | `forever` repeats the **check**. The condition can be true or false each pass. |
| "The condition is a command." | It is a **question** that returns true or false. The `if` acts on the answer. |
| "`if` and `if/else` are the same." | `if` may do nothing on false; `if/else` always runs exactly one branch. |
| "Polling is wasteful; events are always better." | Polling is simple and predictable. Events are efficient but can miss state. Both are tools. |
| "A highlighted script means it crashed." | Scratch highlights **running** scripts. A `forever` loop stays highlighted by design. |

---

## 10. Check yourself

**1.** What does an `if` block do when its condition is false?

<details>
<summary>Answer</summary>

It **skips its body** and continues with the blocks below it. With an `if/else`, it would run the **else** branch instead.

</details>

**2.** What is a boolean expression? Give two examples.

<details>
<summary>Answer</summary>

An expression that evaluates to **true or false**. Examples: `touching mouse pointer?`, `key space pressed?`, `score > 10`.

</details>

**3.** Why does the version without `forever` fail?

<details>
<summary>Answer</summary>

It checks the condition **once**, immediately after the green flag is clicked. The pointer is not on the cat at that instant, so the body is skipped and the script ends. It never checks again.

</details>

**4.** What does `forever` change about the program?

<details>
<summary>Answer</summary>

It makes the script **re-check the condition continuously**, so the cat reacts whenever the pointer arrives — not only at the instant the flag was clicked.

</details>

**5.** What is polling?

<details>
<summary>Answer</summary>

Repeatedly checking a condition — asking "now? now? now?" — until it becomes true or the program stops.

</details>

**6.** Why does the script stay highlighted while it runs?

<details>
<summary>Answer</summary>

Because `forever` **never finishes**. Scratch highlights active scripts, and this one is active for as long as the project runs.

</details>

**7.** What is the difference between `if` and `if/else`?

<details>
<summary>Answer</summary>

`if` runs its body only when the condition is true, and otherwise does nothing. `if/else` runs **exactly one** of two branches: the `if` body when true, the `else` body when false.

</details>

**8.** How would you make the cat meow when the **space bar** is pressed instead of the mouse?

<details>
<summary>Answer</summary>

Replace the condition with `key [space] pressed?` inside the same `forever` loop:

```scratch
forever
    if <key [space v] pressed?> then
        play sound [Meow] until done
```

</details>

---

## 11. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Conditional** | A control structure that runs code only when a condition is true. |
| **`if ... then`** | Scratch's basic conditional block. |
| **`if ... then ... else`** | A two-branch conditional: one branch for true, one for false. |
| **Condition** | The true/false question a conditional checks. |
| **Boolean expression** | An expression that evaluates to true or false. |
| **Boolean reporter** | A block that returns a boolean, such as `touching ...?`. |
| **`forever`** | A loop that repeats its body endlessly. |
| **Polling** | Repeatedly checking a condition. |
| **`touching ...?`** | A Sensing boolean that reports whether a sprite touches something. |
| **Video sensing** | Using a camera feed as input to a program. |
| **Debugging** | Finding and fixing the cause of incorrect behavior. |
| **Event loop** | A repeating cycle that checks for conditions or events and reacts. |

---

## 12. Key takeaways

1. An **`if`** runs its body only when its condition is true.
2. A **boolean expression** answers a yes/no question.
3. A **`forever`** loop keeps checking, so the program can react **over time**.
4. Without the loop, the condition is evaluated once — usually before the user is ready.
5. The code can be correct line by line and still fail because of **when** it runs.
6. Debug by naming the symptom, isolating the cause, and changing one thing at a time.
7. The same conditional and loop ideas appear in pseudocode, C, Python, and Scratch.

## What's next

- **[Oscartime](../oscartime/README.md)** (1:40:05) — costumes, falling sprites, collision detection, a score variable, and a full game built from these pieces.
- Then Ivy's Hardest Game.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
