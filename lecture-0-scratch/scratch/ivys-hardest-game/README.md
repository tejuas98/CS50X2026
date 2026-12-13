# Lecture 0 — Ivy's Hardest Game chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **1:51:59 – 2:00:53**
> Previous: [Oscartime](../oscartime/README.md) · Next: [Summing Up](../../summary/README.md)

## Start here: one game, three small behaviors

The final Scratch example is **Ivy's Hardest Game**, a CS50 maze game with a very on-brand cast: **Harvard** is you, and **Yale** and **MIT** are the obstacles.

The finished game looks busy. There is a maze, coins, an exit, and enemies moving in different ways. But the lecture does not build it as one giant program. It builds three tiny behaviors, one at a time:

1. **Harvard** — the player. Arrow keys move it; walls stop it.
2. **Yale** — a bouncer. It moves on its own and reverses at walls.
3. **MIT** — a tracker. It points at Harvard and follows.

None of those is a whole game by itself. Put the three sprites on one stage, add a maze and a goal, and the behaviors combine into something that feels alive.

> Play the finished game: <https://scratch.mit.edu/projects/565742837>
> Try the three building blocks: [Harvard](https://scratch.mit.edu/projects/577647301) · [Yale](https://scratch.mit.edu/projects/577647503) · [MIT](https://scratch.mit.edu/projects/577647729)

The [original project](https://scratch.mit.edu/projects/277536913) notes credit **Carlos Peña-Lobel**; CS50 adapted it in Fall 2021. The game is a useful case study because every piece is small enough to understand on its own.

---

## 1. The board, and the coordinates you need

The stage is the same **480 × 360** rectangle from the Scratch chapter:

- `(0, 0)` is the center.
- `x` runs from **−240** (left) to **240** (right).
- `y` runs from **−180** (bottom) to **180** (top).

That is the whole coordinate system. A sprite's position is just a pair `(x, y)`. Moving is changing one or both numbers.

![A simplified Ivy's Hardest Game board with Harvard, Yale, MIT, walls, coins, and an exit, beside cards for the three scripts: move, feel walls, and enemies](visuals/ivys_mechanics.svg)

*The board is the state. The three cards on the right are the behaviors that change it.*

The important thing to notice is that the player, the bouncer, and the tracker are **separate sprites**. They do not share one script. Each has its own small program, and Scratch runs those programs alongside each other.

---

## 2. Harvard: the player

Harvard starts at the center and then enters one forever loop:

```scratch
when green flag clicked
go to x: (0) y: (0)
forever
    listen for keyboard
    feel for walls
```

Read that out loud and it sounds like a plan, not code:

- Go to the middle.
- Forever: listen for the keyboard, then feel for walls.

The two purple-pink blocks are **custom blocks**. They are defined elsewhere in the sprite, but the main script does not need to show their contents. This is the same abstraction idea as `meow` in the Meow chapter: give a behavior a name, then use the name.

### 2.1 Listen for the keyboard

```scratch
define listen for keyboard
if <key [up arrow v] pressed?> then
    change y by (1)
if <key [down arrow v] pressed?> then
    change y by (-1)
if <key [right arrow v] pressed?> then
    change x by (1)
if <key [left arrow v] pressed?> then
    change x by (-1)
```

This is **polling**: asking "is this key down right now?" over and over, once per frame.

- Up arrow → `y` increases by 1.
- Down arrow → `y` decreases by 1.
- Right arrow → `x` increases by 1.
- Left arrow → `x` decreases by 1.

Why not use a `when [up arrow] key pressed` hat block? Because that event fires when the key goes down, not continuously while it is held. For smooth movement, you want to check the key's **current state** every frame. Polling gives you that.

At Scratch's default 30 frames per second, one pixel per frame is **30 pixels per second**. That is slow and precise — good for a maze where one wrong step can cost you.

### 2.2 Diagonals, and pressing two keys at once

The four `if` blocks are independent, not chained with `else`.

That matters:

- Hold **up + right** and both bodies run: `y` increases and `x` increases. The sprite moves diagonally.
- Hold **left + right** and the two changes cancel: `x` goes up by 1, then down by 1. The sprite stays put.

If you used `if/else if`, only one direction could win. Independent checks let combinations work naturally.

This is also why the order of the four checks does not really matter. Each one applies a small, independent correction to one coordinate.

### 2.3 Feel for the walls

```scratch
define feel for walls
if <touching [left wall v]?> then
    change x by (1)
if <touching [right wall v]?> then
    change x by (-1)
```

The logic is almost suspiciously simple:

- If Harvard is touching the **left** wall, push it **right** by one pixel.
- If Harvard is touching the **right** wall, push it **left** by one pixel.

That is **collision detection** (`touching ...?`) plus **collision response** (the one-pixel nudge).

Why does this feel like a solid wall? Trace one frame:

1. You hold the left arrow. `listen for keyboard` changes `x` by −1, so Harvard moves one pixel into the wall.
2. `feel for walls` sees the overlap.
3. It changes `x` by +1, pushing Harvard back out.
4. Next frame, the same thing happens.

The net result is that Harvard sits at the wall. It never actually passes through, because every inward step is answered by an outward step.

> **This is not physics.** There is no mass, friction, or bouncing. There is a check and a one-pixel correction. For a maze game, that is enough.

The demo uses two **vertical** wall sprites, so a horizontal nudge is the right correction. A wall you could hit from above or below would need a vertical nudge too. The principle is the same: detect the overlap, then move out along the axis of the wall.

### 2.4 Why custom blocks here?

The main loop could have contained all the key checks and wall checks directly. It would still work. But it would be harder to read.

With custom blocks, the main script reads like a table of contents:

```text
forever
    listen for keyboard
    feel for walls
```

A reader can understand the shape of the player's behavior before diving into details. That is the whole point of abstraction: **hide the how, name the what**.

---

## 3. Yale: the bouncer

Yale is an **autonomous** sprite. The player does not control it. It has its own loop:

```scratch
when green flag clicked
go to x: (0) y: (0)
point in direction (90)
forever
    if <<touching [left wall v]?> or <touching [right wall v]?>> then
        turn right (180) degrees
    move (1) steps
```

Take it one line at a time:

- `go to x: (0) y: (0)` starts Yale in the middle.
- `point in direction (90)` faces it **right**.
- The `forever` loop checks the walls, then moves forward.
- `touching left wall? or touching right wall?` is a **boolean expression**. It is true if **either** side is touched.
- `turn right (180) degrees` reverses the facing direction.
- `move (1) steps` moves one pixel in whatever direction Yale is facing.

### 3.1 Scratch directions

Scratch measures direction in degrees:

| Direction | Facing |
|---|---|
| `0` | up |
| `90` | right |
| `180` | down |
| `-90` | left |

So `point in direction (90)` means "face right." A `turn right (180)` flips to the opposite direction: right becomes left, left becomes right.

This is why the bounce is so cheap. You do not need to compute a reflection angle. You just turn around.

### 3.2 The `or` operator

`or` is a boolean operator. It combines two true/false questions into one:

| Touching left wall? | Touching right wall? | Result |
|---|---|---|
| false | false | false |
| true | false | true |
| false | true | true |
| true | true | true |

A sprite cannot normally touch both the left and right walls at once, but the operator does not care. It answers "is at least one of these true?"

### 3.3 Check, turn, then move

The order inside the loop matters:

```text
if touching a wall → turn around
move forward
```

If Yale is about to hit a wall, it turns first and then moves away. If the move came first, Yale would step into the wall and only turn on the next frame. At one pixel per frame that is barely visible, but the check-first order is cleaner.

### 3.4 Making Yale harder

Change `move (1) steps` to `move (10) steps` and Yale moves ten times faster. At 30 frames per second, that is 300 pixels per second — fast enough to cross most of the 480-pixel stage in under two seconds.

That is a difficulty knob. It is also a warning: fast sprites can skip over thin walls or overlap them deeply before the next check. If you increase the speed, test the collisions again.

---

## 4. MIT: the homing enemy

MIT does not bounce. It follows:

```scratch
when green flag clicked
go to (random position v)
forever
    point towards [Harvard v]
    move (1) steps
```

- `go to (random position)` starts MIT somewhere different each round.
- `point towards [Harvard v]` turns MIT to face the Harvard sprite.
- `move (1) steps` moves toward it.

Because `point towards` runs inside the `forever` loop, MIT **re-aims every frame**. If Harvard moves, MIT adjusts. That is **homing**: continuous steering toward a moving target.

### 4.1 `point towards` vs. `point in direction`

These look similar but do different jobs:

- `point in direction (90)` sets an **absolute** direction. It does not care where anything else is.
- `point towards [Harvard v]` computes the direction **from this sprite to Harvard** and faces that way.

`point towards` is the one that makes a tracker feel alive. It is also why MIT can start anywhere on the stage and still find you.

### 4.2 The overshoot bug

At one step per frame, MIT is slow and smooth. Increase it to `move (10) steps` and something ugly can happen:

1. MIT faces Harvard and moves 10 pixels.
2. It passes slightly beyond Harvard.
3. Next frame, `point towards` says "Harvard is behind you."
4. MIT turns around and moves 10 pixels back.
5. It overshoots again.

The result is a sprite that **twitches** back and forth around the player. The code is doing exactly what you asked. The speed is just too high for the distance.

The fix is to **tune the speed**:

- Use `move (5)` or `move (3)` instead of `move (10)`.
- Or stop when MIT is close enough:

```scratch
forever
    point towards [Harvard v]
    if <(distance to [Harvard v]) > (5)> then
        move (3) steps
```

The `distance to` block reports how far away Harvard is. The `if` says "only take a step if I am still more than 5 pixels away." That removes the overshoot without making MIT harmless.

> **General lesson:** a behavior can be logically correct and still look wrong. Games are tuned, not just coded.

---

## 5. From three demos to a full game

The finished project adds the rest of the game around those three behaviors:

- **A maze** — more wall sprites, arranged into corridors.
- **Coins** — collectibles on the path.
- **An exit** — the goal that ends the level.
- **Enemy collision** — touching Yale or MIT has a consequence, usually sending Harvard back to the start.
- **More enemies and levels** — the difficulty grows as you play.

Notice that none of these requires a new kind of programming block. They are more sprites, running more copies of the same few ideas:

- move by changing `x` and `y`,
- check `touching` and correct,
- loop forever,
- point and move.

That is the composition lesson of the whole lecture. A complex game is not one complex script. It is a **cast of simple scripts** running together.

> The lecture ends with a live playthrough of the finished game. The audience watches the same three behaviors — move, bounce, follow — turn into something that looks much harder than the code behind it.

---

## 6. Watch one run

The animation below is a simplified reconstruction, not a screen recording. It shows the loop the player experiences: press a key, hit a wall, steer through the maze, and reach the exit while Yale bounces and MIT follows.

![An animation of Harvard moving with the arrow keys, being pushed back by a wall, while Yale bounces and MIT follows toward the exit](visuals/ivys_run.gif)

*One frame per check. The player moves, the wall corrects, Yale bounces, MIT re-aims, and the exit waits.*

The caption at the bottom counts passes through the main loop. Each pass is one **frame** — roughly one thirtieth of a second. That is the rhythm every script in the game is running on.

---

## 7. What this chapter demonstrates

| Concept | Where it appears |
|---|---|
| **Keyboard input** | `key (up arrow) pressed?` |
| **Polling** | Checking key state inside `forever` |
| **Movement** | `change x/y by`, `move ... steps` |
| **Collision detection** | `touching [wall v]?` |
| **Collision response** | Push back one pixel |
| **Custom blocks** | `listen for keyboard`, `feel for walls` |
| **Parallel scripts** | Harvard, Yale, and MIT each run their own loop |
| **Boolean operators** | `or` for "left wall or right wall" |
| **Direction** | `point in direction`, `turn ... degrees` |
| **Homing** | `point towards Harvard` + `move` |
| **Speed tuning** | Smaller steps reduce overshoot |
| **Abstraction** | The main loop reads like a plan |

---

## 8. Common confusions

| Confusion | The fix |
|---|---|
| "Scratch waits for a key press before moving." | It **polls** every frame. Holding a key moves continuously. |
| "`y` increases downward, like a screen." | In Scratch, `y` increases **upward**. `y = 180` is the top. |
| "Wall collision stops the script." | It **nudges the sprite back** and the loop keeps running. |
| "`turn right 180` points Yale down." | It flips the current direction. From right (`90`), it faces left. |
| "`point towards` and `point in direction` are the same." | One aims at a **target**; the other sets an **absolute angle**. |
| "MIT teleports to Harvard." | It moves a few pixels per frame toward Harvard, re-aiming each frame. |
| "A fast MIT is always better." | Too fast causes **overshoot** and visible twitching. |
| "Custom blocks are required for collision." | They are for **readability and reuse**. The same blocks could be inline. |
| "All three sprites share one script." | Each sprite has its **own** scripts, running in parallel. |
| "Coins and the exit are part of the player." | They are separate sprites or stage elements with their own checks. |

---

## 9. Check yourself

**1.** What are the three behaviors that make up the game?

<details>
<summary>Answer</summary>

**Harvard** moves with the keyboard and collides with walls, **Yale** bounces back and forth autonomously, and **MIT** homes in on Harvard.

</details>

**2.** Why is the keyboard check inside a `forever` loop?

<details>
<summary>Answer</summary>

Because the game must check the **current state** of the keys every frame. A one-time event would not support smooth, continuous movement while a key is held.

</details>

**3.** How does the game allow diagonal movement?

<details>
<summary>Answer</summary>

The four direction checks are **independent `if` blocks**, not `if/else`. Holding up and right runs both bodies, changing `y` and `x` in the same frame.

</details>

**4.** What happens if the player holds left and right at the same time?

<details>
<summary>Answer</summary>

`x` increases by 1 and then decreases by 1, so the changes **cancel** and Harvard stays in place.

</details>

**5.** How does `feel for walls` stop Harvard?

<details>
<summary>Answer</summary>

It checks `touching [left wall]?` and `touching [right wall]?`. On contact it pushes Harvard **one pixel away** from the wall, undoing the inward step.

</details>

**6.** Why does the one-pixel correction feel solid?

<details>
<summary>Answer</summary>

Every frame, movement pushes Harvard one pixel in and the collision check pushes it one pixel out. The net position stays at the wall, so it never passes through.

</details>

**7.** What does Yale do when it touches a wall?

<details>
<summary>Answer</summary>

It runs `turn right (180) degrees`, reversing its direction, and then moves away on the next step.

</details>

**8.** What is the difference between `point in direction` and `point towards`?

<details>
<summary>Answer</summary>

`point in direction` sets an **absolute** angle such as `90` (right). `point towards [Harvard]` computes the angle to a **target** and faces it.

</details>

**9.** Why can a fast MIT twitch?

<details>
<summary>Answer</summary>

It can **overshoot** Harvard, then re-aim back, then overshoot again. The fix is a smaller step or a `distance to` check that stops it when close.

</details>

**10.** Why use custom blocks for `listen for keyboard` and `feel for walls`?

<details>
<summary>Answer</summary>

They keep the main loop short and readable, and they let each behavior be understood, tested, and reused independently. This is **abstraction**.

</details>

---

## 10. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Keyboard input** | Reading which keys are currently pressed. |
| **Polling** | Repeatedly checking a condition, such as a key's state, every frame. |
| **Event** | A one-time trigger, such as "when key pressed." |
| **Custom block** | A named procedure that packages a group of blocks. |
| **Collision detection** | Checking whether two sprites or a sprite and a wall overlap. |
| **Collision response** | Moving an object out of a collision, here by one pixel. |
| **Autonomous sprite** | A sprite that moves by its own script, not by the player. |
| **Homing** | Continuously steering toward a moving target. |
| **Direction** | A sprite's facing angle in degrees. |
| **`point in direction`** | Set an absolute facing angle. |
| **`point towards`** | Face a target sprite or the mouse pointer. |
| **`move ... steps`** | Move forward in the current direction. |
| **`turn ... degrees`** | Rotate the sprite's direction. |
| **Boolean operator** | `and`, `or`, `not` — combine or invert true/false values. |
| **Overshoot** | Passing the target because a step is too large. |
| **Frame** | One pass through the main loop, roughly 1/30 of a second. |
| **Level** | One maze or stage of the game. |

---

## 11. Key takeaways

1. **Movement is arithmetic.** Change `x` or `y` in response to input.
2. **Poll, don't wait.** A `forever` loop checks the keys every frame, so holding a key moves smoothly.
3. **Collision can be a nudge.** Detect the overlap, then push the sprite back out.
4. **Custom blocks are for humans.** They turn a long script into a readable plan.
5. **Autonomous sprites run their own loops.** Yale does not need the player to move.
6. **Homing is `point towards` plus `move`.** Re-aiming every frame is what makes it track.
7. **Tune the speed.** A logically correct behavior can still look broken.
8. **Complex games are compositions.** Three small behaviors, plus a maze and a goal, make a game.

## What's next

- **[Summing Up](../../summary/README.md)** — the official end-of-lecture recap and the key terms from all of Lecture 0.
- Then **Week 1: C**, where the same building blocks — functions, conditionals, loops, variables — become typed code.

---

*Notes based on the Lecture 0 video and chapter metadata, CS50's official Lecture 0 notes (<https://cs50.harvard.edu/x/notes/0/>), and the public Scratch project descriptions.*
