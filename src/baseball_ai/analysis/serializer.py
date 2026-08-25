import json
from dataclasses import asdict
from pathlib import Path

from baseball_ai.analysis.result import AnalysisResult


def save_analysis_result(
    result: AnalysisResult,
    output_path: Path,
) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(
            asdict(result),
            file,
            indent=2,
        )