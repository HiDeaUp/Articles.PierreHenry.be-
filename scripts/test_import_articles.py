"""Regression test for importing an article more than once under different titles."""

import io
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory

import import_articles


def test_incremental_import():
    with TemporaryDirectory() as tmp:
        source, target = Path(tmp) / "source", Path(tmp) / "blog"
        source.mkdir()
        target.mkdir()
        existing = """+++
source_youtube = "https://www.youtube.com/watch?v=abcDEF_1234"
source_medium = "https://medium.com/@author/old-title-aabbccddee11"
+++
Original copy.
"""
        (target / "earlier.md").write_text(existing, encoding="utf-8")
        links = [
            "youtube_url: https://youtu.be/abcDEF_1234?t=22",
            "medium_url: https://medium.com/p/aabbccddee11/edit",
            "youtube_url: https://www.youtube.com/watch?v=abcdef_1234",
            "youtube_url: https://www.youtube.com/watch?v=abcdef_1234",
            "medium_url: https://medium.com/@author/another-post-0123456789ab",
        ]
        for index, link in enumerate(links):
            title = f"Comment je passe du temps sur mes projets avec plaisir {index}"
            text = f"---\noptimized_title: {title}\n{link}\ndate: 2026-12-01\n---\n\n"
            (source / f"{index}.md").write_text(text + (title + " ") * 45, encoding="utf-8")

        for _ in range(2):
            with redirect_stdout(io.StringIO()):
                import_articles.import_articles(source, target, False, True, set())
            posts = [p.read_text(encoding="utf-8") for p in target.glob("*.md")]
            assert existing in posts
            assert len(posts) == 3
            assert sum("abcdef_1234" in post for post in posts) == 1
            assert sum("0123456789ab" in post for post in posts) == 1

        assert not import_articles.source_keys("", "")
        assert not import_articles.source_keys(
            "https://example.com/watch?v=abcDEF_1234", "https://medium.com/@author"
        )


if __name__ == "__main__":
    test_incremental_import()
