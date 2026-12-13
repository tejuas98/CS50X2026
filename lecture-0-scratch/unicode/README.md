# Lecture 0 — Unicode chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **40:52 – 44:57**
> Previous: [ASCII](../ascii/README.md) · Next: [Color](../color/README.md) (44:57)

## Start here: ASCII runs out of room

ASCII gives us 128 codes. That is enough for English letters, digits, and common punctuation — and not much else.

Look at your keyboard. Now think about everything you might want to write:

- `é`, `ñ`, `ü` — accented letters
- `α`, `β`, `λ` — Greek
- `я`, `д` — Cyrillic
- `שלום` — Hebrew
- `مرحبا` — Arabic
- `你好` — Chinese
- `こんにちは` — Japanese
- `안녕하세요` — Korean
- `😀`, `😂`, `❤️` — emoji

None of those fit in the original 128 ASCII codes. The world needed a bigger map.

**Unicode** is that bigger map: a single standard that aims to represent **all human language — past, present, and future** — plus symbols and emoji.

![Unicode as a large box containing the smaller ASCII box, with code points for A, é, λ, and 中](visuals/unicode_superset.svg)

*Unicode is a superset of ASCII. The first 128 code points are identical, so old English text still works.*

---

## 1. Why not just use more ASCII codes?

A byte has **256** possible patterns, and standard ASCII uses only **128**. Why not use the other half?

People tried. The upper half of the byte became **extended ASCII**, but different companies and countries filled it differently:

- one system used code 233 for `é`;
- another used the same code for a box-drawing character;
- another used it for something else entirely.

The result was incompatible text. A file written on one machine showed gibberish on another. Extending ASCII locally did not solve the global problem.

The real problem is bigger than one byte. Even 256 codes cannot hold every character in every writing system. Unicode needed a much larger design.

---

## 2. What Unicode is

Unicode is maintained by the **Unicode Consortium**, an organization whose stated goal is a digital representation of all human language.

Two ideas make it work:

1. **Every character gets a number**, called a **code point**.
2. **The number is standardized**, but the way it is stored and drawn can vary.

A code point is usually written in hexadecimal with a `U+` prefix:

| Character | Code point | Decimal |
|---|---|---:|
| `A` | `U+0041` | 65 |
| `é` | `U+00E9` | 233 |
| `λ` | `U+03BB` | 955 |
| `中` | `U+4E2D` | 20,013 |
| `😂` | `U+1F602` | 128,514 |

The code point is the **identity** of the character. It is not necessarily the bytes you store on disk — that depends on the encoding.

### How many characters?

Unicode's code space runs from `U+0000` to `U+10FFFF`. That is **1,114,112 possible code points** — about 1.1 million.

Not all of them are assigned. More than **150,000** characters have been assigned so far, and the consortium adds more over time, including new emoji.

The lecture frames this as "16, 24, or even 32 bits per character" and notes that 32 bits gives roughly **4 billion** possible patterns. That is the size of a 32-bit space, not the size of Unicode. The actual standard caps code points at `U+10FFFF` so that every character fits in a manageable range.

### Unicode contains ASCII

The first 128 Unicode code points are **exactly the ASCII codes**. `A` is still `U+0041`, which is still 65.

That backward compatibility is deliberate: an old ASCII file is valid Unicode text. Nothing needed to be thrown away.

---

## 3. Code points vs. encodings

This distinction trips people up, so it is worth slowing down.

A **code point** is an abstract number: "the character 😂 is number 128,514."

An **encoding** is a rule for turning that number into bytes. Common encodings:

| Encoding | How it stores a code point | Notes |
|---|---|---|
| **UTF-8** | 1–4 bytes, variable length | Most common on the web; ASCII characters stay 1 byte |
| **UTF-16** | 2 or 4 bytes | Used internally by some languages and systems |
| **UTF-32** | Always 4 bytes | Simple, but wastes space |

In **UTF-8**, the code point `U+1F602` (😂) becomes four bytes:

