import argparse
from pathlib import Path

from baseball_ai.analysis.serializer import save_analysis_result
from baseball_ai.analysis.service import analyze_video


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Baseball AI Coach"
    )

    parser.add_argument(
        "video",
        type=Path,
        help="Path to the input video",
    )

    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/outputs/analysis.json"),
    )

    args = parser.parse_args()

    result = analyze_video(args.video)

    save_analysis_result(
        result=result,
        output_path=args.output,
    )

    print(f"Analysis saved to {args.output}")