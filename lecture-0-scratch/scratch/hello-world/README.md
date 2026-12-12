# Lecture 0 — Hello, World chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **1:18:15 – 1:21:21**
> Previous: [Scratch](../README.md) · Next: [Hello, You](../hello-you/README.md) (1:21:21)

## Start here: the smallest real program

Every programming course begins with the same tiny program: make the computer say **hello, world**.

It is a tradition, but it is not a throwaway. In two Scratch blocks, you can see the entire model the course has been building:

- an **event** that starts the program
- a **function** that does the work
- an **argument** that supplies the input
- a **side effect** that appears on the screen

![A two-block Scratch stack with numbered callouts for the event, function, argument, and side effect](visuals/hello_stack.svg)

*Two blocks. Four ideas. This is the smallest complete program in the course.*

---

## 1. Build it, block by block

Open a new project at <https://scratch.mit.edu> and follow along.

### Step 1 — Find the event block

The palette groups blocks by color. The **Events** category is yellow. Inside it is the block that starts almost every Scratch project:

```text
when green flag clicked
```

Drag it into the **programming area**. It does not matter exactly where you drop it, as long as it is somewhere in the middle workspace.

This is a **hat block**: it has a rounded top and no notch above it, because nothing can connect on top. It is the beginning of a script.

### Step 2 — Find the say block

The **Looks** category is purple. Drag out the block that says:

```text
say [Hello!]
```

When you bring it near the event block, the two pieces become **magnetic**. The bump on the bottom of the hat block fits the notch on top of the `say` block, so they snap together:

```text
when green flag clicked
say [Hello!]
```

### Step 3 — Change the argument

The white oval containing `Hello!` is **editable**. Click it, delete the default text, and type:

```text
hello, world!
```

That oval is the **argument** — the input that tells the `say` function what to say.

### Step 4 — Run it

Click the **green flag** above the stage.

The cat opens a speech bubble containing your message. That bubble is the **output**, and it is a **side effect**: something visible that happens because a function ran.

To clear it, click the **red stop sign**.

![Clicking the green flag makes the cat say hello, world; changing the argument and running again changes the message](visuals/hello_run.gif)

*The event fires, the function runs, and the bubble appears. Change the input, and the output changes.*

---

## 2. The two blocks, in detail

### `when green flag clicked` — the event

An **event** is a trigger: something that happens while the program is running and causes a script to start.

In Scratch, the green flag is the standard "go" signal. The red stop sign is the standard "stop" signal. The lecture compares them to traffic lights, and the analogy is exact:

- **green flag** → run the scripts that begin with this hat block
- **red stop sign** → stop every running script

A script with no hat block will not run on its own. The hat is what connects your code to the world.

### `say` — the function

A **function** is a named action that performs a piece of work.

`say` is a function written by the people at MIT who built Scratch. You did not implement it. You do not know how it draws a speech bubble, wraps the text, or positions the tail. You only need to know its **name**, what **input** it expects, and what **effect** it produces.

That is **abstraction**: someone solved the hard problem once, and everyone else gets a simple interface.

The lecture puts it precisely:

> A function is a piece of functionality implemented in code, which in turn implements an algorithm.

The algorithm is the idea — "display this text in a bubble." The function is that idea made executable.

---

## 3. Arguments: the input that changes the output

The white oval is not decoration. It is a **parameter slot**, and the value you put inside is the **argument**.

- **Argument** and **parameter** are often used interchangeably in introductory explanations. Technically, a parameter is the slot in the function's definition; an argument is the value you pass in. In Scratch, you can think of the oval as the slot and the text as the value.
- The oval shape is a clue: this block expects a **value**, not another stack of blocks.
- Change the value, and the function's behavior changes without changing the function itself.

Try it:

| Argument | What the cat says |
|---|---|
| `hello, world!` | hello, world! |
| `hello, David!` | hello, David! |
| `hello, CS50!` | hello, CS50! |
| `42` | 42 |

The `say` function is the same every time. Only the input changes.

> **Why does the message stay on screen?** Because `say` displays the bubble and leaves it there. Nothing in the script says "hide it" or "wait." The bubble remains until another `say` replaces it or the red stop sign clears it. The lecture points this out: the cat looks "stuck" because the program never told it to stop saying the message.

---

## 4. Input → black box → output

The course keeps returning to one model of problem solving:

```text
input  →  algorithm (black box)  →  output
```

The hello-world program fits it exactly.

| Part of the model | In this program |
|---|---|
| **Input** | `hello, world!` typed into the white oval |
| **Algorithm / black box** | The `say` function, implemented by MIT |
| **Output** | The speech bubble on the stage |

The output is a **side effect**, not a **return value**.

- A **side effect** is something a human can see or hear: a bubble, a sound, a color change.
- A **return value** is something the **code** can use: a number, a string, a true/false answer.

`say` produces a side effect. The next chapter, Hello, You, introduces a block that produces a **return value** — the user's answer — which the program can then use as input to another function.

---

## 5. What happens when you click the flag

It helps to trace the program in order, the way the computer does.