```
F0 9F 98 82
```

If you interpret those four bytes as one big-endian 32-bit integer, you get:

```
4,036,991,106
```

That is the number on the lecture slide. It is **not** the code point 128,514 — it is the four UTF-8 bytes viewed as a single integer. Both numbers describe the same character, at different layers:

```
character 😂
   → code point U+1F602 (128,514)
      → UTF-8 bytes F0 9F 98 82
         → 32-bit integer 4,036,991,106
```

This layering is why "the number for 😂" can have more than one answer depending on what you are measuring.

> **Good to know:** because UTF-8 is variable-length, "one character = one byte" is only true for ASCII. A Chinese character typically takes 3 bytes in UTF-8; an emoji takes 4.

---

## 4. Emoji are characters

Emoji look like little pictures. They are not sent as images. They are **characters** — code points in Unicode — and your device draws them using an emoji font.

That is why the same emoji looks different on different platforms:

- Apple draws its own version for iOS and macOS.
- Google draws its own version for Android.
- Microsoft draws its own version for Windows.
- Telegram may animate its version.

Same code point, same bytes, different **glyph**.

![Three cards labeled iOS, Android, and Telegram, each drawing the same laughing-crying face differently, with the same bytes above](visuals/emoji_render.gif)

*The bytes at the top never change. Each platform supplies its own artwork.*

This is the same idea as fonts for letters. The letter `A` is one character, but Times New Roman, Helvetica, and Comic Sans draw it differently. Emoji are just a very graphical font.

It also means emoji are **open to interpretation**. Unicode defines a name and a general concept — "face with tears of joy" — but not the exact artwork, and not exactly how a person will read it.

### Why so many emoji?

Once you have a million possible code points, you have room to spare. Emoji became a way to use that room for people, places, objects, and emotions that transcend language.

The consortium adds new ones over time. Your phone may show a placeholder box for an emoji that is newer than your operating system — the code point exists, but the font on your device does not have a drawing for it yet.

---

## 5. What this means in practice

- **Text files are bytes.** The encoding tells software how to group those bytes into code points.
- **The same bytes can decode differently** under different encodings. This is the classic "mojibake" problem: `Ã©` appearing where `é` was intended.
- **UTF-8 is the default** almost everywhere on the web. If you write a file in UTF-8 and read it in UTF-8, the world works.
- **Character count is not byte count.** A string of 10 emoji is 10 characters but 40 bytes in UTF-8.
- **The standard defines identity, not appearance.** A code point is stable; the glyph is a design choice.

---

## 6. Common confusions

| Confusion | The fix |
|---|---|
| "Unicode and UTF-8 are the same thing." | Unicode is the **character set** (the map of code points). UTF-8 is one **encoding** of that set into bytes. |
| "One Unicode character is always 4 bytes." | UTF-8 is **variable-length**: 1–4 bytes. ASCII characters take 1 byte. |
| "The number 4,036,991,106 is the code point of 😂." | It is the four **UTF-8 bytes** read as a 32-bit integer. The code point is **128,514** (`U+1F602`). |
| "Emoji are images." | They are **characters**, drawn by an emoji font. |
| "Unicode replaced ASCII." | It **contains** ASCII. The first 128 code points are the same. |
| "All platforms draw an emoji the same way." | The code point is standardized; the **artwork** is not. |
| "A missing glyph means the character does not exist." | The code point may exist, but your **font** may not have a drawing for it. |

---

## 7. Check yourself

**1.** Why couldn't ASCII simply be extended to cover the world's languages?

<details>
<summary>Answer</summary>

A byte has only **256** patterns, and standard ASCII already uses 128. Different "extended ASCII" tables used the remaining codes **in incompatible ways**, and 256 codes are far too few for all writing systems anyway.

</details>

**2.** What is a Unicode **code point**?

<details>
<summary>Answer</summary>

