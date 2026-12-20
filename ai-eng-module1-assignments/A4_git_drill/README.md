# Assignment A4: Git collaboration drill

**Covers:** Sunday morning (commits, branches, merging, conflicts, GitHub, pull requests, review)
**Optional practice** (not graded: the mini-project grades this workflow) · **Work:** pairs

## Goal

Show that you can work on one codebase with a teammate the way professional teams do:
branches, pull requests, reviews, and resolving conflicts.

## Steps

You will build a tiny "quote of the day" program together. The code is simple on purpose:
the Git workflow is what is graded.

1. **Setup (Partner A).** Accept this assignment as a team in GitHub Classroom. Clone the
   repo. On a branch `setup`, add `quotes.py` with a list of 3 quotes and a function
   `random_quote()` that returns one of them, plus a `main` that prints it. Open a PR.
   **Partner B** reviews (at least one comment) and approves; A merges.
2. **Branch protection (either partner).** Settings → Branches → require a pull request
   before merging into `main`. From now on, nobody pushes to `main` directly.
3. **Two features in parallel.**
   - Partner A, branch `feature/author`: store quotes as dicts with `text` and `author`,
     and print `"text" - author`.
   - Partner B, branch `feature/category`: add a `category` to each quote and a function
     `quotes_in(category)`.
   Each opens a PR; the other reviews with at least **two** specific comments; the author
   fixes them with new commits; then merge.
4. **Conflict.** The second PR to merge in step 3 will very likely conflict (you both changed
   the quote list). Resolve it on the branch: `git switch <branch>`, `git pull origin main`, fix
   the file, `git add`, `git commit`, `git push`. Then merge.
5. **Tests (Partner B).** On a branch, add `tests/test_quotes.py` with at least 3 tests and a
   GitHub Actions workflow (see the `s08_github_collaboration` handout) that runs them. Open a PR; A reviews; merge
   when the tick is green.
6. **README (Partner A).** On a branch, write a README: what it does, how to run it, how to
   run tests, and both authors. PR, review, merge.
7. **Reflection (both).** Each partner writes `REFLECTION-<yourname>.md` (5-8 sentences): what
   went wrong, how you fixed it, what you would do differently. Submit through a final PR.

## What the instructor checks

| Item | Points |
| --- | --- |
| At least 6 merged PRs, each with a description | 20 |
| Reviews: at least 2 specific comments on each feature PR, and responses to them | 20 |
| A conflict resolved on a branch (visible in history) | 15 |
| Branch protection on; no direct pushes to `main` after step 2 | 10 |
| Tests + Actions workflow passing | 15 |
| README | 10 |
| Individual reflections | 10 |

`git log --oneline --graph --all` should show both partners' commits and the branches joining.
Each partner must have at least 8 commits. Grades can differ between partners if the history
shows unequal work.
