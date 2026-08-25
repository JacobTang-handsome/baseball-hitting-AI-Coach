from pathlib import Path

from baseball_ai.analysis.result import AnalysisResult
from baseball_ai.video.reader import read_video_metadata


def analyze_video(video_path: Path) -> AnalysisResult:
    metadata = read_video_metadata(video_path)

    return AnalysisResult(
        source_video=str(video_path),
        metadata=metadata,
        status="success",
    )