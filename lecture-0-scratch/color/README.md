# Lecture 0 — Color chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **44:57 – 50:17**
> Previous: [Unicode](../unicode/README.md) · Next: [Representation](../representation/README.md) (50:17)

## Start here: how do you store a color?

We have stored **numbers** with binary, **letters** with ASCII, and **every language and emoji** with Unicode. Now: how do you store **red**?

The same trick works again. A color is just **numbers**, and the numbers are stored as bits.

The most common system is **RGB**:

- **R** — how much red
- **G** — how much green
- **B** — how much blue

Mix the three amounts and you get a color. Each amount is stored in **one byte**, so each one ranges from **0 to 255**:

- `0` means **none** of that color.
- `255` means the **maximum** amount.

That is **8 + 8 + 8 = 24 bits**, or **3 bytes**, per color.

![Three RGB sliders set to 72, 73, and 33, feeding a dark yellow swatch, with a palette of black, white, red, green, blue, and yellow](visuals/rgb_sliders.svg)

*Three bytes in, one color out. The same bytes `72 73 33` spell `HI!` when a text program reads them instead.*

---

## 1. The projector analogy

Before screens, classrooms used **film projectors with three lenses**: one for red, one for green, one for blue.

- Each lens projected a different amount of light.
- Where the three circles of light overlapped on the screen, your eye saw a single mixed color.
- Change how bright each lens was, and the mixed color changed.

A screen does the same thing at a much smaller scale. Each pixel has tiny red, green, and blue light sources. Your eye merges them into one color.

This is **additive** color: you are adding light, not mixing paint.

| Combination | Result |
|---|---|
| red + green | yellow |
| red + blue | magenta |
| green + blue | cyan |
| red + green + blue | white |
| no light at all | black |

Paint behaves differently because it **subtracts** light. Mixing red and green paint gives a muddy brown, not yellow. Screens add light; paint removes it. Keep the two models separate.

---

## 2. Worked example: `rgb(72, 73, 33)`

The lecture mixes:

```
R = 72
G = 73
B = 33
```

Why those numbers? Because they are the ASCII codes for `H`, `I`, and `!`:

```
72 73 33   →   H I !
```

The lecturer's point: **the same three bytes can be a message or a color**, depending on the program that opens them.

As a color, the values mean:

- **72 of 255 red** — a medium amount
- **73 of 255 green** — a medium amount
- **33 of 255 blue** — just a little

The result is a **dark shade of yellow** — an olive-ish color. On the projector it looked brighter; on a screen, `rgb(72, 73, 33)` is fairly dark.

![The same color being mixed as the R, G, and B sliders move from black to red to yellow to white to dark yellow](visuals/rgb_mix.gif)

*Watch the channels change. Black is all zeros; white is all 255s. The last stop is the `HI!` color.*

Notice what happened at each stop:

| RGB | Color | Why |
|---|---|---|
| `0, 0, 0` | black | no light from any channel |
| `255, 0, 0` | red | full red, no green or blue |
| `255, 255, 0` | yellow | red + green light |
| `255, 255, 255` | white | all three channels at full |
| `72, 73, 33` | dark yellow | medium red and green, little blue |

---

## 3. The vocabulary of RGB values

A color is often written in one of three equivalent ways:

| Notation | Example | Meaning |
|---|---|---|
| Decimal triple | `rgb(72, 73, 33)` | three values from 0 to 255 |
| Hexadecimal | `#484921` | the same three bytes in base 16 |
| Separate bytes | `48 49 21` (hex) | one byte per channel |

### A quick hexadecimal preview

**Hexadecimal** is base-16. It uses sixteen digits:

```
0 1 2 3 4 5 6 7 8 9 A B C D E F
```

- `A` = 10, `B` = 11, … `F` = 15.
- Two hex digits make exactly one byte: `00` = 0, `FF` = 255.
- So `#RRGGBB` packs three bytes into six digits.

Convert `72, 73, 33`:

```
72  =  4 × 16 + 8   =  0x48
73  =  4 × 16 + 9   =  0x49
33  =  2 × 16 + 1   =  0x21
```

