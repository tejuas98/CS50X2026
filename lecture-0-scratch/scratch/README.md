# Lecture 0 — Scratch chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **1:14:09 – 1:18:15**
> Previous: [Pseudocode](../pseudocode/README.md) · Next: [Hello, World](hello-world/README.md) (1:18:15)

## Start here: programming without the syntax

Every language so far has been an idea. Now it is time to open an editor and build something.

**Scratch** is a visual programming language from the **MIT Media Lab**. It is about twenty years old, runs in a browser at <https://scratch.mit.edu>, and replaces lines of text with colorful **blocks** that you drag and snap together like puzzle pieces.

That sounds like a toy, and in one sense it is: Scratch was designed so that children can make games and animations without fighting semicolons. But the ideas underneath are the same ones used in C, Python, and every other language in CS50:

- functions — blocks that do a small job
- conditionals — `if` and `else`
- loops — `repeat` and `forever`
- variables — named storage
- events — "when the green flag is clicked"

Scratch hides the **syntax** so you can focus on the **logic**. That is exactly why the course starts here.

---

## 1. The environment at a glance

When you open the Scratch editor, it can feel overwhelming. There are dozens of blocks, several panels, and a cartoon cat. The lecture's advice is to ignore most of it at first and learn the four regions.

![A labeled Scratch editor mockup showing the blocks palette, programming area, stage, and sprite pane](visuals/scratch_ide.svg)

*The four regions: choose blocks on the left, assemble them in the middle, and watch the result on the stage.*

| Region | What it is | What you do there |
|---|---|---|
| **Blocks palette** (left) | A library of every available block, grouped by category and color | Find the block you need and drag it out |
| **Programming area** (middle) | The workspace where scripts are built | Snap blocks together into a stack |
| **Stage** (upper right) | The 2D world where the program runs | Watch sprites move, talk, and react |
| **Sprite pane** (lower right) | The list of objects in the project | Select a sprite to edit its scripts and looks |

Above the stage are the two controls that matter most:

- **Green flag** — start the program. In Scratch, this is the standard "go" signal.
- **Red stop sign** — stop every running script.

The lecture compares them to a traffic light: green means go, red means stop. Almost every project begins with a **hat block** that says `when green flag clicked`, so clicking the flag is how you run the program.

### Dragging and snapping

Blocks are not typed; they are moved with the mouse.

- Drag a block from the palette into the programming area.
- When two compatible blocks get close, they become **magnetic** and snap together.
- To remove a block, drag it back to the palette or right-click and delete it.
- To pull a stack apart, drag the lower block away.

The shape of a block decides where it can connect. That is why Scratch feels like assembling a puzzle rather than memorizing commands.

---

## 2. Sprites and the stage

A **sprite** is an object in the Scratch world. The default is the orange cat, but a sprite can be a dog, a bird, a garbage can, a Harvard crest, or anything you draw or upload.

Each sprite has its own:

- **scripts** — the code that controls it
- **costumes** — its different looks
- **sounds** — audio it can play

A project can contain many sprites, and they can all run **in parallel**. One sprite can move while another talks; a third can keep score. This is an early taste of **object-based programming**: each object bundles together its own data and behavior.

The **stage** is the world those sprites live in. It has its own **backdrop** — the background image — and the stage itself can hold scripts, which is useful for global game logic.

Changing a sprite's costume quickly is how Scratch creates animation. A walk cycle, for example, is just a few costumes shown in sequence, the same "flipbook" idea from the Representation chapter.

---

## 3. The stage is a coordinate plane

The stage is not just a picture. It is a **Cartesian plane**, like the graphs from math class.

![A cat moving around a coordinate grid while its x and y values update](visuals/stage_coords.gif)

*The readout shows the sprite's position. Moving right increases x; moving up increases y.*

- The **center** is `(0, 0)`.
- **x** runs from **-240** on the left edge to **240** on the right edge.
- **y** runs from **-180** at the bottom to **180** at the top.
- The full stage is therefore **480 × 360** units.

That gives four useful reference points:

| Position | Where it is |
|---|---|
| `(0, 0)` | dead center |
| `(0, 180)` | top center |
| `(0, -180)` | bottom center |
| `(-240, 0)` | middle of the left edge |
| `(240, 0)` | middle of the right edge |

Why care about the numbers? Because blocks such as `go to x: y:`, `change x by`, and `change y by` use them. If you want a sprite to move **right**, increase **x**. To move **up**, increase **y**. To move left or down, decrease them.

