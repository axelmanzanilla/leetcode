# LeetCode Solutions

Personal repository for LeetCode problem statements and solutions.

Each problem lives in its own directory under `problems/`, named with the
LeetCode slug:

```text
problems/
  two-sum/
    description.md
    solution.py
```

## Conventions

- Use the problem slug as the directory name.
- Store the readable problem statement in `description.md`.
- Store the Python solution in `solution.py`.
- Use the public LeetCode ID in descriptions, also known as
  `questionFrontendId` in the LeetCode API.

## Fetching Descriptions

Use `get_leetcode_description.py` to save a problem statement from LeetCode:

```bash
./get_leetcode_description.py two-sum
```

The script accepts only the problem slug and writes a Markdown file in the
current directory:

```text
two-sum.md
```

The LeetCode API returns the statement as HTML. This repository stores the
converted Markdown version because it is easier to read, search, and review in
Git.
