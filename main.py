
import os
import json
import argparse
from pathlib import Path

from src.collector import collect_papers
from src.llm import generate_structured_report


def main():

    parser = argparse.ArgumentParser(
        description="AI Research Assistant"
    )

    parser.add_argument(
        "--topic",
        required=True,
        help="Research topic to investigate"
    )

    parser.add_argument(
        "--max-results",
        type=int,
        default=5,
        help="Number of research papers to collect"
    )

    args = parser.parse_args()

    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv("GEMINI_MODEL")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing.")

    if not model:
        raise ValueError("GEMINI_MODEL is missing.")

    if args.max_results <= 0:
        raise ValueError("max-results must be greater than zero.")

    print("\nStarting AI Research Assistant...")
    print("Research topic:", args.topic)

    papers = collect_papers(
        topic=args.topic,
        max_results=args.max_results
    )

    print("Papers collected:", len(papers))

    report = generate_structured_report(
        topic=args.topic,
        papers=papers,
        api_key=api_key,
        model=model
    )

    output_dir = Path("data")
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "research_report.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    print("\nResearch report generated successfully!")
    print("Saved at:", output_file)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("\nApplication error:", str(error))
