import arxiv
import json
from pathlib import Path


PROJECT_DIR = Path("/content/AI-Research-Assistant")
DATA_DIR = PROJECT_DIR / "data"


def collect_papers(topic, max_results=5):

    if not isinstance(topic, str) or not topic.strip():
        raise ValueError("Please enter a valid research topic.")

    if not isinstance(max_results, int) or max_results < 1:
        raise ValueError("max_results must be a positive integer.")

    try:
        client = arxiv.Client(
            page_size=5,
            delay_seconds=3,
            num_retries=3
        )

        search = arxiv.Search(
            query=topic.strip(),
            max_results=max_results,
            sort_by=arxiv.SortCriterion.Relevance
        )

        papers = []

        for result in client.results(search):
            papers.append({
                "title": result.title,
                "authors": [a.name for a in result.authors],
                "abstract": result.summary,
                "published": result.published.isoformat(),
                "url": result.entry_id,
                "categories": result.categories
            })

        DATA_DIR.mkdir(parents=True, exist_ok=True)

        output_file = DATA_DIR / "papers.json"

        with output_file.open("w", encoding="utf-8") as file:
            json.dump(papers, file, indent=4, ensure_ascii=False)

        return papers

    except Exception as error:
        raise RuntimeError(
            f"Research paper collection failed: {error}"
        ) from error