1. You click the green flag.
2. Scratch looks for scripts that begin with `when green flag clicked`.
3. It runs the blocks underneath, from top to bottom.
4. The `say` function receives the argument `hello, world!`.
5. `say` draws a speech bubble on the stage.
6. The script ends. The bubble stays visible until something replaces or clears it.

There is no loop here, so the script runs **once**. There is no `wait`, so it happens immediately. If you click the flag again, the same thing happens again.

This is the **event-driven** model: the program sits idle until an event fires, then responds. Most of the software you use works this way — a tap, a click, a keypress, a timer.

---

## 6. Why this tiny program matters

1. **It is complete.** Input, processing, and output are all present, even in two blocks.
2. **It introduces the event model.** Programs do not usually run from top to bottom once and exit; they wait for something to happen.
3. **It makes the function/argument distinction concrete.** `say` is the function; the oval is the input.
4. **It demonstrates abstraction.** You use a block someone else wrote and do not need to understand its internals.
5. **It is the template for everything else.** Replace `say` with `move`, `play sound`, or `ask`, and the same structure remains: event → function → effect.

The lecture's chatbot demo is the same pattern at a much larger scale. A chatbot API is a function: you give it a message (input), it runs a model (algorithm), and it returns a response (output). The vocabulary changes; the shape does not.

---

## 7. Common confusions

| Confusion | The fix |
|---|---|
| "The green flag is just a decoration." | It is the **event** that starts scripts beginning with `when green flag clicked`. |
| "`say` is a variable." | It is a **function** — an action. The white oval is its argument. |
| "The argument is the function." | The function is `say`; the argument is the **value** inside the oval. |
| "The speech bubble is a return value." | It is a **side effect** — something visible to a human, not a value handed back to code. |
| "The script stops the bubble automatically." | It does not. The bubble stays until another `say` or the **stop sign**. |
| "You have to write the `say` function yourself." | No. MIT implemented it; you **use** it. That is abstraction. |
| "Hello, world is a pointless tradition." | It is the smallest program that exercises **event, function, input, and output** together. |

---

## 8. Check yourself

**1.** Which block starts the script, and what category is it in?

<details>
<summary>Answer</summary>

`when green flag clicked`, from the **Events** category (yellow). It is a **hat block**.

</details>

**2.** What is the function in this program, and who wrote it?

<details>
<summary>Answer</summary>

The **`say`** block, from the Looks category. It was implemented by the people who built Scratch at MIT.

</details>

**3.** What is the argument, and where do you type it?

<details>
<summary>Answer</summary>

The argument is the **message** — `hello, world!` — typed into the **white oval** inside the `say` block.

</details>

**4.** What is the difference between a side effect and a return value?

<details>
<summary>Answer</summary>

A **side effect** is something a human can see or hear (a speech bubble). A **return value** is a value the **code** can use (a number, a string, an answer).

</details>

**5.** Why does the speech bubble stay on screen after the script ends?

<details>
<summary>Answer</summary>

Because `say` displays the bubble and nothing tells it to hide the bubble. It stays until another `say` replaces it or the **red stop sign** stops all scripts.

</details>

**6.** Map the program onto input → algorithm → output.

<details>
<summary>Answer</summary>

**Input:** the text in the oval. **Algorithm:** the `say` function. **Output:** the speech bubble (a side effect).

</details>

**7.** If you change the oval to `hello, CS50!`, what changes and what stays the same?

<details>
<summary>Answer</summary>

The **argument** changes, so the message changes. The **function** (`say`), the **event**, and the structure of the script stay the same.

</details>

---

## 9. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Event** | A trigger that starts a script, such as clicking the green flag. |
| **Hat block** | A block with a rounded top that starts a script. |
| **Function** | A named action that performs a piece of work. |
| **Argument** | The value passed to a function; the input in the white oval. |
| **Parameter** | The slot in a function that receives an argument. |
| **Side effect** | A visible or audible result, such as a speech bubble. |
| **Return value** | A value a function hands back to the code. |
| **Green flag** | Scratch's start button; fires the green-flag event. |
| **Stop sign** | Scratch's button for stopping all scripts. |
| **Speech bubble** | The visual output of the `say` block. |
| **Input → algorithm → output** | The course's model of problem solving. |
| **Abstraction** | Using a simple interface without knowing the lower-level details. |

---

## 10. Key takeaways

1. The hello-world program is **two blocks**: a hat block and a `say` block.
2. `when green flag clicked` is an **event**; `say` is a **function**.
3. The text in the white oval is an **argument** — the function's input.
4. The speech bubble is a **side effect**, not a return value.
5. The script runs **once**, top to bottom; the bubble stays until it is replaced or stopped.
6. Even this tiny program follows **input → algorithm → output**.
7. Using a block someone else wrote is **abstraction** in action.

## What's next

- **[Hello, You](../hello-you/README.md)** (1:21:21) — asking for a name, storing the answer in a variable, joining strings, and speaking the result.
- Then Meow, Abstractions, Conditionals, Oscartime, and Ivy's Hardest Game.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
