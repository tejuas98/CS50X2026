# Lecture 0 — Scratch chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **1:14:09 – 1:18:15**
> Previous: [Pseudocode](../pseudocode/README.md) · Next: [Hello, World](../scratch-hello-world/README.md)

## Overview

**Scratch** is a visual programming language from MIT's Media Lab. Instead of typing lines of code, you drag and snap together colorful **blocks**. Underneath the friendly surface are the same building blocks as every other language: functions, conditionals, loops, variables, and events.

This chapter introduces the Scratch environment — the **IDE**, the **stage**, **sprites**, and the **coordinate system** — before the next chapter builds the first program.

> Scratch is about 20 years old and runs in the browser at <https://scratch.mit.edu>. It is a deliberate stepping stone: it lets you focus on the *ideas* of programming without wrestling with curly braces, semicolons, and syntax.

---

## 1. What is Scratch?

- A **visual, block-based programming language** developed at the **MIT Media Lab**.
- Programs are built by **dragging and dropping** blocks that snap together like puzzle pieces.
- It is **browser-based**; you can also use a desktop editor.
- It supports graphics, animation, sound, and interaction — so programs are immediately visible and audible.
- It teaches the same concepts used later in C, Python, and other text-based languages:
  - functions (blocks that do something)
  - conditionals (`if`)
  - loops (`repeat`, `forever`)
  - variables
  - events (when the green flag is clicked)

The syntax is hidden, but the logic is not.

---

## 2. The Scratch IDE

The Scratch **IDE** (integrated development environment) has four main regions:

| Region | What it is |
|---|---|
| **Blocks palette** (left) | The library of available blocks, organized by category and color. |
| **Programming area** (middle) | Where you drag blocks to build scripts. |
| **Stage** (upper right) | The 2D world where sprites move and the program runs. |
| **Sprite pane** (lower right) | The list of sprites in the project; click one to edit its code. |

The stage has controls:

- **Green flag** — start the program.
- **Red stop sign** — stop all scripts.

Above the stage is the **backdrop**; each sprite can have multiple **costumes**. Changing costumes quickly creates animation.

---

## 3. Sprites

- A **sprite** is an object in the Scratch world — the default is the cat.
- A sprite can look like a dog, a bird, a trash can, a Harvard crest, or anything you draw or upload.
- Each sprite has its own **scripts** (code), **costumes** (looks), and **sounds**.
- Multiple sprites can exist and run **in parallel**.
- The **stage** itself can also have scripts and backdrops.

This object-based model is why Scratch is a gentle introduction to ideas that reappear in object-oriented programming.

---

## 4. The stage and coordinate system

Scratch's stage is a Cartesian plane:

```
                y = 180
                   ↑
    x = -240 ←─────┼─────→ x = 240
                   ↓
                y = -180
```

- The **center** is `(0, 0)`.
- **x** runs from **-240** (left) to **240** (right).
- **y** runs from **-180** (bottom) to **180** (top).
- The stage is therefore **480 × 360** units.

Why care about the numbers? Because blocks like `go to x: y:`, `change x by`, and `change y by` use them. Moving a sprite "up" means increasing `y`; moving "right" means increasing `x`. The coordinate system is the shared language that lets scripts place and move sprites precisely.

---

## 5. Blocks are color-coded

Scratch groups blocks by purpose:

| Category | Color | Examples |
|---|---|---|
| **Motion** | Blue | `move 10 steps`, `go to x: y:` |
| **Looks** | Purple | `say`, `switch costume` |
| **Sound** | Pink/magenta | `play sound until done` |
| **Events** | Yellow | `when green flag clicked` |
| **Control** | Orange | `wait`, `repeat`, `forever`, `if` |
| **Sensing** | Light blue | `ask and wait`, `touching mouse-pointer?` |
| **Operators** | Green | `join`, `pick random`, `+`, `>` |
| **Variables** | Orange-red | `set score to 0`, `change score by 1` |
| **My Blocks** | Pink | Your own custom blocks |

The shape of a block matters too:

- **Stack blocks** have a notch on top and a bump on the bottom; they connect vertically.
- **Hat blocks** (like `when green flag clicked`) sit at the top of a script.
- **Reporter blocks** are ovals and return a value.
- **Boolean blocks** are hexagonal and report true/false.
- **C-blocks** wrap around other blocks (loops and conditionals).

---

## 6. Why start with Scratch?

1. **No syntax barrier.** You cannot forget a semicolon; you can focus on logic.
2. **Immediate feedback.** Click the green flag and see or hear the result.
3. **Visual and auditory.** Games and animations make abstract ideas concrete.
4. **The concepts transfer.** Functions, conditionals, loops, variables, and events are exactly what C and Python use.
5. **Composition.** Small blocks combine into larger behaviors — an early lesson in abstraction.

---

## 7. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Scratch** | A visual, block-based programming language from MIT. |
| **IDE** | Integrated development environment: the editor, palette, stage, and sprite pane together. |
| **Sprite** | An object in the Scratch world with its own scripts, costumes, and sounds. |
| **Stage** | The 2D area where the program runs. |
| **Backdrop** | The background image of the stage. |
| **Costume** | One look of a sprite; switching costumes creates animation. |
| **Block** | A drag-and-drop programming instruction. |
| **Palette** | The categorized library of available blocks. |
| **Script** | A stack of connected blocks that runs together. |
| **Event** | A trigger such as clicking the green flag. |
| **Coordinate system** | The x/y grid used to position sprites; center is (0,0). |

---

## 8. Key takeaways

1. **Scratch** is a visual language that teaches real programming concepts without syntax.
2. The IDE has a **blocks palette**, **programming area**, **stage**, and **sprite pane**.
3. **Sprites** are objects with scripts, costumes, and sounds; the stage can have scripts too.
4. The stage uses **coordinates**: center `(0,0)`, x from -240 to 240, y from -180 to 180.
5. Blocks are **color-coded and shape-coded**; the shape tells you how a block connects and what it returns.
6. Scratch is a bridge from ideas to code — the same ideas appear in C and Python.

## What's next

- **[Hello, World](../scratch-hello-world/README.md)** (1:18:15) — the green flag, the `say` block, arguments, and side effects.
- Then Hello You, Meow, Abstractions, Conditionals, Oscartime, and Ivy's Hardest Game.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
