# LeetCode Solutions

Personal repository for LeetCode problem statements and solutions.

Each problem lives in its own directory under `problems/`, named with the
LeetCode slug:

```text
problems/
  two-sum/
    description.md
    solution.py
    tests.py
```

## Conventions

- Use the problem slug as the directory name.
- Store the readable problem statement in `description.md`.
- Store the Python solution in `solution.py`.
- Store local sample tests in `tests.py`.
- Use the public LeetCode ID in descriptions, also known as
  `questionFrontendId` in the LeetCode API.

## Running Solutions

Each `solution.py` should remain compatible with LeetCode. Local tests live in
the same problem directory as `tests.py`.

Run a problem's tests directly with Python:

```bash
python3 problems/two-sum/tests.py
```

Successful runs print:

```text
All tests passed.
```

## Linting

This repository uses Ruff for Python linting and formatting.

Run lint checks:

```bash
ruff check .
```

Format Python files:

```bash
ruff format .
```

## Fetching Descriptions

Use `get_leetcode_description.py` to save a problem statement from LeetCode:

```bash
./get_leetcode_description.py two-sum
```

The script accepts only the problem slug and writes a Markdown file in the
matching problem directory:

```text
problems/two-sum/description.md
```

The LeetCode API returns the statement as HTML. This repository stores the
converted Markdown version because it is easier to read, search, and review in
Git.
