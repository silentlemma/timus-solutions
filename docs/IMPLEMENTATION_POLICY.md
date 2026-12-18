# Implementation roles and solution tables

Current organization policy, clarified on 2026-12-09. It supplements
[CONTRIBUTING](../CONTRIBUTING.md) and governs table roles for future reviews.
The numerical admission rules remain in [Rating criteria](RATING_CRITERIA.md).

## Two tables

Use only the basic and optimized solution tables, with translated headings
matching the README language. A task with no separate optimized files needs
only its basic table; never add an empty table or duplicate a file.

- **Basic / Simple:** preserve the readable Accepted implementation. Several
  useful, genuinely different algorithms may appear for the same language.
  Explain their ideas, complexity and educational or resource tradeoffs. An
  alternative algorithm is not an optimized version merely because its name
  differs; place a useful slower alternative here, without claiming a speedup.
- **Optimized:** preferably one most effective Accepted implementation per
  language family, including Python/PyPy as one family. More rows require an
  explicit justified exception; do not retain a catalog of superseded tuning
  attempts here. An unrelated useful algorithm belongs in the basic table.

A basic implementation that already satisfies all applicable requirements
closes that language. If there is no useful further improvement, leave its
single file and row in the basic table. No optimized copy or second row is
required, and reviewers must not demand proof of absolute hardware optimality.

## Evidence for an optimized role

Compare source-matched Accepted receipts of implementations of the same task
and language family, retaining each actual compiler/interpreter. Use one real
paired time/memory receipt per file; never mix the best time of one submission
with the memory of another. Rank variants by time first, then memory at equal
time. A separate optimized version must be faster than the relevant basic
implementations, or have equal time and strictly lower memory. A slower version
does not become optimized merely by using less memory. Equal time and equal
or higher memory supplies no measured improvement.

Use the shared 0.015-second floor when comparing historical sub-tick times.
The under-1024-KB memory waiver remains unchanged for numerical admission:
this table-role comparison is not a new requirement to improve a memory rank.
Report compiler/interpreter changes explicitly; they do not prove algorithmic
causation. A single favorable tick, differing runtimes or a noisy repeated run
does not establish a reliable general speedup. Inspect the actual algorithm and
bounded constraints before removing a meaningful implementation.

Selection among existing recorded pairs and proof of a real optimization are
different questions. Passing the ranking target alone is not evidence that a
second file improves on an already qualifying base. Readable basics need only
be correct and Accepted, not meet the optimized performance target.

## Table and review checks

All four README translations must have the same file membership, roles,
compilers, paired metrics and submission IDs. Every retained judge source has
one row, and every row names an existing source. Multiple basic rows of one
language need genuinely different useful algorithms, not renamed copies or
unexplained I/O wrappers. Prefer one best optimized row per family.

Review current audit evidence: verified Accepted bytes, family coverage,
rating markers, timer handling, memory waiver and approved peerless reviews.
Missing peers never create an invented numerical rank. A passing family can
be covered by its basic source. Keep all required translations, meaningful
comments, tests and custom precomputation generators; lint and formatting must
pass with zero changes. New source bytes require their own Accepted.

Checkers report candidates and their evidence; do not automatically delete
code or infer different algorithms from filenames alone. A human validates
algorithm distinctions and whether a superseded variant should be privately
archived. Changed task files revoke the old review snapshot; a current
independent repeat and the remaining formal gates are needed for green.
