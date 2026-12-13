# Lecture 0 — Oscartime chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **1:40:05 – 1:51:59**
> Previous: [Conditionals](../conditionals/README.md) · Next: [Ivy's Hardest Game](../ivys-hardest-game/README.md) (1:51:59)

## Start here: a real game, built one small piece at a time

**Oscartime** is a Scratch game David Malan wrote for CS50's first assignment, back when MIT was first building Scratch. The goal is simple: drag falling pieces of trash into Oscar's trash can before the song ends.

It is also the best example in the lecture of how a real program gets built. Nobody sits down and writes a finished game. You write a version that does almost nothing, test it, add one behavior, test again, and repeat.

The finished game looks complicated. The path to it is a stack of small, understandable versions.

> Play the original: <https://scratch.mit.edu/projects/277537196>
> Explore the code: <https://scratch.mit.edu/studios/50827060/>

---

## 1. The rules

- **Goal:** drag trash into Oscar's can.
- **Score:** one point per piece delivered.
- **Clock:** the song. When it ends, the game is over.
- **Pressure:** trash keeps falling, and more objects join as the song goes on.

That is the whole design. Everything in the code exists to support one of those four sentences.

![A stage map showing the lamp post, Oscar's can, the trash spawn zone at x 0–240 and y 180, the score, and the song, beside a seven-step build order](visuals/oscartime_build.svg)

*The stage is the state the player sees. The build order is how you get there without drowning.*

---

## 2. Version 0: a stage that does nothing

The first version has **no code**.

- Add a **backdrop** with a lamppost.
- Add a **sprite** whose costume is a trash can. This is Oscar.
- Add another **sprite** for the trash.

Click the green flag. Nothing happens. That is fine.

This is still progress: the pieces exist, the stage looks right, and you have something to test against. A game that looks correct but does nothing is a much better starting point than a blank screen.

> **Incremental development:** make the smallest version that shows something, then add one behavior at a time.

---

## 3. Version 1: Oscar reacts to the mouse

Oscar is a sprite with several **costumes**: lid closed, lid open, and Oscar's head peeking out. Switching costumes quickly creates the illusion of animation.

The first behavior uses the conditional you just learned:

```scratch
when green flag clicked
switch costume to [oscar1 v]
forever
    if <touching [mouse-pointer v]?> then
        switch costume to [oscar2 v]
    else
        switch costume to [oscar1 v]
```

Move the pointer over Oscar and the lid opens. Move away and it closes.

This is the pet-the-cat program with a costume instead of a sound:

- The **condition** is still `touching mouse pointer?`.
- The **body** still runs only when the answer is yes.
- The **`else`** branch handles the no case, switching back to the closed costume.
- The **`forever`** loop keeps checking, so the lid reacts whenever the pointer arrives.

### Why costumes look like animation

A **costume** is one image for a sprite. A **backdrop** is one image for the stage. Showing costume A, then B, then A again in quick succession looks like motion, exactly like a flipbook.

You do not need a video file or a physics engine. You need a few drawings and a loop.

> **The green head:** Oscar is a grouch who lives in a trash can. The open-lid costume reveals his head, which makes the can feel alive.

---

## 4. Version 2: make the trash fall

The trash needs two behaviors at once:

1. The player can **drag** it.
2. It **falls** on its own.

Scratch handles both with two scripts on the same sprite.

**Script A — falling:**

```scratch
when green flag clicked
set drag mode [draggable v]
go to x: (pick random (0) to (240)) y: (180)
forever
    change y by (-1)
```

- `set drag mode [draggable]` lets the player pick up the sprite with the mouse.
- `go to x: (pick random (0) to (240)) y: (180)` places it at the top of the stage, in a random spot on the right half.
- `change y by (-1)` moves it down one pixel every frame. At 30 frames per second, that is 30 pixels per second.

Why those numbers?

- The stage is **480 pixels wide** and **360 pixels tall**, with `(0, 0)` in the center.
- `x` runs from **−240** to **240**; `y` runs from **−180** to **180**.
- `y = 180` is the top edge.
- `x` from `0` to `240` is the **right half**, so trash falls from above and to the right, leaving the left side for Oscar.

Scratch stops a sprite at the edge of the stage, so the trash does not fall out of existence. It piles up at the bottom until something moves it.

**Script B — dragging:** the `draggable` drag mode is enough. While the player holds the mouse button on the sprite, Scratch moves it with the pointer. The falling script keeps running underneath, which is why a held piece still drifts downward.

> **Two scripts, one sprite.** Scratch runs both at the same time. This is **parallelism**, and it is normal in games.

---

## 5. Version 3: collision and respawn

When the trash reaches Oscar, it should look like it went into the can. The trick is not to delete it. **Teleport it back to the top.**

```scratch
when green flag clicked
forever
    if <touching [Oscar v]?> then
        go to x: (pick random (0) to (240)) y: (180)
```

- `touching [Oscar v]?` checks whether this sprite overlaps Oscar.
- On a catch, the trash jumps back to the sky at a new random `x`.
- To the player, it looks like the trash fell in and a new piece appeared.
- In reality, it is the **same sprite**, recycled.

This is a standard game technique. You do not create a new object for every piece of trash; you reuse one object and reset its position. It is faster, simpler, and uses less memory.

### The collision is the catch

There is no special "score" event. The collision **is** the catch. The moment the bounding boxes overlap, the `if` body runs.

That also means the check happens every frame. If the trash stays overlapping Oscar for several frames, the body could run several times. Teleporting it away immediately prevents that: after the respawn, it is no longer touching.

---

## 6. Version 4: factor out `go to top`

The respawn coordinates now appear in **two** places: the falling script and the catch script. That is duplication, the same design smell as the copy-pasted meows.

The fix is a custom block:

```scratch
define go to top
    go to x: (pick random (0) to (240)) y: (180)
```

Now both scripts say:

```scratch
go to top
```

If you later decide trash should spawn across the full width, or start a little lower, you change **one definition**. Every call updates.

This is the abstraction chapter in action: name the behavior, hide the coordinates, reuse the name.

---

## 7. Version 5: add a score

A **variable** stores the score. Scratch can show it on the stage as a monitor.

At the start of the game:

```scratch
when green flag clicked
set [score v] to (0)
```

When the trash touches Oscar:

```scratch
when green flag clicked
forever
    if <touching [Oscar v]?> then
        change [score v] by (1)
        go to top
```

- `set [score] to (0)` **initializes** the score. Without it, the score would carry over from the previous run.
- `change [score] by (1)` **increments** it once per catch.
- The monitor displays the current value, so the player gets feedback.

### Why initialize?

A variable persists for as long as the project is open. If you never reset it, the second playthrough starts with the first playthrough's score. `set ... to 0` at the green flag makes every run start fresh.

### Why score before respawn?

The condition has already been evaluated, so both orders increment once in Scratch. But **score first, then move** is clearer: record the catch, then recycle the sprite. It also keeps the logic correct if you later add effects that depend on the trash's position.

---

## 8. Watch a catch

The animation shows the whole loop: a piece falls, the player drags it, Oscar's lid opens, the score increments, and the same sprite respawns at the top.

![An animation of trash falling, being dragged into Oscar's can, the score increasing, and the trash respawning at the top](visuals/oscar_catch.gif)

*Fall → drag → collide → score → `go to top`. One sprite, repeated forever.*

The important detail is that the **falling** and **dragging** are separate scripts. The player's hand does not stop gravity; it just moves the sprite while gravity keeps pulling it down.

---

## 9. Version 6: the full cast

The finished game adds:

- **More sprites** — a shoe, a trumpet, a banana peel, and other falling objects.
- **More costumes** — Oscar's lid and head, plus the animation frames for each prop.
- **Sound** — the song, played with `play sound ... until done`.
- **Timing** — `wait` blocks tuned so objects appear on specific lyrics.
- **A timer** — the song's length effectively ends the game.

Each new object is a copy of the same pattern:

```text
when green flag clicked
go to top
forever
    change y by (-1)
```

and

```text
when green flag clicked
forever
    if <touching [Oscar v]?> then
        change [score v] by (1)
        go to top
```

The song is what makes it feel like a game rather than a physics demo. The music is also the clock: when it stops, the round is over.

> The lecture admits the song was stuck in his head after the 8–12 hours it took to build. That is a real part of finishing a project: the last 10% — timing, sounds, edge cases — often takes as long as the first 90%.

---

## 10. The lesson: decompose, then compose

Oscartime is not one hard program. It is seven easy programs stacked together:

| Version | New idea | What it proves |
|---|---|---|
| 0 | Backdrop + sprites | The stage can look right before it behaves. |
| 1 | Costumes + mouse | A conditional can drive animation. |
| 2 | Falling + draggable | Two scripts can run in parallel. |
| 3 | Collision + respawn | One sprite can pretend to be many. |
| 4 | Custom block | Duplication can be factored out. |
| 5 | Score variable | State can persist and update. |
| 6 | Cast + song | Timing turns mechanics into a game. |

This is **decomposition**: break a big problem into small problems you already know how to solve. Then **compose** the solutions.

The same habit works outside games. A web app is a database plus a server plus a page plus a stylesheet. A data pipeline is an input plus a transform plus an output. Name the pieces, build them one at a time, test each one.

---

## 11. Common confusions

| Confusion | The fix |
|---|---|
| "The trash is deleted when it hits the can." | It is **teleported to the top**. The same sprite is reused. |
| "The player's drag stops the falling script." | Both scripts run **in parallel**. The sprite keeps falling while dragged. |
| "`y = 180` is the bottom of the stage." | Scratch's `y` increases **upward**. `y = 180` is the **top**. |
| "`x` from 0 to 240 covers the whole stage." | It covers the **right half**. The full range is −240 to 240. |
| "The score variable resets itself." | It does not. You must `set [score] to (0)` at the start. |
| "Collision detection needs a special block." | `touching [Oscar v]?` **is** the collision check. |
| "More trash means more sprites." | You can reuse one sprite and reset its position. |
| "The song is decoration." | It is the **clock** and the pacing for the whole game. |

---

## 12. Check yourself

**1.** What are the four rules of Oscartime?

<details>
<summary>Answer</summary>

Drag trash into Oscar's can, score a point per catch, race the song, and handle more objects as the song progresses.

</details>

**2.** Why does Version 0 have no code?

<details>
<summary>Answer</summary>

To establish the **stage and sprites** first. A version that looks right but does nothing is a valid, testable starting point.

</details>

**3.** How does Oscar's lid open when the pointer touches him?

<details>
<summary>Answer</summary>

A `forever` loop checks `touching [mouse-pointer]?` and switches to the open-lid costume when true, or the closed costume in the `else` branch.

</details>

**4.** Why does the trash start at `y = 180` and `x` between 0 and 240?

<details>
<summary>Answer</summary>

`y = 180` is the **top** of the stage, so the trash starts above the visible play area. `x` from 0 to 240 is the **right half**, leaving the left side for Oscar.

</details>

**5.** What does `set drag mode [draggable]` do?

<details>
<summary>Answer</summary>

It lets the player pick up and move the sprite with the mouse. The falling script keeps running at the same time.

</details>

**6.** What happens when the trash touches Oscar?

<details>
<summary>Answer</summary>

The `if <touching [Oscar]?>` body runs: the score increases by one and the trash **respawns at the top** via `go to top`.

</details>

**7.** Why is the trash not deleted on a catch?

<details>
<summary>Answer</summary>

Because one sprite can be **recycled**: teleporting it to the top looks like a new piece to the player and avoids creating hundreds of objects.

</details>

**8.** What does the custom `go to top` block replace?

<details>
<summary>Answer</summary>

The duplicated `go to x: (pick random 0 to 240) y: 180` in the falling script and the catch script. It centralizes the spawn logic in one definition.

</details>

**9.** Why must the score be initialized at the green flag?

<details>
<summary>Answer</summary>

Because variables **persist** between runs. Without `set [score] to (0)`, a second playthrough would start with the previous score.

</details>

**10.** What makes the game end?

<details>
<summary>Answer</summary>

The **song**. It acts as the timer; when the music finishes, the round is over.

</details>

---

## 13. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Costume** | One look of a sprite; switching costumes creates animation. |
| **Backdrop** | The background image of the stage. |
| **Animation** | The illusion of motion created by showing images in sequence. |
| **Drag mode** | A Scratch setting that lets the player drag a sprite. |
| **Collision detection** | Checking whether two sprites (or a sprite and the pointer) overlap. |
| **Respawn** | Returning an object to its starting position after it is used or destroyed. |
| **Recycling** | Reusing one sprite by resetting its position instead of creating a new one. |
| **Parallel scripts** | Multiple scripts running at the same time on one sprite. |
| **Variable** | A named container for a value, such as the score. |
| **Initialize** | Set a variable to its starting value. |
| **Increment** | Increase a value, often by 1. |
| **Decomposition** | Breaking a big problem into smaller, solvable pieces. |
| **Incremental development** | Building and testing one small feature at a time. |
| **Spawn** | The position where a new object appears. |

---

## 14. Key takeaways

1. **Start simple.** A backdrop and sprites with no code is a valid version 0.
2. **Costumes** create animation by switching looks rapidly.
3. **Two scripts can run in parallel** on the same sprite: falling and dragging.
4. **Collision detection** plus **respawn** recycles one sprite to look like many.
5. **Custom blocks** remove duplication and centralize spawn logic.
6. **Variables** add state; initialize them at the green flag.
7. The **song** is the clock, not just decoration.
8. Build complex games by **decomposing** them and testing each piece.

## What's next

- **[Ivy's Hardest Game](../ivys-hardest-game/README.md)** (1:51:59) — keyboard movement, wall collision, autonomous enemies, and a sprite that follows you.
- Then the lecture wraps up and cake is served.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