So `rgb(72, 73, 33)` is `#484921`.

Some familiar values:

| Color | RGB | Hex |
|---|---|---|
| Black | `0, 0, 0` | `#000000` |
| White | `255, 255, 255` | `#FFFFFF` |
| Red | `255, 0, 0` | `#FF0000` |
| Green | `0, 255, 0` | `#00FF00` |
| Blue | `0, 0, 255` | `#0000FF` |
| Yellow | `255, 255, 0` | `#FFFF00` |
| Cyan | `0, 255, 255` | `#00FFFF` |
| Magenta | `255, 0, 255` | `#FF00FF` |

Hexadecimal is not a different color system. It is just a more compact way to write the same three bytes. You will meet it again when you build web pages.

---

## 4. From colors to pixels

A **pixel** is one dot of color on a screen.

An image is a **grid of pixels**. Each pixel stores its own RGB values.

If you zoom far enough into a photo or an emoji, you stop seeing smooth shapes and start seeing **squares**. Each square is a pixel, and each one has a color like `rgb(255, 255, 0)` or `rgb(120, 80, 40)`.

![A grid of colored pixels with one pixel highlighted, next to its RGB value and the size math for a 1000 × 1000 image](visuals/pixel_grid.svg)

*One pixel = three bytes. An image = a grid of pixels. That is where the megabytes come from.*

### Why image files are large

Take a modest **1000 × 1000** image:

```
1,000,000 pixels × 3 bytes = 3,000,000 bytes ≈ 3 MB
```

That is before any compression. A 4K photo has about 8.3 million pixels, which would be roughly **25 MB** in plain 24-bit RGB. Video multiplies that by **30 frames per second**, which is why video files are so much bigger than photos.

Real file formats (PNG, JPEG, GIF) **compress** the data. They exploit patterns — large areas of the same color, or details the eye will not miss — to store the same image in fewer bytes. But underneath, the image is still a grid of colors.

---

## 5. The same bytes, again

This chapter repeats the central lesson of Lecture 0:

| Bytes | In a text file | In an image file |
|---|---|---|
| `72 73 33` | `HI!` | one dark-yellow pixel |
| `65 66 67` | `ABC` | one muted blue-gray pixel |
| `0 0 0` | three NUL control characters | black |

Nothing in the bytes says "text" or "color." The **file format** and the **program** decide.

That is why a `.txt` file opened in an image editor looks like noise, and an image opened in a text editor looks like garbage. The bytes are not wrong. The **interpreter** is using the wrong map.

---

## 6. Where this leads

Color is the bridge from characters to **media**:

- **Images** are grids of colored pixels.
- **Video** is a sequence of images shown fast enough to look like motion — about 30 per second.
- **Music** is numbers too: pitch (frequency), duration, and loudness (amplitude) can each be stored as values.

All of it is still zeros and ones. The next chapter, [Representation](../representation/README.md), takes up video and sound in detail.

---

## 7. Common confusions

| Confusion | The fix |
|---|---|
| "RGB is like mixing paint." | Screens use **additive** light. Red + green light = yellow; red + green paint = brown. |
| "0 means full brightness." | **0 = none**, **255 = full**. `0,0,0` is black; `255,255,255` is white. |
| "A pixel is one byte." | A pixel is **three bytes** in 24-bit RGB — one byte per channel. |
| "Hex is a different color model." | Hex is just **base-16 notation** for the same RGB bytes. `#FF0000` = `rgb(255,0,0)`. |
| "`72 73 33` is always the color olive." | It is olive only when an image program reads it that way. In a text file it is `HI!`. |
| "A 3 MB image has 3 million pixels." | It has about **1 million** pixels at 3 bytes each. File size and pixel count are different. |
| "Compression changes the colors." | Lossless formats preserve them; lossy formats (JPEG) discard some detail to save space. |

---

## 8. Check yourself

**1.** How many bytes does one RGB color take, and why?

<details>
<summary>Answer</summary>

**Three bytes** — one byte each for red, green, and blue. Each byte gives 256 levels, so 24 bits total.

</details>

**2.** What color is `rgb(255, 255, 255)`? What about `rgb(0, 0, 0)`?

