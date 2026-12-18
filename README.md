# anti-slop-linter

A tiny style linter that flags generic AI-sounding phrases in English and
Indonesian drafts — "delve into", "in today's fast-paced world",
"di era digital ini", "semoga bermanfaat", and friends — each with a
concrete rewrite hint.

It is not an AI detector. It cannot tell who wrote a text. It tells you
where your draft reads like a template so you can rewrite those lines in
your own voice. No dependencies, Python 3.8+.

## Use

```bash
python3 anti_slop.py draft.md
cat draft.md | python3 anti_slop.py
```

Exit code is 1 when findings exist, so it drops into CI or a pre-commit
hook for docs and content repos.

## Test

```bash
python3 -m pytest test_anti_slop.py
```

## License

MIT — see [LICENSE](LICENSE).
