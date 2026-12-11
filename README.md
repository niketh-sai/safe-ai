# Policy answer checker

A small, dependency-free Python demo that checks each sentence in an answer against a reference text. Each claim is labeled **supported**, **unclear**, or **unsupported**, with keyword coverage and the closest reference sentence shown.

## Run it

Requires Python 3.10 or newer. Run the authored examples with one command:

```sh
python run_examples.py
```

Run the tests with:

```sh
python -m unittest
```

Check your own text by passing the reference as a file and the answer as an argument (or pipe the answer on standard input):

```sh
python checker.py --reference-file policy.txt --answer "Orders ship within five business days."
```

There is also a Python function API: `check_answer(reference_text, answer_text)` in `checker.py`.

## Web interface

The Vercel app provides a browser interface at `/` and a JSON endpoint at `/api/check`. The interface includes an example input, verdict filters, a per-claim coverage view, and copy/download report actions. It uses the same deterministic checker as the CLI.

## How the checker works

It splits the answer into sentences, removes common short function words, and compares each claim's remaining keywords with each individual reference sentence. The highest fraction of claim keywords found in one reference sentence determines the verdict: 75% or more is supported, 30% or less is unsupported, and the middle range is unclear. The score is a rough clue, not a probability.

## Limits and next change

This is a transparent baseline, not a language model or proof of entailment. It can miss paraphrases ("dispatch" versus "ship"), treat a claim with shared topic words as support, and miss contradictions such as changing "may" to "must". It also treats each sentence independently and does not flag omitted required facts. For a next version, I would add explicit contradiction checks for numbers, dates, and modal words, then evaluate thresholds against a larger set of labeled policy examples.
