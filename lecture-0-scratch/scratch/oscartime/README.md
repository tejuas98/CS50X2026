# Lecture 0 — Oscartime chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **1:40:05 – 1:51:59**
> Previous: [Conditionals](../conditionals/README.md) · Next: [Ivy's Hardest Game](../ivys-hardest-game/README.md)

## Overview

**Oscartime** is a Scratch game David Malan wrote for CS50's first assignment when MIT was first developing Scratch. The goal: drag falling pieces of trash into Oscar's trash can before the song ends.

The chapter is a masterclass in **incremental development**. Instead of writing the whole game at once, Malan builds it one small problem at a time:

1. Put a backdrop and sprites on the stage.
2. Animate Oscar's lid with costumes.
3. Make trash fall.
4. Detect collisions and respawn the trash.
5. Refactor the respawn logic into a custom block.
6. Add a score variable.
7. Add more sprites, sounds, and timing.

Each step is testable, and each step reuses what came before.

> Play the full game: <https://scratch.mit.edu/projects/277537196>

---

## 1. The game

- **Goal:** drag falling trash into Oscar's trash can.
- **Score:** one point per piece of trash delivered.
- **Timer:** the song; when it ends, the game is over.
- **Obstacle:** the trash falls continuously, and more items appear as the song progresses.

The lecture demos the game with a volunteer, then opens the code and decomposes it.

---

## 2. Version 0: just sprites and costumes

The first version has **no code at all**:

- A **backdrop** with a lamppost.
- A **sprite** whose costume is a trash can (Oscar).
- Another **sprite** for the trash.

This is still progress: the stage looks right, and the pieces exist. The lesson: **start with the simplest version that shows something**, then add behavior.

---

## 3. Version 1: animate Oscar's lid

Oscar has multiple **costumes** — lid closed, lid open, Oscar popping out. Switching costumes quickly creates animation.

```scratch
when green flag clicked
switch costume to [oscar1 v]
forever
    if <touching [mouse-pointer v]?> then
        switch costume to [oscar2 v]
    else
        switch costume to [oscar1 v]
```

- When the mouse pointer touches Oscar, switch to the open-lid costume.
- Otherwise, switch back to the closed-lid costume.
- The `forever` loop keeps checking, so the lid reacts whenever the pointer moves over it.

This is the same conditional pattern as "pet the cat," applied to costumes instead of sound.

> Explore the costume code: <https://scratch.mit.edu/studios/50827060/>

---

## 4. Version 2: make the trash fall

The trash sprite needs two behaviors at once:

1. Be **draggable** by the player.
2. Fall downward continuously.

```scratch
when green flag clicked
set drag mode [draggable v]
go to x: (pick random (0) to (240)) y: (180)
forever
    change y by (-1)
```

- `set drag mode [draggable]` lets the player pick up the sprite with the mouse.
- `go to x: (pick random (0) to (240)) y: (180)` starts the trash at the top, in a random horizontal position on the right half of the stage.
- `change y by (-1)` moves it down one pixel per frame.
- Scratch stops a sprite at the edge of the stage even inside a `forever` loop, so the trash does not disappear forever.

Why `y = 180`? That is the top edge of the stage. Why `x` from 0 to 240? That is the right half — the trash falls from above and to the right, by design.

> Explore the falling code: <https://scratch.mit.edu/projects/726782167>

---

## 5. Version 2b: collision and respawn

When the trash touches Oscar, it should look like it went into the can. The trick: **teleport it back to the top**.

```scratch
when green flag clicked
forever
    if <touching [Oscar v]?> then
        go to x: (pick random (0) to (240)) y: (180)
```

- `touching [Oscar v]?` is a boolean collision check.
- On collision, the sprite jumps back to the sky at a new random x.
- To the player, it looks like the trash disappeared into the can and a new piece is falling.
- In reality, it is the **same sprite** being recycled.

This is a common game technique: reuse one object instead of creating hundreds.

> Explore the dragging/collision code: <https://scratch.mit.edu/projects/726780064>

---

## 6. Version 3: factor out `go to top`

The respawn position appears in **two** scripts. That is duplication — the same design smell as the copy-pasted meows. The fix is a custom block:

```scratch
define go to top
    go to x: (pick random (0) to (240)) y: (180)
```

Now both scripts say `go to top` instead of repeating the coordinates. If the spawn area changes, you edit one definition.

> Explore the refactored code: <https://scratch.mit.edu/projects/726779570>

---

## 7. Version 4: add a score

A **variable** stores the score. Scratch can display it on the stage automatically.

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

- `set score to 0` initializes the score when the game starts.
- `change score by 1` **increments** it on each successful catch.
- The variable monitor shows the current value.

Order matters: increment the score **before** teleporting the trash away, so the collision is counted exactly once per catch.

---

## 8. The final game

The finished Oscartime adds:

- **More sprites** — a shoe, a trumpet, and other falling objects, each with its own scripts.
- **Sound** — the song, with objects timed to appear on specific lyrics.
- **More costumes** — Oscar's animation.
- **Timing** — waits tuned to the music.

The complexity is built from the same small pieces: events, loops, conditionals, costumes, variables, custom blocks, and collision checks.

> **Design lesson:** start with the simplest version that works, then add one feature at a time. Test after each step. This is how large programs are actually built.

---

## 9. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Costume** | One look of a sprite; switching costumes creates animation. |
| **Backdrop** | The background image of the stage. |
| **Animation** | The illusion of motion created by showing images in sequence. |
| **Drag mode** | A Scratch setting that lets the player drag a sprite. |
| **Collision detection** | Checking whether two sprites (or a sprite and the pointer) overlap. |
| **Respawn** | Returning an object to its starting position after it is used or destroyed. |
| **Parallel scripts** | Multiple scripts running at the same time on one sprite. |
| **Variable** | A named container for a value, such as the score. |
| **Increment** | Increasing a value, often by 1. |
| **Decomposition** | Breaking a big problem into smaller, solvable pieces. |
| **Incremental development** | Building and testing one small feature at a time. |

---

## 10. Key takeaways

1. **Start simple.** A backdrop and sprites with no code is a valid version 0.
2. **Costumes** create animation by switching looks rapidly.
3. **Two scripts can run in parallel** on the same sprite.
4. **Collision detection** plus **respawn** recycles one sprite to look like many.
5. **Custom blocks** remove duplication and make the design clearer.
6. **Variables** add state — the score persists and updates during play.
7. Build complex games by **decomposing** them and testing each piece.

## What's next

- **[Ivy's Hardest Game](../ivys-hardest-game/README.md)** (1:51:59) — keyboard movement, wall collision, autonomous enemies, and a sprite that follows you.
- Then the lecture wraps up and cake is served.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
