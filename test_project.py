
import pytest

from src.collector import collect_papers
from src.llm import generate_structured_report


def test_collector_rejects_empty_topic():
    with pytest.raises(ValueError):
        collect_papers("", max_results=5)


def test_collector_rejects_zero_results():
    with pytest.raises(ValueError):
        collect_papers("Machine Learning", max_results=0)


def test_summary_rejects_empty_topic():
    with pytest.raises(ValueError):
        generate_structured_report(
            topic="",
            papers=[{"title": "Test", "abstract": "Test", "url": "test"}],
            api_key="dummy",
            model="models/gemini-3.5-flash"
        )


def test_summary_rejects_empty_papers():
    with pytest.raises(ValueError):
        generate_structured_report(
            topic="Machine Learning",
            papers=[],
            api_key="dummy",
            model="models/gemini-3.5-flash"
        )