The **number** Unicode assigns to a character, written like `U+1F602`. It identifies the character independently of how it is stored or drawn.

</details>

**3.** What is the difference between Unicode and UTF-8?

<details>
<summary>Answer</summary>

**Unicode** is the standard character set — the map from characters to code points. **UTF-8** is an encoding that turns those code points into bytes (using 1–4 bytes each).

</details>

**4.** How many bytes does `😂` take in UTF-8, and what are they?

<details>
<summary>Answer</summary>

**Four bytes:** `F0 9F 98 82`.

</details>

**5.** Why does the same emoji look different on iOS and Android?

<details>
<summary>Answer</summary>

Because Unicode standardizes the **character**, not the **artwork**. Each platform supplies its own font/glyph for the same code point.

</details>

**6.** Is Unicode a superset of ASCII? What does that mean for old files?

<details>
<summary>Answer</summary>

Yes. The first **128** code points are identical to ASCII, so old ASCII text is valid Unicode and still displays correctly.

</details>

---

## 8. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **Unicode** | A standard character set covering the world's writing systems, symbols, and emoji. |
| **Unicode Consortium** | The organization that maintains the Unicode standard. |
| **Code point** | The number Unicode assigns to a character, e.g. `U+1F602`. |
| **Encoding** | A rule for storing code points as bytes (UTF-8, UTF-16, UTF-32). |
| **UTF-8** | A variable-length encoding using 1–4 bytes per code point; dominant on the web. |
| **UTF-16 / UTF-32** | Encodings using 2 or 4 bytes per code unit; common internally, less common for files. |
| **Glyph** | The visual drawing of a character in a particular font. |
| **Emoji font** | A font whose glyphs are colorful pictures rather than letterforms. |
| **Superset** | A set containing everything in another set; Unicode contains ASCII. |
| **Mojibake** | Garbled text caused by decoding bytes with the wrong encoding. |

---

## 9. Key takeaways

1. **ASCII's 128 codes cannot represent the world.** Unicode is the universal replacement.
2. **Every character has a code point** — a stable number such as `U+0041` or `U+1F602`.
3. **Unicode is a superset of ASCII**: the first 128 code points match, so old text survives.
4. **Code points are not bytes.** UTF-8 turns a code point into **1–4 bytes**; ASCII characters stay at one byte.
5. **Emoji are characters, not images.** The platform's font decides how they look.
6. **Unicode standardizes identity; fonts supply appearance.** That is why the same emoji can look different everywhere.

## 10. Revision card

A one-screen summary for revision. No exercises — just the method and the facts worth remembering.

### The method

1. Find the character's **code point**: the number Unicode assigns it.
2. Encode that number with **UTF-8**, which uses 1 to 4 bytes.
3. Store the bytes; the platform's **font** draws the glyph.

```text
😂 -> U+1F602 (128,514) -> F0 9F 98 82 (4 bytes)
```

### Numbers to remember

| Idea | Value |
|---|---|
| Code space | `U+0000` to `U+10FFFF`, 1,114,112 code points |
| Assigned so far | more than 150,000 characters |
| ASCII inside Unicode | the first 128 code points, same numbers |
| `A` | `U+0041` = 65 |
| `é` | `U+00E9` = 233 |
| `中` | `U+4E2D` = 20,013 |
| `😂` | `U+1F602` = 128,514 |
| `😂` in UTF-8 | `F0 9F 98 82`, 4 bytes |
| UTF-8 width | 1 to 4 bytes per code point |

### The one sentence

> A code point is the character's identity; UTF-8 is how that number becomes bytes, and the font decides how it looks.

## What's next

- **[Color](../color/README.md)** (44:57) — how to represent red, green, blue, and every shade in between with numbers.
- Then [Representation](../representation/README.md), [Algorithms](../algorithms/README.md), [Pseudocode](../pseudocode/README.md), and Scratch.

---

*Notes based on the Lecture 0 transcript and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>); chapter timestamps taken from the video's chapter metadata.*