The lecture notes that you do not usually need to memorize the exact numbers. What matters is that the grid exists, so "up" and "right" have precise meanings: *up 10 pixels*, *right 100 pixels*. The coordinate system is the shared language that lets a script place a sprite exactly where it belongs.

> **A common surprise:** y increases **upward**, not downward. In many screen systems, the origin is the top-left corner and y grows downward. Scratch uses the math-class convention instead: center origin, y up. Keep that in mind when a "move up" block seems to do the opposite of what you expect.

---

## 4. Blocks are color-coded and shape-coded

The palette contains hundreds of blocks, and the lecture admits that even after twenty years, no one uses them all. You are not supposed to memorize the list. You are supposed to recognize the **cues**.

### Color tells you the purpose

| Category | Color | Typical blocks |
|---|---|---|
| **Motion** | Blue | `move 10 steps`, `go to x: y:` |
| **Looks** | Purple | `say`, `switch costume` |
| **Sound** | Pink/magenta | `play sound until done` |
| **Events** | Yellow | `when green flag clicked` |
| **Control** | Orange | `wait`, `repeat`, `forever`, `if` |
| **Sensing** | Light blue | `ask and wait`, `touching mouse-pointer?` |
| **Operators** | Green | `join`, `pick random`, `+`, `>` |
| **Variables** | Orange-red | `set score to 0`, `change score by 1` |
| **My Blocks** | Pink | your own custom blocks |

If you remember that **events are yellow**, you can find the green-flag block without reading every label. If you need a loop, look for **orange**. Color is a map of the palette.

### Shape tells you how a block connects

| Shape | What it does | Example |
|---|---|---|
| **Stack block** | Connects vertically; has a notch on top and a bump on the bottom | `move 10 steps` |
| **Hat block** | Sits at the top of a script and starts it | `when green flag clicked` |
| **Reporter block** | An oval that returns a value | `x position`, `answer` |
| **Boolean block** | A hexagon that reports true or false | `touching mouse-pointer?` |
| **C-block** | Wraps around other blocks | `repeat 10`, `if … then` |

The shape is not decoration. It is a type system made visible. An oval reporter fits into an oval slot; a hexagonal boolean fits into a hexagonal slot; a C-block has a mouth that holds a stack. If a block will not snap in, the shape is telling you that the types do not match.

This is the same idea as a function's **arguments** in pseudocode. The white oval in `say (Hello!)` is an input slot. You can type into it, or you can drop a reporter block into it and let the value be computed at run time.

---

## 5. Why start with Scratch?

The lecture gives several reasons, and they are worth keeping in mind when the course moves to C and the syntax gets ugly.

1. **No syntax barrier.** You cannot forget a semicolon or a closing brace. The puzzle pieces enforce the structure, so you can think about the algorithm.
2. **Immediate feedback.** Click the green flag and something happens on screen or out of the speaker. That tight loop makes experimentation cheap.
3. **Visual and auditory.** Games and animations make abstract ideas concrete. A loop is easier to understand when you can watch it repeat.
4. **The concepts transfer.** Functions, conditionals, boolean expressions, loops, variables, and events are exactly what C and Python use. Only the notation changes.
5. **Composition.** Small blocks combine into larger behaviors, and larger behaviors combine into a project. That is **abstraction** in action.

Scratch is a stepping stone, not the destination. The goal is not to become a Scratch expert. The goal is to internalize the building blocks while the environment is friendly, then carry them into text-based code.

---

## 6. Common confusions

| Confusion | The fix |
|---|---|
| "Scratch is only for kids." | It is a **teaching language**, but the concepts — events, loops, variables, parallelism — are real programming ideas. |
| "The stage is just a background." | The stage is the **coordinate world** where sprites live, and it can have its own scripts and backdrops. |
| "y increases downward." | In Scratch, **y increases upward**; the center is `(0,0)` and the top is `y = 180`. |
| "Any block can connect to any other." | Only compatible **shapes** snap together. The shape encodes what the block does. |
| "Color is random." | Color encodes the **category**: motion, looks, sound, events, control, sensing, operators, variables, my blocks. |
| "A sprite is the whole program." | A project can have **many sprites**, each with its own scripts, costumes, and sounds. |
| "The green flag is part of the stage graphics." | It is a **control** that starts scripts — the standard event in Scratch. |

---

## 7. Check yourself

**1.** Who makes Scratch, and how old is it?

<details>
<summary>Answer</summary>

It comes from the **MIT Media Lab** and is about **twenty years old**. It runs in a browser at <https://scratch.mit.edu>.

