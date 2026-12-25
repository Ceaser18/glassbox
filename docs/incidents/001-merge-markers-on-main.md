# Incident 001: merge markers committed to main

## What broke
Git merge conflict markers were committed directly to main, breaking apps/credit/data.py.

## How we found it
On 20 Dec, at the start of Ep 3, running data.py on main gave a SyntaxError. Inspecting the file on main showed the <<<<<<< markers left over from PR #2.

## Root cause
PR #2's branch was not based on the latest main. The conflict resolution left the markers behind in data.py, and the review only checked "mergeable" instead of reading the changed file.

## Fix
Removed the leftover markers from data.py on the ep3-tools branch (PR #3), which cleaned up main.

## Prevention
- Always branch off / rebase onto the latest main.
- Read the actual changed files on GitHub before approving.
- CI (.github/workflows/checks.yml) runs ruff + pytest on every PR, so a broken file fails before merge.