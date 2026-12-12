# Lecture 0 — Abstractions chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **1:33:51 – 1:37:55**
> Previous: [Meow](../meow/README.md) · Next: [Conditionals](../conditionals/README.md) (1:37:55)

## Start here: stop rebuilding the same puzzle

The loop version of Meow works, but every time you want the cat to meow you still have to assemble the same pieces: a `repeat`, a `play sound`, and a `wait`.

Wouldn't it be nice if there were simply a block called **`meow`**?

There isn't one in Scratch's palette — MIT never shipped it. But Scratch lets you **invent** it. That is the whole idea of this chapter: define a behavior once, give it a name, and then use the name instead of the mechanics.

This is **abstraction**, and it is the reason programming scales. You already use blocks whose insides you have never seen. Now you will make one of your own.

---

## 1. Make a block

In Scratch, look at the palette on the left. Near the bottom is a category called **My Blocks** (pink).

1. Click **My Blocks**.
2. Click **Make a Block**.
3. Name it `meow`.
4. Click **OK**.

Scratch does two things at once:

- It adds a pink **`meow`** block to your palette, ready to drag into a script.
- It places a **definition** in your programming area:

```scratch
define meow
```

The definition is a hat block, but it is not the green-flag kind. It does **not** run when you click the flag. It runs whenever some other script **calls** `meow`.

### Fill in the definition

Inside the definition, describe what meowing means. The lecture defines it as:

```scratch
define meow
play sound [Meow] until done
wait (1) seconds
```

Read the `define` line as: *"Define meow as follows."* Everything underneath is the recipe.

Now go back to your main script — the one that starts with `when green flag clicked` — and drag the new `meow` block into it:

```scratch
when green flag clicked
repeat (3)
    meow
```

Run it. The cat meows three times, exactly as before.

But look at what the main script now says: **repeat three times: meow.** The sound and the wait have disappeared from view. They still exist — inside the definition — but the program that uses them no longer has to show them.

> **The lecture's phrase:** *out of sight, out of mind.* You can drag the definition to the bottom of the workspace, or scroll it away. It still exists, and it still runs. You did not delete it.

---

## 2. The definition is not the call

This distinction trips people up, so make it explicit.

| Piece | What it is | When it runs |
|---|---|---|
| `define meow` and its body | The **implementation** | Only when `meow` is called |
| `meow` in the main script | The **call** | When the green flag fires and the script reaches it |

A definition by itself does nothing. It is a recipe sitting in a drawer. The call is the order: *"now make it."*

If you delete the definition, the `meow` block disappears from the palette and every call becomes invalid. The definition and the calls are connected by name.

If you drag the definition out of sight, nothing breaks. The recipe is still in the drawer; you just stopped looking at it.

---

## 3. Add an input: `meow (n) times`

The first custom block always meows exactly once per call. To meow three times, the main script still needs a `repeat (3)`. That is better than copying blocks, but it is not the final abstraction.

The lecture takes one more step: teach `meow` **how many times** to meow.

1. Right-click (or Control-click) the `define meow` block.
2. Choose **Edit**.
3. Click **Add an input**.
4. Choose a **number** input.
5. Name it `n`.
6. Add the label `times`.
7. Click **OK**.

The `define` block now reads:

```scratch
define meow (n) times
```

And the `meow` block in the palette now has a white oval:

```text
meow (n) times
```

That oval is a **parameter slot**. You can type a number into it, or drag a value in.

> **About the label:** the word `times` has **no functional impact**. Scratch ignores it when running the block. It exists so a human reading the block knows what `n` means. The lecture adds it deliberately: *"just to be super clear."* Good names are documentation.

### Put the loop inside the definition

Now move the repetition into the definition, where it belongs:

```scratch
define meow (n) times
repeat (n)
    play sound [Meow] until done
    wait (1) seconds
```

The `repeat` block's count is now the input `n`. You drag the `n` oval from the `define` block into the repeat slot — the shapes match, so Scratch accepts it.

Read it aloud: *"To meow n times, repeat n times: play the meow sound, wait one second."*

### Simplify the main script

With the loop inside the definition, the main script no longer needs its own `repeat`:

```scratch
when green flag clicked
meow (3) times
```

The lecture deletes the old `repeat` block from the main script entirely. The program is now one event and one call.