</details>

**2.** Name the four main regions of the Scratch editor.

<details>
<summary>Answer</summary>

The **blocks palette**, the **programming area**, the **stage**, and the **sprite pane**.

</details>

**3.** What do the green flag and the red stop sign do?

<details>
<summary>Answer</summary>

The **green flag starts** the program's scripts. The **red stop sign stops** all running scripts.

</details>

**4.** What are the coordinates of the stage's center, left edge, right edge, top, and bottom?

<details>
<summary>Answer</summary>

Center `(0,0)`, left `(-240,0)`, right `(240,0)`, top `(0,180)`, bottom `(0,-180)`. The stage is **480 × 360** units.

</details>

**5.** If a sprite should move up and to the right, what happens to x and y?

<details>
<summary>Answer</summary>

Both **increase**: x grows to the right, y grows upward.

</details>

**6.** What is the difference between a stack block, a hat block, a reporter, and a C-block?

<details>
<summary>Answer</summary>

A **stack block** connects vertically; a **hat block** starts a script; a **reporter** is an oval that returns a value; a **C-block** wraps around other blocks (loops and conditionals).

</details>

**7.** Why does CS50 start with Scratch instead of C?

<details>
<summary>Answer</summary>

Because Scratch removes the **syntax barrier** and gives **immediate visual feedback**, so you can focus on the logic — functions, conditionals, loops, variables, and events — before dealing with curly braces and semicolons.

</details>

---

## 8. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Scratch** | A visual, block-based programming language from MIT. |
| **IDE** | Integrated development environment: the palette, programming area, stage, and sprite pane together. |
| **Blocks palette** | The categorized library of available blocks. |
| **Programming area** | The workspace where blocks are dragged and snapped into scripts. |
| **Stage** | The 2D world where the program runs. |
| **Sprite** | An object with its own scripts, costumes, and sounds. |
| **Sprite pane** | The list of sprites in the project. |
| **Backdrop** | The background image of the stage. |
| **Costume** | One look of a sprite; switching costumes creates animation. |
| **Script** | A stack of connected blocks that runs together. |
| **Hat block** | A block that starts a script, such as `when green flag clicked`. |
| **Stack block** | A block that connects vertically to other blocks. |
| **Reporter block** | An oval block that returns a value. |
| **Boolean block** | A hexagonal block that reports true or false. |
| **C-block** | A block that wraps around other blocks, such as a loop or conditional. |
| **Event** | A trigger such as clicking the green flag. |
| **Coordinate system** | The x/y grid used to position sprites; center `(0,0)`, x from -240 to 240, y from -180 to 180. |

---

## 9. Key takeaways

1. **Scratch is a visual language** from MIT that teaches real programming concepts without syntax.
2. The editor has four regions: **blocks palette**, **programming area**, **stage**, and **sprite pane**.
3. **Sprites** are objects with scripts, costumes, and sounds; a project can have many, running in parallel.
4. The stage is a **480 × 360 coordinate plane**: center `(0,0)`, x from -240 to 240, y from -180 to 180.
5. **Color** identifies a block's category; **shape** identifies how it connects and what it returns.
6. The **green flag** starts scripts and the **red stop sign** stops them.
7. Scratch is a **stepping stone**: the same building blocks reappear in C and Python, where syntax is stricter but the logic is identical.

## 10. Revision card

A one-screen summary for revision. No exercises — just the method and the facts worth remembering.

### The idea in steps

- Pick a **sprite**; the default is the orange cat.
- Drag blocks from the palette; compatible **shapes** snap together.
- Start the script with a **hat block**: `when green flag clicked`.
- Click the **green flag** to run; the **red stop sign** stops everything.

### Numbers to remember

| Idea | Value |
|---|---|
| Stage center | `(0, 0)` |
| x range | -240 (left) to 240 (right) |
| y range | -180 (bottom) to 180 (top) |
| Stage size | 480 × 360 |
| Top / bottom | `(0, 180)` / `(0, -180)` |
| x and y | x grows right; y grows up |
| Events color | yellow |
| Control color | orange |
| Motion color | blue |
| Scratch's age | about 20 years, from the MIT Media Lab |

### The one sentence

> Drag the blocks, snap the shapes, click the green flag; the logic underneath is the same as C and Python.

## What's next

- **[Hello, World](hello-world/README.md)** (1:18:15) — your first script: the green flag, the `say` block, arguments, and side effects.
- Then Hello You, Meow, Abstractions, Conditionals, Oscartime, and Ivy's Hardest Game.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
