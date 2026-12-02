"""Answer from provided sources and list them."""
from __future__ import annotations
import re

def words(text: str) -> set[str]:
    return {word for word in re.findall(r"[a-z0-9]+", text.lower()) if len(word) > 2}

class Search:
    def __init__(self) -> None:
        self.sources: list[tuple[str, str]] = []
    def add(self, title: str, text: str) -> None:
        if not title.strip() or not text.strip():
            raise ValueError("title and text required")
        self.sources.append((title.strip(), text.strip()))
    def answer(self, question: str) -> dict:
        query = words(question)
        if not query or not self.sources:
            raise ValueError("question and sources required")
        ranked = sorted(self.sources, key=lambda item: len(query & words(item[1])), reverse=True)
        score = len(query & words(ranked[0][1]))
        if score == 0:
            raise LookupError("no source matched")
        return {"answer": ranked[0][1], "source": ranked[0][0], "sources": [title for title, _ in self.sources]}

def main() -> None:
    search = Search()
    search.add("Docs", "Install with pip.")
    print(search.answer("How do I install?"))

if __name__ == "__main__":
    main()