![A definition panel showing define meow (n) times with a repeat n body, next to a use panel showing when green flag clicked and meow 3 times, connected by a runs arrow](visuals/custom_block.svg)

*The definition holds the how. The call states the what. The arrow shows that a call jumps into the definition.*

---

## 4. Watch the call jump into the definition

Here is the same program running. At first the implementation is hidden — you only see the call. When the program runs, the call jumps to the definition, the loop executes, and then the details go back out of sight.

![An animation of a meow 3 times call jumping to its definition, running three passes of sound and wait, then hiding the implementation again](visuals/custom_block.gif)

*One call, three passes, one definition. Changing the definition changes every call.*

The animation makes the control flow visible:

1. `when green flag clicked` fires.
2. The script reaches `meow (3) times`.
3. Control jumps to `define meow (n) times`, with `n = 3`.
4. The `repeat (n)` body runs three times.
5. Control returns to the main script, which has nothing left to do.

This jumping is what a **function call** is, in every language. Scratch draws it as a block; C and Python write it as a name followed by parentheses.

---

## 5. Interface vs. implementation

The custom block splits the program into two layers.

| Layer | In this example | Who cares about it |
|---|---|---|
| **Interface** | `meow (n) times` | The main script, and anyone using the block |
| **Implementation** | `repeat n { play sound; wait }` | The person who defined the block |
| **Call** | `meow (3) times` | The main script, at the moment it runs |

The **interface** is a promise: *give me a number, and I will meow that many times.* It says nothing about sounds, pauses, or loops.

The **implementation** is the machinery that keeps the promise. It can change without breaking the promise:

- swap the meow sound for a bark
- change the pause from one second to half a second
- add a animation before the sound

As long as the interface still takes a number and still produces that many sounds, every call keeps working. You edit **one place**, and every use improves.

This is the payoff of abstraction: **change the how without touching the what.**

---

## 6. The label is not the parameter

A small but important detail from the lecture:

```text
meow (n) times
      ↑   ↑
      |   label: cosmetic, for humans
      parameter: the actual input
```

- **`n`** is the parameter — the name the implementation uses to refer to the input.
- **`times`** is a label — it makes the block readable but has no effect on execution.
- **`3`** in `meow (3) times` is the **argument** — the value supplied by this particular call.

If you renamed the label to `times!` or deleted it, the program would behave identically. If you changed `n` to `count` everywhere in the definition, it would also behave identically, as long as the references matched. Names are for humans; values are for the machine.

---

## 7. Abstraction all the way down

The lecture's next move is to point out that this is not a Scratch trick. It is how **all** software is built.

> *"I have no idea how MIT implemented the wait block or the repeat block... but I don't need to know or care, because they've implemented those building blocks that I can then implement myself."*

Stack the layers:

```text
machine instructions
    ↓
Scratch's built-in blocks (wait, repeat, say, play sound)
    ↓
your custom block (meow)
    ↓
your program (when green flag clicked → meow 3 times)
```

Each layer trusts the one below it. You do not need to know how `play sound` decodes an audio file, just as MIT's engineers did not need to know how the CPU executes each instruction.

The chatbot example makes the same point at a larger scale. OpenAI provides an **API** — an interface — that takes a message and returns a response. You can build a chatbot on top of it without knowing how the model works. They did the heavy lifting; you compose.

That is the definition of progress in software: **someone solves a problem, exposes a clean interface, and everyone else builds on it.**

---

## 8. Why custom blocks matter

1. **Reuse.** Write the logic once; call it wherever you need it.
2. **Readability.** `meow (3) times` states the intent. Six low-level blocks state the mechanics.
3. **Maintainability.** Fix or improve the implementation in one place.
4. **Naming.** A good block name is documentation that cannot drift out of date.
5. **Teamwork.** Someone else can use your block without reading its body.
6. **Layering.** You can build bigger blocks out of smaller ones, indefinitely.

The same reasons explain why functions exist in C, Python, JavaScript, and every other language. Scratch's **My Blocks** is a function editor with a friendly face.

---

## 9. Common confusions

