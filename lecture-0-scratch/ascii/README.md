# Lecture 0 — ASCII chapter

> Part of **CS50x 2026** · Lecture 0: Scratch
> Video: <https://youtu.be/UuIEbpQms8o> · Chapter: **29:46 – 40:52**
> Previous: [Binary](../binary/README.md) · Next: [Unicode](../unicode/README.md) (40:52)

## Start here: how do you store a letter?

A computer has switches. Each switch is on or off — one or zero. Binary gives us a way to turn those switches into a **number**.

But a letter is not a number. So how can the letter `A` live inside a machine that only knows zeros and ones?

The answer is a **mapping**: a giant agreed-upon list that says

> this pattern of bits means this character.

That list is **ASCII** — the American Standard Code for Information Interchange. It assigns a number to every English letter, digit, and common punctuation mark, and then we store those numbers as bytes.

![HI! encoded as three cards: H = 72 = 01001000, I = 73 = 01001001, ! = 33 = 00100001](visuals/hi_ascii.svg)

*Once people agree on the map, `HI!` becomes three numbers, and three numbers become 24 bits.*

The key idea for this whole chapter: **bits have no meaning by themselves**. Meaning comes from the standard everyone agrees to use — and from the program that interprets the bits.

---

## 1. The problem: 01000001 could be anything

Imagine the byte `01000001`.

- Open a **word processor** and that pattern should appear as the capital letter `A`.
- Open a **calculator** and the same pattern should be the number `65`.
- Open **Photoshop** and that pattern might be part of a color.
- Put it in a **sound file** and it might be part of a waveform.

The bits do not change. Only the **interpretation** changes.

That is why, when you write code, you sometimes have to tell the computer what kind of data you are handing it: this is text, this is a number, this is an image. The file type and the program provide the context.

So the question is not "what number is `A`?" The question is "what number did everyone agree that `A` should be?"

---

## 2. The fix: a standard mapping

In the 1960s, a group of American standards committees sat down and wrote out that agreement. The result was **ASCII**.

- It lists characters and their numbers side by side.
- Everyone building computers and software could then use the same list.
- A message typed on one machine would display correctly on another, because both machines looked up the same numbers in the same table.

Some of the assignments are famous:

| Character | Decimal | Binary |
|---|---:|---|
| `A` | 65 | `01000001` |
| `B` | 66 | `01000010` |
| `C` | 67 | `01000011` |
| `a` | 97 | `01100001` |
| `b` | 98 | `01100010` |
| `0` | 48 | `00110000` |
| `1` | 49 | `00110001` |
| space | 32 | `00100000` |
| `!` | 33 | `00100001` |

Two things are worth noticing right away:

1. **`A` is 65, not 1.** It would have been tidy if `A` were 1 and `B` were 2, but the standard grew out of existing equipment and conventions. What matters is that the pattern is **consistent**: once `A` is 65, `B` is 66, `C` is 67, and so on.
2. **Uppercase and lowercase are separate codes.** `A` is 65 and `a` is 97. They are not the same character with a "capital" flag; they are two entries in the table.

ASCII originally defined **128 codes**, numbered **0 through 127**. That fits in **7 bits**. Modern computers store each code in an **8-bit byte**, with the highest bit left at 0. So one ASCII character generally costs one byte.

> The full 128-entry table — decimal, hex, and character — is in **[ascii-table.md](ascii-table.md)**. You do not need to memorize it. You need to understand how it is organized.

---

## 3. Worked example: why `A` is 65

Take the byte `01000001` and put the place values back above the bits:

| 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |

Only two columns are on: **64** and **1**.

```
64 + 1 = 65
```

So `01000001` is the number **65**, and ASCII says 65 means `A`.

Now do `B`:

| 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |

```
64 + 2 = 66
```

And `C`:

| 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 0 | 0 | 1 | 1 |

```
64 + 2 + 1 = 67
```

