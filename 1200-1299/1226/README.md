# 1226. Every word written backwards

[Timus 1226](https://acm.timus.ru/problem.aspx?space=1&num=1226) · difficulty 114 · strings

Original problem from the Central Russia regional quarterfinal of the ACM ICPC 2002–2003, Rybinsk, October 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

The statement leaves the transformation for the reader to guess from the
example: a text of up to 1000 lines of up to 255 printable characters
each must be reproduced with the letters of every word in reverse order.
A word is a maximal run of Latin letters, upper or lower case; every
other character stays where it is.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The text.

## Output

The text with every word reversed.

## Examples

### Example 1

Input:

```
Signal 42: Keep LETTERS,  reverse words!  

Data_links stay-separated.
```

Output:

```
langiS 42: peeK SRETTEL,  esrever sdrow!  

ataD_sknil yats-detarapes.
```

## Solution

Walk through the text: whenever a run of letters starts, find where it
ends and reverse it. Digits, punctuation, spaces and line breaks are
left untouched, so the text keeps its exact layout. `O(L)` for `L`
characters.

Let L be the complete input bytes, W the longest word (≤255), H the longest line including its terminator and B the library I/O buffer storage. Simple C++/Go/Rust retain and mutate the whole text, O(L) space. Simple Python retains immutable input bytes and creates new substitution-result bytes, with temporary matched/reversed words: O(L + W) live space plus regex/runtime buffers. It is not an in-place mutation. Simple Java streams Latin-1 characters, retaining only the current word and buffers, O(W+B). Optimized C++ has a fixed 255-byte word buffer; optimized Python keeps the current line, bytearray and temporary slices, O(H+B). Optimized Java retains ByteArrayOutputStream storage and its copied byte array plus a 64 KiB read buffer: O(L+B), not a word-only stream. All take O(L) work; no word crosses a line.

Pitfalls:

- the lines may end with spaces, and they must stay, so the text is not
  split into words and joined again;
- a word ends at any non-letter, including a digit or an underscore:
  `abc123` becomes `cba123`;
- the last line may lack a line break, and none must be added.

Repository comparison uses the exact mode described above. Additional byte-level verification checks full output length, every separator at its original position and every maximal ASCII-letter run reversed, including the final line ending. No trailing whitespace is discarded by that additional verification.

## Optimized solutions

The optimized C++ solution reads the text with `getchar` and keeps only
the current word, in a buffer of 255 bytes, which is enough since a word
cannot cross a line and a line has at most 255 characters; it prints the
word backwards as soon as a non-letter ends it, instead of collecting
the whole text in a `std::string`: {1226_strings_optimized.cpp}.

The optimized Java solution reads the whole input as bytes in 64 KB
blocks and reverses the runs of letters in place in that byte array,
instead of decoding characters through a reader and a writer and making
a string for every word: {1226_strings_optimized.java}.

The optimized Python solution handles one line at a time in a
`bytearray` and reverses the runs of letters by slicing, instead of
importing the regular expression module and substituting over the whole
text; a word cannot cross a line, so this is safe. It saves memory, but
the loop over every character runs in Python and costs time:
{1226_strings_optimized.py}.

### Measured gains

These are historical differences between paired Accepted runs, not an independent 30%-gain admission rule. Both simple and distinct optimized sources remain. Negative reduction means increased cost; memory differences do not by themselves establish a causal implementation gain across runs.

- `1226_strings_optimized.cpp`: time reduction +0.00%; memory reduction
  +46.15%; base: `1226_strings.cpp`.

- `1226_strings_optimized.java`: time reduction +0.00%; memory reduction
  +35.00%; base: `1226_strings.java`.

- `1226_strings_optimized.py`: time reduction +0.00%; memory reduction
  +33.10%; base: `1226_strings.py`.

## Language notes

In the rating snapshot of 2026-10-31, the following base implementations
already meet the time and memory targets. Their existing files are kept
as the base solutions; the rating target needs no additional
implementation for these languages.

- [1226_strings.rs](1226_strings.rs).

- Python reverses every match of a regular expression over the raw
  bytes; C++, Go and Rust read the whole input and reverse the runs of
  letters in place; Java reads the text character by character in
  Latin-1, which keeps every byte as it is, and prints each word
  reversed when a non-letter ends it.

The cached exact-source audit qualifies all eight historical receipts under the shared [rating criteria](../../RATING_CRITERIA.md). Every row is below 1024 KB and compares time only; Go/Rust use applicable exact-compiler references. All meaningful simple versions remain unstarred, without duplicates. There is no separate first-place or improvement-only admission.

This review changes only the false in-place comment in `1226_strings.py`: regex substitution returns new bytes. Reversing that single comment replacement reproduces the old source exactly; executable text and all other comments are preserved. The table receipt #11283717 at 0.078 s / 568 KB and its qualification describe the historical exact bytes. The new comment-corrected hash awaits its own Accepted in the later batch; unchanged optimized Python remains exact-source fast coverage.

## Checking

`tests/tests.json` uses `exact`: compare the complete output after stripping trailing whitespace from the whole output. Internal spaces, blank lines, punctuation and case remain significant. Thus the configured comparator is not fully character-by-character at the very end. The transformation itself must preserve every nonletter byte, including final spaces/newlines and a missing final newline; separate strict byte verification checks that stronger requirement on all actual fixtures. Example spaces inside the plain fences are meaningful and retained.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1226_strings.cpp](1226_strings.cpp) | G++ 13.2 x64 | strings | O(L) | AC | 0.015 s | 156 KB | 11283715 |
| [1226_strings.go](1226_strings.go) | Go 1.14 x64 | strings | O(L) | AC | 0.031 s | 916 KB | 11283716 |
| [1226_strings.java](1226_strings.java) | Java 1.8 | strings | O(L) | AC | 0.093 s | 720 KB | 11304343 |
| [1226_strings.py](1226_strings.py) | Python 3.12 x64 | strings | O(L) | AC | 0.093 s | 512 KB | 11331061 |
| [1226_strings.rs](1226_strings.rs) | Rust 1.75 x64 | strings | O(L) | AC | 0.015 s | 224 KB | 11283719 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1226_strings_optimized.cpp](1226_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(L) | AC | 0.015 s | 84 KB | 11304344 |
| [1226_strings_optimized.java](1226_strings_optimized.java) | Java 1.8 | strings | O(L) | AC | 0.093 s | 468 KB | 11304346 |
| [1226_strings_optimized.py](1226_strings_optimized.py) | Python 3.12 x64 | strings | O(L) | AC | 0.078 s | 380 KB | 11304345 |
