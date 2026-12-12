# Lecture 0 — Color chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **44:57 – 50:17**
> Previous: [Unicode](../unicode/README.md) · Next: [Representation](../representation/README.md)

## Overview

Numbers and text are stored as bits. So are **colors** — and therefore images. The standard approach is **RGB**: mix some amount of **red**, **green**, and **blue**.

Each of the three values is stored in **one byte**, so it ranges from **0 to 255**.

---

## 1. RGB: three numbers per color

- **R** = red, **G** = green, **B** = blue.
- Each component: **0–255** (8 bits).
- A color therefore takes **24 bits = 3 bytes**.
- Mixing the three amounts produces the color, like three projector lenses overlapping.

| RGB value | Result |
|---|---|
| `0, 0, 0` | Black (no light) |
| `255, 255, 255` | White (all light) |
| `255, 0, 0` | Pure red |
| `0, 255, 0` | Pure green |
| `0, 0, 255` | Pure blue |
| `72, 73, 33` | A light shade of yellow |

### Same bytes, different meaning

The values **72, 73, 33** are the same bytes that spelled **`HI!`** in ASCII. In an image program, they are read as red=72, green=73, blue=33 — producing a **light shade of yellow**. Same bits, different interpretation.

This is the same lesson as ASCII: **the bits have no meaning until software decides how to interpret them.** A text editor sees letters; Photoshop sees a color.

The official notes add that the same zeros and ones can represent **images, video, and music**. Color is the still-image layer; [Representation](../representation/README.md) covers video as a sequence of images and music as numbers.

---

## 2. Hexadecimal preview

You may see colors written like `#FF0000` or `00 FF 00`:

- **Hexadecimal** is base-16, using digits 0–9 and letters A–F.
- Two hex digits cover exactly one byte: `00` = 0, `FF` = 255.
- So `#RRGGBB` encodes the same three bytes compactly.

This is another base system — the same place-value idea as binary and decimal, just with 16 digits.

---

## 3. Pixels and images

- A **pixel** is one dot of color on a screen.
- An image is a **grid of pixels**, each with its own RGB values.
- Zoom far enough into an emoji or photo and you can see the individual squares.
- Each pixel costs at least **3 bytes** (24 bits) in RGB.

### Why image files are big

A 1000 × 1000 pixel image has 1,000,000 pixels:

```
1,000,000 pixels × 3 bytes = 3,000,000 bytes ≈ 3 MB
```

Larger images, or videos (many images per second), get much bigger — hence megabytes and gigabytes.

---

## 4. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **RGB** | Red, green, blue — the three components of a color. |
| **Pixel** | A single dot of color in an image. |
| **Color depth** | Bits used per pixel (24 bits for RGB). |
| **Hexadecimal** | Base-16 notation; two hex digits = one byte. |
| **Image** | A grid of pixels, each with RGB values. |

---

## 5. Key takeaways

1. Colors are just **three numbers**: red, green, blue.
2. Each component is **one byte** (0–255), so a pixel is **3 bytes**.
3. `0,0,0` is black; `255,255,255` is white.
4. Images are grids of pixels — which is why they take megabytes.
5. The same bits can be text or color; **context** decides.

## What's next

- **[Representation](../representation/README.md)** (50:17) — video, music, and how file formats supply context.
- Then Algorithms, Pseudocode, and Scratch.

---

*Notes based on the Lecture 0 transcript and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>); chapter timestamps taken from the video's chapter metadata.*