The uppercase alphabet runs from **65 (`A`)** to **90 (`Z`)**. The lowercase alphabet runs from **97 (`a`)** to **122 (`z`)**. The digits `0`–`9` run from **48** to **57**. None of these ranges is an accident — they were laid out to keep related characters close together.

---

## 4. Worked example: `HI!` as a text message

The lecture's example is three characters: `H`, `I`, and `!`. Three characters means **three bytes**.

| Character | Place values that are on | Decimal | Binary |
|---|---|---:|---|
| `H` | 64 + 8 | 72 | `01001000` |
| `I` | 64 + 8 + 1 | 73 | `01001001` |
| `!` | 32 + 1 | 33 | `00100001` |

Put the bytes in order and you have the message:

```
01001000 01001001 00100001
```

To a human looking at raw bits, that is just a wall of zeros and ones. To a phone that knows ASCII, it is a lookup:

```
72  → H
73  → I
33  → !
```

which displays as **`HI!`**.

![Typing HI! one character at a time; each character gets a decimal code and a byte](visuals/ascii_type.gif)

*Typing one character at a time. The text box shows what the human sees; the cards show what the machine stores.*

This is exactly what happens when you send a text message: your phone encodes the characters as numbers and bytes, the network carries the bytes, and the receiver's phone decodes them using the same table.

---

## 5. The 32 trick: changing case with one bit

Compare `A` and `a`:

| Character | Decimal | Binary |
|---|---:|---|
| `A` | 65 | `01000001` |
| `a` | 97 | `01100001` |

The only difference is the **32's place**. `A` has a 0 there; `a` has a 1.

```
97 − 65 = 32
```

And the pattern repeats:

| Uppercase | Decimal | Lowercase | Decimal | Difference |
|---|---:|---|---:|---:|
| `A` | 65 | `a` | 97 | 32 |
| `B` | 66 | `b` | 98 | 32 |
| `C` | 67 | `c` | 99 | 32 |
| `Z` | 90 | `z` | 122 | 32 |

This is not a coincidence. The people who designed ASCII placed the lowercase block exactly 32 above the uppercase block, so that **flipping a single bit** changes the case.

That is a useful hardware trick: converting `A` to `a` does not require a lookup table or a special circuit. It requires setting the 32 bit to 1. Clearing it goes back to uppercase.

> Watch out: this works for **letters**, because the standard was designed that way. It does not mean "subtract 32" is a general rule for all text.

---

## 6. What is actually in the 128 codes?

ASCII is more than the alphabet. The 128 codes fall into groups:

