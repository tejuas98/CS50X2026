# Lecture 0 — Representation chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **50:17 – 55:23**
> Previous: [Color](../color/README.md) · Next: [Algorithms](../algorithms/README.md)

## Overview

By this point the lecture has represented **numbers**, **letters**, and **colors/images** with zeros and ones. This chapter zooms out and asks: what about **video** and **music**?

The answer is the same trick at a higher level: **store numbers, and agree on how to interpret them**. A video is a sequence of images. Music can be described with numbers for pitch, duration, and loudness. File formats supply the context that tells software which interpretation to use.

> "At the end of the day, computers only have zeros and ones at their disposal. So the answer to how can we represent X is going to somehow involve permuting those zeros and ones into patterns." — the lecture

---

## 1. A hierarchy of representation

The lecture builds upward, one layer at a time:

| Layer | Built from |
|---|---|
| Bits | 0 and 1 |
| Numbers | Binary place values |
| Text | Numbers mapped by ASCII/Unicode |
| Colors | Three bytes: red, green, blue |
| Images | A grid of colored pixels |
| Video | Many images shown in sequence |
| Music | Numbers describing sound |

Each layer **abstracts away** the details of the layer below. You do not need to think about individual bits to watch a video — but the video is still bits underneath.

---

## 2. Video: a flipbook in a computer

- A **video** is a sequence of **images** displayed rapidly one after another.
- The lecture compares it to a **flipbook**: draw slightly different pictures on each page, flip quickly, and your brain perceives motion.
- The old term **motion pictures** is literal: moving pictures.
- The lecture uses roughly **30 images per second** as a heuristic. (Film is often 24 fps; video is commonly 30 or 60 fps.)

Each image is called a **frame**, and the number of frames per second is the **frame rate**. Because every frame is a grid of RGB pixels, video is extremely data-heavy before compression.

### How big is raw video?

A single 1920 × 1080 frame has about 2,073,600 pixels. At 3 bytes per pixel:

```
2,073,600 × 3 bytes  = 6,220,800 bytes  ≈ 6.2 MB per frame
6.2 MB × 30 frames   = about 186 MB per second
```

Real video files are far smaller because **compression** exploits the fact that consecutive frames are usually very similar. The raw numbers show why compression is essential.

---

## 3. Music: turning sound into numbers

Sound is a pressure wave. To store it digitally, a computer must capture that wave as numbers.

The lecture offers a deliberately simple model: represent each **note** with **three numbers**:

| Number | What it controls |
|---|---|
| **Frequency** (pitch) | How high or low the note sounds |
| **Duration** | How long the note is held |
| **Amplitude** (loudness) | How loud the note is |

If the sender and receiver agree on those three values — for example, each stored in a range like 0–255 — the receiver can reproduce the intended note.

> **Reality check:** the three-number model is a simplification, closer to a musical **score** (or MIDI) than to a recording. Real digital audio stores **samples** of the sound wave — often 44,100 per second — with a number for the wave's amplitude at each instant. Formats such as WAV, MP3, and AAC encode those samples, usually with compression.

Either way, the core idea is the same: **music is numbers plus an agreed interpretation**.

---

## 4. Context decides what the bits mean

A recurring theme of Lecture 0: **bits have no inherent meaning**.

- The number **65** can be the letter **`A`** (ASCII) or the number **65**.
- The bytes **72, 73, 33** can spell **`HI!`** in a text file or describe a dark yellow color in an image.
- The same sequence of bytes could be part of a document, a photo, or a program.

What supplies the context?

- **The program** that opens the file — a text editor, an image viewer, a video player.
- **The file format** — `.txt`, `.gif`, `.jpg`, `.docx`, `.mp4`, `.wav`, and so on.
- **The programmer's instructions** — code that says "read these bytes as characters" or "read them as RGB values."

The file extension is a hint; the software uses the format to choose the right interpreter. This is why opening a file in the wrong program produces garbage instead of the intended content.

---

## 5. A quick recap of bases

A student asks how base-10, base-2, and base-1 relate. The lecture's answer:

| System | Name | Digits available |
|---|---|---|
| Base-10 | Decimal | 0–9 (ten digits) |
| Base-2 | Binary | 0–1 (two digits) |
| Base-1 | Unary | One symbol, repeated |

They are all the same place-value idea with a different number of digits. The number **255** shows the trade-off:

- **Decimal:** `255` — 3 digits
- **Binary:** `11111111` — 8 bits
- **Unary:** 255 marks — 255 symbols

Binary needs more digits than decimal but far fewer than unary. That is why computers use it.

---

## 6. Why representation matters

1. **Standards enable sharing.** ASCII, Unicode, RGB, JPEG, and MP3 work because many systems agree on the same interpretation.
2. **Abstraction enables complexity.** Video is built from images, images from pixels, pixels from RGB bytes, bytes from bits. Each layer hides the layer below.
3. **The choice of representation has costs.** More pixels or more samples means higher quality but larger files; compression trades some quality or computation for size.
4. **The same bits can serve many purposes.** Meaning comes from context, not from the bits themselves.

---

## 7. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Representation** | A convention for encoding information as bits. |
| **File format** | A standard describing how bytes in a file should be interpreted. |
| **Frame** | One image in a video. |
| **Frame rate** | Frames per second (fps); the lecture uses about 30. |
| **Resolution** | The pixel dimensions of an image or video frame (e.g., 1920 × 1080). |
| **Pixel** | One dot of color, made of RGB values. |
| **Frequency / pitch** | How high or low a sound is. |
| **Amplitude / loudness** | How strong or loud a sound is. |
| **Duration** | How long a note lasts. |
| **Sample** | One measured value of a sound wave in digital audio. |
| **Compression** | Encoding data in fewer bytes by exploiting redundancy. |
| **Motion pictures** | The literal old name for movies: images that appear to move. |

---

## 8. Key takeaways

1. **Every medium is bits plus an interpretation**: numbers, text, images, video, and music.
2. **Video is a sequence of images** — a digital flipbook — shown fast enough to create the illusion of motion.
3. **Music can be represented as numbers** for pitch, duration, and loudness; real audio formats sample the sound wave.
4. **File formats and programs provide context**; the same bytes can be text, color, or something else.
5. **Abstraction lets us build upward**: bits → numbers → text/colors → images → video/music.
6. **Compression matters** because raw media — especially video — is enormous.

## What's next

- **[Algorithms](../algorithms/README.md)** (55:23) — the phone-book problem, linear vs binary search, and big-O notation.
- Then Pseudocode and Scratch.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
