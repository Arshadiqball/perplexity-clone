# Perplexity Clone

A Perplexity-style answer box. The answer is a sentence from the best source, and the sources are listed.

People look this up as `perplexity clone github` when they want source code they can run, read, and change.

## Features

- Sources have a title and a sentence.
- The best source shares the most words.
- The result lists every source title.
- No overlap means no answer.

## Quick start

```bash
python perplexity_clone.py
python test_perplexity_clone.py
```

## Example

```python
from perplexity_clone import Search
s = Search()
s.add("Docs", "Install with pip.")
print(s.answer("How do I install?")["source"])
```

## How it fits together

Add sources you already fetched, then answer(). The page shows the sentence and the titles.

## Limits

Fetching the web is a separate step. This repo will not invent a source you did not add.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