| Range | What it holds | Examples |
|---|---|---|
| 0–31 | **Control characters** — instructions, not visible symbols | newline (10), tab (9), carriage return (13), bell (7) |
| 32 | **Space** | the blank between words |
| 33–47 | Punctuation and symbols | `!` (33), `"` (34), `#` (35) |
| 48–57 | Digits | `0` (48) through `9` (57) |
| 58–64 | More punctuation | `:` (58), `;` (59), `?` (63), `@` (64) |
| 65–90 | Uppercase letters | `A` (65) through `Z` (90) |
| 91–96 | Brackets and symbols | `[` (91), `\` (92), `]` (93) |
| 97–122 | Lowercase letters | `a` (97) through `z` (122) |
| 123–126 | More symbols | `{` (123), `|` (124), `}` (125), `~` (126) |
| 127 | **DEL** | delete |

A few details worth knowing:

- **Control characters** are codes that tell a device to do something rather than print a glyph. A newline is not a visible character; it moves the cursor to the next line.
- **`DEL` (127)** historically meant "delete the previous character" on paper tape. It is the last of the original 128 codes.
- **The first bit is always 0** in standard ASCII, because the codes only need 7 bits.

### What about codes 128–255?

A byte can hold **256** patterns, so there is room for another 128 codes. Standard ASCII does not define them.

Over the years, many different "extended ASCII" tables appeared. They used the upper half for accented letters, box-drawing characters, and other symbols — but they **disagreed with each other**. The same byte could mean `é` on one system and something else on another. That incompatibility is one of the reasons Unicode was created.

---

## 7. The volunteer demo: spelling `BOW`

In the lecture, eight volunteers came on stage. Each person held one **bit** — a sheet of paper with a place value — and the audience read their raised hands as a byte.

The place values, left to right, were:

```
128  64  32  16  8  4  2  1
```

A raised hand meant **1**. A hand down meant **0**.

Three rounds produced three bytes:

| Round | Raised place values | Decimal | Binary | Character |
|---|---|---:|---|---|
| 1 | 64 + 2 | 66 | `01000010` | `B` |
| 2 | 64 + 8 + 4 + 2 + 1 | 79 | `01001111` | `O` |
| 3 | 64 + 16 + 4 + 2 + 1 | 87 | `01010111` | `W` |

The volunteers spelled **`BOW`** — and Malan invited them to take a bow.

The point is not the word. The point is that **eight independent switches, following one shared standard, can transmit a message**. That is what a byte is: eight bits with an agreed meaning.

---

## 8. Why ASCII is not enough

ASCII was designed for English. It covers:

- the 26 uppercase letters,
- the 26 lowercase letters,
- the digits,
- common punctuation,
- and a set of control codes.

It does **not** cover:

- accented letters such as `é`, `ñ`, or `ü`,
- Greek, Cyrillic, Arabic, Hebrew, or Devanagari,
- Chinese, Japanese, or Korean characters,
- mathematical symbols beyond the basics,
- emoji.

There are only 128 standard codes, and English already uses most of them. The world's writing systems need far more room. Extending ASCII in different directions produced incompatible tables rather than one solution.

That is the problem **Unicode** solves: one universal standard that assigns a number — a **code point** — to every character in every writing system, plus symbols and emoji. We will look at it in the next chapter.

---

## 9. Context is everything

The deepest idea in this chapter is not any particular code. It is this:

> **The same bits can mean different things in different contexts.**

| Context | `01000001` means |
|---|---|
| A text editor | the letter `A` |
| A calculator | the number 65 |
| An image editor | one component of a pixel's color |
| A sound file | one sample in a waveform |

Nothing inside the byte tells you which one it is. The **program** and the **file format** decide.

This is why opening a file in the wrong application produces garbage: the bytes are fine, but the interpreter is using the wrong map. It is also why file extensions like `.txt`, `.png`, and `.mp3` matter — they tell the system how to interpret the bytes.

---

## 10. Common confusions

| Confusion | The fix |
|---|---|
| "`A` is stored as the letter A." | It is stored as the **number 65**, which is stored as bits. The letter is a display choice. |
| "ASCII and Unicode are the same." | ASCII is a **128-code** English-oriented standard. Unicode is a much larger standard covering the world's scripts. |
| "One character always takes one byte." | In ASCII, yes. In Unicode encodings such as UTF-8, a character can take **one to four bytes**. |
| "The character `7` and the number 7 are the same." | No. The character `7` is code **55**; the number 7 is the value `00000111`. |
| "Uppercase and lowercase are unrelated." | They are **32 apart** by design, so one bit flips the case. |
| "Codes 128–255 are part of standard ASCII." | They are **extended** codes, and different systems defined them differently. |
| "The bits themselves know they are text." | They do not. **Context** gives them meaning. |

---

## 11. Check yourself

**1.** Why does a computer need a standard like ASCII to store text?

<details>
<summary>Answer</summary>

Because computers store only **numbers** (ultimately, bits). A standard mapping lets everyone agree that a given number means a given character, so text can be stored and exchanged consistently.

</details>

**2.** What is `01000001` in decimal, and what character does ASCII assign to it?

<details>
<summary>Answer</summary>

`01000001` = **64 + 1 = 65**, which ASCII assigns to the capital letter **`A`**.

</details>

**3.** How many bytes are needed for the message `HI!` in ASCII, and what are their decimal values?

<details>
<summary>Answer</summary>

**Three bytes** — one per character: `H` = **72**, `I` = **73**, `!` = **33**.

</details>

**4.** What is the relationship between uppercase and lowercase letters in ASCII?

<details>
<summary>Answer</summary>

Each lowercase letter is exactly **32 more** than its uppercase counterpart, so the two differ by a single bit — the 32's place.

</details>

**5.** How many codes does standard ASCII define, and why is that a limitation?

<details>
<summary>Answer</summary>

**128 codes** (0–127). That is enough for English letters, digits, and common punctuation, but not for accented characters, other writing systems, or emoji.

</details>

**6.** The byte `01000001` appears in a calculator program. What does it mean there?

<details>
<summary>Answer</summary>

It means the **number 65**. The same bits can represent a letter, a number, a color component, or something else — the program supplies the interpretation.

</details>

---

## 12. Vocabulary introduced in this chapter

| Term | Meaning |
|---|---|
| **ASCII** | American Standard Code for Information Interchange — the mapping of 128 characters to the numbers 0–127. |
| **Character code** | The number assigned to a character (e.g., `A` = 65). |
| **Encoding** | A standard way of representing information as numbers and bits. |
| **Decoding** | Turning stored numbers back into characters or other meaningful data. |
| **Control character** | A non-printable code (0–31) that instructs a device, e.g. newline (10) or tab (9). |
| **Printable character** | A code that produces a visible glyph (roughly 32–126). |
| **Extended ASCII** | Informal name for the conflicting tables that used codes 128–255. |
| **Context** | The interpretation a program gives to a pattern of bits. |
| **Byte** | Eight bits; in ASCII, one character's storage unit. |

---

## 13. Key takeaways

1. **Text is stored as numbers.** ASCII is the agreed map from characters to numbers.
2. **`A` is 65, `B` is 66, `C` is 67** — consistent, not magical. Each code is just a byte.
3. **One ASCII character = one byte.** `HI!` is three bytes: 72, 73, 33.
4. **Lowercase is 32 above uppercase**, so a single bit flips the case.
5. **Standard ASCII has 128 codes**, enough for English but not for the world — which is why Unicode comes next.
6. **Bits have no built-in meaning.** Context decides whether they are text, a number, a color, or sound.

## 14. Revision card

A one-screen summary for revision. No exercises — just the method and the numbers worth remembering.

### The method

**Character → bits**

1. Look up the character's decimal code in the ASCII table.
2. Convert that decimal to binary with the place values `128 64 32 16 8 4 2 1`.

```text
H -> 72 -> 64 + 8 -> 01001000
```

**Bits → character**

1. Add the place values under the `1`s.
2. Look the total up in the ASCII table.

```text
01001001 -> 64 + 8 + 1 = 73 -> I
```

### Numbers to remember

| Idea | Value |
|---|---|
| `A` | **65** = `01000001` |
| `Z` | **90** |
| `a` | **97** = `01100001` |
| `z` | **122** |
| Uppercase vs lowercase | **32** apart (the 32's bit) |
| Digits `0`–`9` | **48–57** |
| Space | **32** |
| `!` | **33** |
| ASCII codes | **128** (`0–127`), stored in 1 byte |
| Control characters | **0–31** (newline 10, tab 9, carriage return 13) |

### The one sentence

> ASCII is an agreed table from numbers to characters: the machine stores the number, the program draws the character.

> **Same bits, different meaning.** `01000001` is `A` in a text editor, `65` in a calculator, and part of a color in an image editor.

## What's next

- **[Unicode](../unicode/README.md)** (40:52) — one standard for every writing system, plus emoji.
- Then [Color](../color/README.md), [Representation](../representation/README.md), [Algorithms](../algorithms/README.md), [Pseudocode](../pseudocode/README.md), and Scratch.

---

*Notes based on the Lecture 0 transcript and CS50's official lecture notes (<https://cs50.harvard.edu/x/notes/0/>); chapter timestamps taken from the video's chapter metadata.*
