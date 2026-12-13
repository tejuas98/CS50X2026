# Lecture 0 — Representation chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **50:17 – 55:23**
> Previous: [Color](../color/README.md) · Next: [Algorithms](../algorithms/README.md) (55:23)

## Start here: how do you store a movie?

At this point we have built up a chain:

- bits → numbers
- numbers → letters
- letters → every language and emoji
- numbers → colors → images

Now the lecture goes one level higher. How do you store **video**? How do you store **music**?

The answer is the same trick again, just layered on top of what came before:

> **Store numbers. Agree on how to interpret them.**

A video is a sequence of **images**. Each image is a grid of **pixels**. Each pixel is three **bytes**. Each byte is eight **bits**. Music is numbers describing a sound wave.

![A ladder from bits through numbers, text, color, images, and video up to sound, with examples at each layer](visuals/representation_ladder.svg)

*Each layer is built from the layer below it. This is abstraction: you use the higher level without thinking about the lower one.*

---

## 1. The hierarchy of representation

The whole lecture has been climbing this ladder:

| Layer | Built from | Example |
|---|---|---|
| **Bits** | on/off switches | `0 1 0 0 1 0 1 0` |
| **Numbers** | binary place values | `65` |
| **Text** | numbers mapped by ASCII/Unicode | `A`, `HI!` |
| **Color** | three bytes: red, green, blue | `rgb(72, 73, 33)` |
| **Images** | a grid of colored pixels | a photo |
| **Video** | many images shown in sequence | a movie |
| **Sound** | numbers describing pitch, duration, loudness | a song |

Each layer **abstracts away** the details below it. When you watch a video, you do not think about pixels; when you edit a photo, you do not think about bits. But they are always there.

This is the same strategy compilers, operating systems, and the internet use. Build a reliable layer, then build on top of it without worrying about the layer underneath.

---

## 2. Video: a digital flipbook

A **video** is a sequence of **images** displayed rapidly, one after another.

The lecture compares it to a **flipbook**: draw a slightly different picture on each page, flip the pages quickly, and your brain perceives motion.

- Each still image is called a **frame**.
- The number of frames shown per second is the **frame rate**, measured in **fps**.
- The lecture uses roughly **30 images per second** as a rule of thumb. Film is often 24 fps; modern video is commonly 30 or 60 fps.
- The old term **motion pictures** is literal: pictures that appear to move.

![A red ball moving across twelve frames, with a film strip of thumbnails filling in below](visuals/flipbook.gif)

*The frames never move. They are shown in quick succession, and your brain supplies the motion.*

### Why video files are so large

Take one **1920 × 1080** frame — 1080p:

```
1920 × 1080 = 2,073,600 pixels
2,073,600 × 3 bytes = 6,220,800 bytes ≈ 6.2 MB per frame
```

At 30 frames per second:

```
6.2 MB × 30 = about 186 MB per second
```

That is **raw** video, before compression. A two-hour movie would be enormous. Real video files are far smaller because **compression** exploits two facts:

1. Consecutive frames are usually very similar. Instead of storing every pixel again, the encoder can store "this block moved slightly" or "nothing changed."
2. Human eyes are more sensitive to some details than others, so some information can be discarded without being noticed.

That is why a video player can show a 4 GB movie instead of a 1 TB one. The bits are still there — just stored more cleverly.

---

## 3. Music: turning sound into numbers

Sound is a **pressure wave** traveling through the air. A microphone converts that wave into an electrical signal; a computer converts the signal into numbers.

The lecture offers a deliberately simple model: describe each **note** with three numbers.

| Number | What it controls | Intuition |
|---|---|---|
| **Frequency** (pitch) | How high or low the note sounds | Which piano key is pressed |
| **Duration** | How long the note lasts | How long the key is held |
| **Amplitude** (loudness) | How loud the note is | How hard the key is hit |

If the sender and receiver agree on the meaning of those three values — say, each stored in a range like 0–255 — the receiver can reproduce the intended note. A file is just a long sequence of such triples.

> **Reality check:** the three-number model is a simplification, closer to a musical **score** (or MIDI) than to a recording of a real voice. Real digital audio stores **samples** of the sound wave — often **44,100 per second** for CD-quality audio — with a number for the wave's amplitude at each instant. Formats such as WAV, MP3, and AAC encode those samples, usually with compression.

Either way, the core idea is the same: **music is numbers plus an agreed interpretation**.

### The size of audio

CD-quality audio is **44,100 samples per second**, each sample **16 bits** (2 bytes), for **two channels** (stereo):

```
44,100 × 2 bytes × 2 channels = 176,400 bytes per second
≈ 10.6 MB per minute
```

That is why audio compression matters too. An MP3 throws away parts of the sound that human hearing is less likely to notice, shrinking the file dramatically.