<details>
<summary>Answer</summary>

`255, 255, 255` is **white** (all channels full). `0, 0, 0` is **black** (no light).

</details>

**3.** Why is `rgb(72, 73, 33)` especially interesting in this lecture?

<details>
<summary>Answer</summary>

Because `72 73 33` are the ASCII codes for **`H`, `I`, and `!`**. The same three bytes spell `HI!` in a text program and make a dark yellow color in an image program.

</details>

**4.** What is `#FF0000` in decimal RGB?

<details>
<summary>Answer</summary>

**`rgb(255, 0, 0)`** — pure red. In hex, `FF` = 255 and `00` = 0.

</details>

**5.** Roughly how many bytes does a 1000 × 1000 RGB image need before compression?

<details>
<summary>Answer</summary>

About **3,000,000 bytes** (3 MB): 1,000,000 pixels × 3 bytes per pixel.

</details>

**6.** What does a pixel represent?

<details>
<summary>Answer</summary>

One **dot of color** in an image — a single RGB triple in the grid.

</details>

---

## 9. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **RGB** | Red, green, blue — the three additive color channels. |
| **Channel** | One component of a color; here, one byte from 0 to 255. |
| **Pixel** | A single dot of color in an image. |
| **Additive color** | Mixing by adding light (screens); all channels full = white. |
| **Subtractive color** | Mixing by removing light (paint, ink); all colors = black. |
| **Color depth** | Bits used per pixel; 24 bits for standard RGB. |
| **Hexadecimal** | Base-16 notation using 0–9 and A–F; two digits = one byte. |
| **Compression** | Storing the same data in fewer bytes by exploiting patterns. |
| **Image** | A grid of pixels, each with its own color. |

---

## 10. Key takeaways

1. **A color is three numbers**: red, green, and blue, each from 0 to 255.
2. **One color = 3 bytes = 24 bits.** A pixel is one color, so an image is a grid of 3-byte values.
3. **0 is none; 255 is full.** Black is `0,0,0`; white is `255,255,255`.
4. **RGB is additive**: red + green light = yellow. Do not confuse it with paint.
5. **Hex is shorthand** for the same three bytes: `#484921` = `rgb(72,73,33)`.
6. **The same bytes can be text or color.** Context — the file format and program — decides.
7. **Images are big** because every pixel costs bytes; video is many images per second.

## 11. Revision card

A one-screen summary for revision. No exercises — just the method and the facts worth remembering.

### The method

1. Take the three channel values, each from 0 to 255.
2. Divide each by 16: the quotient is the first hex digit, the remainder the second.
3. Write the three pairs together as `#RRGGBB`.

```text
72 = 4×16 + 8 -> 0x48
73 = 4×16 + 9 -> 0x49
33 = 2×16 + 1 -> 0x21
rgb(72, 73, 33) -> #484921
```

### Numbers to remember

| Idea | Value |
|---|---|
| Channels | 3: red, green, blue |
| Each channel | 1 byte, 0 to 255 |
| One color | 3 bytes = 24 bits |
| Black | `0, 0, 0` = `#000000` |
| White | `255, 255, 255` = `#FFFFFF` |
| Red | `255, 0, 0` = `#FF0000` |
| Yellow | `255, 255, 0` = `#FFFF00` |
| One hex pair | 1 byte: `00` = 0, `FF` = 255 |
| `HI!` pixel | `72, 73, 33` = `#484921` |
| 1000 × 1000 image | ~3,000,000 bytes = ~3 MB |
| Raw 4K photo | ~8.3 million pixels, ~25 MB |
| Video | ~30 frames per second |

### The one sentence

> Three bytes make a color: 0 is none, 255 is full, and `#RRGGBB` is the same three bytes in hex.

## What's next

- **[Representation](../representation/README.md)** (50:17) — video as sequences of images, music as numbers, and how file formats provide context.
- Then [Algorithms](../algorithms/README.md), [Pseudocode](../pseudocode/README.md), and Scratch.

---

*Notes based on the Lecture 0 transcript and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>); chapter timestamps taken from the video's chapter metadata.*
