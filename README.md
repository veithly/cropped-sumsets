# Cropped sumsets

Recover the smallest pair of integer catalogs that generates an exact
set of sums inside a half-open window. This is useful for designing short
offset menus with dead zones. Sums outside the window do not matter.

    >>> from cropped_sumsets import minimum_tables
    >>> minimum_tables([1, 3], [7, 8], [8, 9, 10], 8, 11)
    ((1, 3), (7, 8))
    >>> minimum_tables([1, 3], [7, 8], [8, 11], 8, 12) is None
    True

This dependency-free Python 3.9+ search targets small catalogs. For each
subset of the smaller side it rejects columns producing a forbidden sum,
then solves a bitmask set-cover problem on the remaining columns. Every
member of a minimal subset must supply at least one private target, so
its size need not exceed the number of requested points. Search is
exponential in the smaller catalog and the target count, linear in the
larger catalog up to tuple and mask operations. The result minimizes
total entry count, breaking ties in the original left-to-right order.

Run tests with python -m unittest and python -m doctest README.md.