### Audio formats: what the bytes actually look like

"MP3" is not a different kind of binary. Every audio file is zeros and ones; the **format** is the rulebook for decoding them.

| Family | Example | What it stores | 3-minute song |
|---|---|---|---|
| Uncompressed | WAV | raw PCM samples | ~31.8 MB |
| Lossless | FLAC | samples, packed tighter | ~16–22 MB |
| Lossy | MP3, AAC, Opus | only what the ear notices | ~2–7 MB |

**WAV (PCM).** Each sample records the wave's height. With 16-bit samples:

```text
2^16 = 65,536 heights, range -32,768 to +32,767
12,345 = 0011 0000 0011 1001
two bytes, little-endian: 39 30
```

The file is a header (`RIFF`, `fmt `, `data`) followed by thousands of 2-byte samples. In a hex editor you can see the samples directly.

**MP3.** No raw samples. It groups 1,152 samples, transforms them, drops frequencies the ear is unlikely to notice, then compresses the rest:

```text
FF FB 90 64 ...  frame header
... compressed data ...
FF FB 90 64 ...  next frame
```

The decoder reconstructs an approximation. That is what makes it **lossy**.

**The size math.**

```text
WAV:         44,100 × 2 bytes × 2 channels = 176,400 bytes/s
             176,400 × 180 s = 31,752,000 bytes ≈ 31.8 MB

MP3 128kbps: 128,000 bits/s ÷ 8 = 16,000 bytes/s
             16,000 × 180 s = 2,880,000 bytes ≈ 2.9 MB
```

About **11× smaller**.

| Format | Bitrate | 3-min size |
|---|---:|---:|
| WAV | 1,411 kbps | ~31.8 MB |
| FLAC | ~700–900 kbps | ~16–22 MB |
| MP3 | 320 kbps | ~7.2 MB |
| MP3 | 128 kbps | ~2.9 MB |
| AAC / Opus | 96–128 kbps | ~2–3 MB |

From largest to smallest: WAV > FLAC > MP3 320 > MP3 128 > Opus 64.

> **Key point:** compression changes the **rulebook**, not the **alphabet**. All of these are still bits.

---

## 4. Context decides what the bits mean

This is the refrain of Lecture 0: **bits have no inherent meaning**.

- The number **65** can be the letter **`A`** (ASCII) or the number **65**.
- The bytes **72, 73, 33** can spell **`HI!`** in a text file or describe a dark yellow pixel in an image.
- The same sequence of bytes could be part of a document, a photo, a song, or a program.

What supplies the context?

1. **The program** that opens the file — a text editor, an image viewer, a video player.
2. **The file format** — `.txt`, `.gif`, `.jpg`, `.docx`, `.mp4`, `.wav`, and so on.
3. **The programmer's instructions** — code that says "read these bytes as characters" or "read them as RGB values."

The file extension is a hint. The software reads the file's **format** — its internal structure and headers — to choose the right interpreter. That is why opening a file in the wrong program produces garbage instead of the intended content.

---

## 5. A quick recap of bases

A student asks how base-10, base-2, and base-1 relate. The lecture's answer:

| System | Name | Digits available |
|---|---|---|
| Base-10 | Decimal | 0–9 (ten digits) |
| Base-2 | Binary | 0–1 (two digits) |
| Base-1 | Unary | one symbol, repeated |

They are all the same **place-value** idea with a different number of digits. The number **255** shows the trade-off:

| System | Representation | Symbols used |
|---|---|---|
| Decimal | `255` | 3 digits |
| Binary | `11111111` | 8 bits |
| Unary | 255 marks | 255 symbols |

Binary needs more digits than decimal but far fewer than unary. That is why computers use it: it matches the on/off nature of electricity and stays compact.

---

## 6. Why representation matters

1. **Standards enable sharing.** ASCII, Unicode, RGB, JPEG, MP3, and MP4 work because many systems agree on the same interpretation.
2. **Abstraction enables complexity.** Video is built from images, images from pixels, pixels from RGB bytes, bytes from bits. Each layer hides the layer below.
3. **Representation has costs.** More pixels or more samples means higher quality but larger files. Compression trades some quality or computation for size.
4. **The same bits can serve many purposes.** Meaning comes from context, not from the bits themselves.

---

## 7. Common confusions

| Confusion | The fix |
|---|---|
| "A video is one big image." | A video is a **sequence of images** (frames), shown fast enough to look continuous. |
| "30 fps is exact." | It is a common rate. Film is often **24 fps**; video can be 30, 60, or other rates. |
| "Music is stored as notes." | The lecture's three-number model is a simplification. Real audio stores **samples** of the waveform. |
| "A `.mp4` extension is the format." | The extension is a **hint**. The player reads the file's internal format to interpret it. |
| "Compression is lossless." | Some formats are lossless (PNG, FLAC); others discard detail (JPEG, MP3, MP4 video). |
| "The bytes know they are video." | They do not. The **player** and **format** provide the interpretation. |
| "More data always means better quality." | Beyond a point, extra data may be invisible or inaudible. Compression can be perceptually transparent. |