| Confusion | The fix |
|---|---|
| "The `define` block runs when I click the green flag." | It runs only when **called**. It is a definition, not an event script. |
| "Dragging the definition away deletes it." | It still exists and still runs. You only moved it out of view. |
| "Deleting the definition only removes the picture." | It removes the custom block and breaks every call that used it. |
| "The label `times` controls the loop." | The **parameter `n`** controls the loop. `times` is cosmetic. |
| "`n` and `3` are the same thing." | `n` is the **parameter** inside the definition; `3` is the **argument** in one call. |
| "A custom block is just a shortcut for copy-paste." | It is a real function: one definition, many calls, one place to change. |
| "Abstraction means being vague." | It means hiding **details** behind a clear **interface**. |
| "You must understand a block to use it." | You need its interface, not its implementation. That is the point. |
| "Changing the definition means updating every call." | No — every call picks up the change automatically. |

---

## 10. Check yourself

**1.** Where do you create a custom block in Scratch?

<details>
<summary>Answer</summary>

In the **My Blocks** category (pink), by clicking **Make a Block**.

</details>

**2.** What does the `define meow` block do on its own?

<details>
<summary>Answer</summary>

**Nothing.** It is a definition. It runs only when another script **calls** `meow`.

</details>

**3.** What is the difference between the `meow` block in the palette and the `define meow` block in the workspace?

<details>
<summary>Answer</summary>

The palette block is a **call** — you drag it into a script to run the behavior. The `define` block is the **implementation** — the recipe that runs when a call happens.

</details>

**4.** Why does the lecture drag the definition out of the way?

<details>
<summary>Answer</summary>

To demonstrate **abstraction**: the implementation still exists and still runs, but it is *out of sight, out of mind*. The main script only needs the interface.

</details>

**5.** What does the label `times` do?

<details>
<summary>Answer</summary>

**Nothing functional.** It is documentation for humans, explaining what the parameter `n` means.

</details>

**6.** After adding `n`, why can the main script drop its `repeat` block?

<details>
<summary>Answer</summary>

Because the **loop moved inside the definition**. `meow (3) times` now means "repeat the meow body three times," so the caller no longer repeats anything.

</details>

**7.** What is the difference between the interface and the implementation of `meow`?

<details>
<summary>Answer</summary>

The **interface** is `meow (n) times` — what it promises to do. The **implementation** is the `repeat n { play sound; wait }` body — how it does it.

</details>

**8.** If you change the sound inside the definition, what happens to a program with ten `meow` calls?

<details>
<summary>Answer</summary>

**All ten calls use the new sound**, because they all share the same definition. You changed one place and every call improved.

</details>

**9.** Give an example of abstraction you used before this chapter.

<details>
<summary>Answer</summary>

Any built-in block: `say`, `ask`, `join`, `repeat`, `play sound`. You used them without knowing how Scratch implemented them. An API such as OpenAI's is the same idea outside Scratch.

</details>

---

## 11. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Abstraction** | Hiding implementation details behind a simpler interface. |
| **Custom block** | A block you define yourself in Scratch. |
| **My Blocks** | The Scratch category where custom blocks are created. |
| **`define` block** | The hat block that holds a custom block's implementation. |
| **Call** | Using a custom block in a script, which runs its definition. |
| **Interface** | What a block or function promises to do. |
| **Implementation** | The internal steps that fulfill the promise. |
| **Parameter** | The named input inside a definition (`n`). |
| **Argument** | The value supplied by a particular call (`3`). |
| **Label** | Cosmetic text on a custom block; it does not affect execution. |
| **Encapsulation** | Bundling implementation behind a clean interface. |
| **API** | An interface one piece of software provides for another. |
| **Function call** | The act of running a named function with particular arguments. |

---

## 12. Key takeaways

1. **Make a Block** lets you invent a new puzzle piece that MIT did not ship.
2. A custom block separates its **interface** from its **implementation**.
3. The `define` block is a recipe; it runs only when the block is **called**.
4. Adding the parameter `n` moves the loop **inside** the definition.
5. The label `times` is documentation, not logic.
6. The main script becomes shorter and more expressive: `meow (3) times`.
7. Changing the implementation updates **every** call at once.
8. Scratch is built on abstraction — and so is every library and API you will use.

## What's next

- **[Conditionals](../conditionals/README.md)** (1:37:55) — `forever`, `if`, boolean expressions, and making the cat react when the mouse pointer touches it.
- Then Oscartime and Ivy's Hardest Game.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
