# CIS 146 Practice Quiz

A one-page practice quiz for CIS 146 Computer Applications. Students choose midterm prep (Weeks 1–4), final prep (all weeks) or their own mix of weeks and apps, then answer one question at a time with instant feedback and a short explanation.

These are practice questions written to cover the same skills as the course. They are not the exam questions.

## Files

- `index.html`: the whole site (no server, no logins, no tracking)
- `questions.js`: the practice bank, generated from `src/`
- `src/bank_a.py`, `src/bank_b.py`: the questions, by module
- `src/build_bank.py`: rebuilds `questions.js` (`python3 src/build_bank.py`)

## Editing questions

Edit a module in `src/bank_a.py` (Weeks 1–4) or `src/bank_b.py` (Weeks 6–9). List the correct answer first; the site shuffles the choices. Then run `python3 src/build_bank.py` and commit.
