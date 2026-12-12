# Lecture 0 — Ivy's Hardest Game chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **1:51:59 – end**
> Previous: [Oscartime](../oscartime/README.md)

## Overview

The final Scratch example is **Ivy's Hardest Game**, written by a former CS50 student. It combines everything from the lecture: keyboard input, movement, wall collision, autonomous enemies, a sprite that follows the player, multiple levels, and a win condition.

The chapter builds the game in three layers:

1. **Harvard** — the player, moved by the arrow keys, blocked by walls.
2. **Yale** — an enemy that bounces back and forth on its own.
3. **MIT** — an enemy that homes in on the player.

Then it combines them into the full game.

> Play the full game: <https://scratch.mit.edu/projects/565742837>

---

## 1. The player: Harvard

The Harvard crest starts at the center and then, forever, listens for the keyboard and feels for walls:

```scratch
when green flag clicked
go to x: (0) y: (0)
forever
    listen for keyboard
    feel for walls
```

`listen for keyboard` and `feel for walls` are **custom blocks** — the same abstraction technique from the Meow chapter.

### 1.1 Listen for the keyboard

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

- Each frame, Scratch checks whether each arrow key is pressed.
- Up increases `y`; down decreases `y`.
- Right increases `x`; left decreases `x`.
- This is **polling**: repeatedly asking "is the key down right now?"
- The four `if` blocks are independent, so diagonal movement works if two keys are pressed.

### 1.2 Feel for the walls

```scratch
define feel for walls
if <touching [left wall v]?> then
    change x by (1)
if <touching [right wall v]?> then
    change x by (-1)
```

- If the sprite touches the left wall, push it back **right** by one pixel.
- If it touches the right wall, push it back **left** by one pixel.
- The result feels like the wall is solid: you can move up to it, but not through it.
- The one-pixel correction is a simple collision response, not a full physics engine.

> Explore the keyboard and wall code: <https://scratch.mit.edu/projects/577647301>

---

## 2. The enemy: Yale

Yale moves autonomously, bouncing between the left and right walls:

```scratch
when green flag clicked
go to x: (0) y: (0)
point in direction (90)
forever
    if <<touching [left wall v]?> or <touching [right wall v]?>> then
        turn right (180) degrees
    move (1) steps
```

- `point in direction (90)` faces right.
- `or` is a boolean operator: true if **either** wall is touched.
- On a wall hit, `turn right (180) degrees` reverses direction.
- `move (1) steps` moves forward in the current direction.
- Because the `if` is inside `forever`, Yale checks for walls every frame.

To make the game harder, change `move (1) steps` to `move (10) steps` — Yale moves ten times faster.

> Explore the Yale code: <https://scratch.mit.edu/projects/577647503>

---

## 3. The homing enemy: MIT

MIT follows the player:

```scratch
when green flag clicked
go to (random position v)
forever
    point towards [Harvard v]
    move (1) steps
```

- `go to (random position)` makes each round start differently.
- `point towards [Harvard v]` turns MIT to face the Harvard sprite.
- `move (1) steps` moves toward it.
- The result is a simple **homing** behavior: MIT always heads for the player.

### The speed/overshoot bug

If MIT moves `10` steps per frame, it can overshoot the player, turn around, overshoot again, and appear to **twitch** back and forth. The behavior is technically correct — it is following the instruction — but the visuals are bad.

The fix is to **tune the speed**: use 5, 3, or 2 steps instead of 10. Fast enemies are harder, but too fast looks broken.

> Explore the MIT code: <https://scratch.mit.edu/projects/577647729>

---

## 4. The full game

The finished game combines the pieces:

- **Harvard** — player movement and wall collision.
- **Yale** — enemies bouncing horizontally; more are added each level.
- **MIT** — homing enemies; more are added later.
- **Princeton** — additional enemies in later levels.
- **Exit** — the goal; reaching it wins the level.
- **Levels** — each one adds more enemies or makes them faster.

The lecture ends with a volunteer playing through the levels; winning the game earns cake for the class.

> **Design lesson:** complex games are compositions of simple behaviors. Each sprite has a small script; together they create a challenging game.

---

## 5. What this chapter demonstrates

| Concept | Where it appears |
|---|---|
| **Keyboard input** | `key (up arrow) pressed?` |
| **Polling** | `forever` checking keys every frame |
| **Movement** | `change x/y by`, `move steps` |
| **Collision response** | `touching wall?` → push back one pixel |
| **Custom blocks** | `listen for keyboard`, `feel for walls` |
| **Parallel scripts** | Player, Yale, and MIT all run independently |
| **Boolean operators** | `or` for "left wall or right wall" |
| **Homing** | `point towards Harvard` + `move` |
| **Speed tuning** | Smaller `move` values reduce overshoot |
| **Levels** | More/faster enemies as difficulty increases |

---

## 6. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Keyboard input** | Reading which keys are currently pressed. |
| **Polling** | Repeatedly checking a condition, such as key state. |
| **Wall collision** | Detecting and responding to contact with a wall. |
| **Collision response** | Moving an object out of a collision (here, back one pixel). |
| **Autonomous sprite** | A sprite that moves according to its own script, not the player. |
| **Homing** | Steering toward a target. |
| **`point in direction`** | Setting a sprite's facing angle. |
| **`point towards`** | Facing a sprite or the mouse pointer. |
| **`move ... steps`** | Moving forward in the current direction. |
| **`turn ... degrees`** | Rotating a sprite. |
| **Boolean operator** | `and`, `or`, `not` — combining true/false values. |
| **Overshoot** | Passing the target because a step is too large. |
| **Level** | One stage of a game with its own layout and difficulty. |

---

## 7. Key takeaways

1. **Movement** is just changing `x` and `y` in response to input.
2. **Polling** with `forever` keeps checking the keyboard every frame.
3. **Wall collision** can be as simple as pushing the sprite back one pixel.
4. **Custom blocks** keep the main script readable: `listen for keyboard`, `feel for walls`.
5. **Autonomous enemies** use loops; **homing enemies** use `point towards`.
6. **Speed tuning** matters: too fast causes overshoot and visual glitches.
7. A complete game is many small behaviors running **in parallel**.

## What's next

- This is the last chapter of Lecture 0. Next up is **Week 1: C** — where the same building blocks become typed code.
- The lecture closes with cake and a reminder that computer science is about problem solving, representation, and composition.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