---

## 8. Check yourself

**1.** What is a video, in terms of simpler media?

<details>
<summary>Answer</summary>

A **sequence of still images** — frames — shown rapidly enough that the brain perceives motion. Each frame is a grid of pixels.

</details>

**2.** What is frame rate, and what is a common value?

<details>
<summary>Answer</summary>

Frame rate is the number of **frames per second** (fps). The lecture uses about **30 fps**; film is often 24 fps.

</details>

**3.** Roughly how many bytes does one raw 1920 × 1080 RGB frame take?

<details>
<summary>Answer</summary>

About **6.2 MB**: 2,073,600 pixels × 3 bytes.

</details>

**4.** What three numbers does the lecture use to describe a musical note?

<details>
<summary>Answer</summary>

**Frequency** (pitch), **duration**, and **amplitude** (loudness).

</details>

**5.** What is the difference between the lecture's note model and real digital audio?

<details>
<summary>Answer</summary>

The note model is like a **score** (or MIDI). Real audio records **samples** of the sound wave — often 44,100 per second — and then compresses them.

</details>

**6.** What decides whether the bytes `72 73 33` are text or color?

<details>
<summary>Answer</summary>

The **program** and **file format** — the context. A text editor reads them as `HI!`; an image program reads them as one RGB pixel.

</details>

---

## 9. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Representation** | A convention for encoding information as bits. |
| **File format** | A standard describing how bytes in a file should be interpreted. |
| **Frame** | One still image in a video. |
| **Frame rate** | Frames per second (fps); about 30 in the lecture. |
| **Resolution** | Pixel dimensions of an image or video frame (e.g., 1920 × 1080). |
| **Pixel** | One dot of color, made of RGB values. |
| **Frequency / pitch** | How high or low a sound is. |
| **Amplitude / loudness** | How strong or loud a sound is. |
| **Duration** | How long a note lasts. |
| **Sample** | One measured value of a sound wave in digital audio. |
| **Compression** | Encoding data in fewer bytes by exploiting redundancy or perception. |
| **Motion pictures** | The literal old name for movies: pictures that appear to move. |
| **Abstraction** | Hiding lower-level details behind a simpler interface. |

---

## 10. Key takeaways

1. **Every medium is bits plus an interpretation**: numbers, text, images, video, and music.
2. **Video is a sequence of images** — a digital flipbook — shown fast enough to create the illusion of motion.
3. **Raw video is enormous** (roughly 186 MB per second at 1080p30), so compression is essential.
4. **Music can be modeled as numbers** for pitch, duration, and loudness; real audio samples the waveform thousands of times per second.
5. **File formats and programs provide context.** The same bytes can be text, color, video, or sound.
6. **Abstraction lets us build upward**: bits → numbers → text/colors → images → video/sound.

## 11. Revision card

A one-screen summary for revision. No exercises — just the method and the facts worth remembering.

### The method

1. Multiply width by height to get the pixels in one frame.
2. Multiply by 3 bytes for a raw RGB pixel.
3. Multiply by the frame rate for one second of video, then compress.

```text
1920 × 1080 = 2,073,600 pixels
2,073,600 × 3 = 6,220,800 bytes ≈ 6.2 MB per frame
6.2 MB × 30 = ~186 MB per second
```

### Numbers to remember

| Idea | Value |
|---|---|
| Frame rate | ~30 fps; film often 24 |
| 1080p frame | 1920 × 1080 = 2,073,600 pixels |
| Raw 1080p frame | ~6.2 MB |
| Raw 1080p video | ~186 MB per second |
| CD-quality audio | 44,100 samples per second, 16 bits (2 bytes) |
| Stereo | 2 channels |
| Raw audio size | 176,400 bytes per second ≈ 10.6 MB per minute |
| 3-minute WAV | ~31.8 MB |
| 3-minute MP3 (128 kbps) | ~2.9 MB, about 11× smaller |
| Lossy audio | decodes to an approximation, not the original samples |
| A note, lecture model | 3 numbers: frequency, duration, amplitude |
| 255 | `11111111`, 8 bits |

### The one sentence

> Every medium is numbers plus an agreed interpretation: video is images, images are pixels, and a pixel is three bytes.

## What's next

- **[Algorithms](../algorithms/README.md)** (55:23) — the phone-book problem, linear vs binary search, and big-O notation.
- Then [Pseudocode](../pseudocode/README.md) and Scratch.

---

*Notes based on the Lecture 0 transcript, the video's chapter metadata, and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>).*
