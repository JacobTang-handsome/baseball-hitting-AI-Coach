from dataclasses import dataclass

from baseball_ai.video.metadata import VideoMetadata


@dataclass(frozen=True)
class AnalysisResult:
    source_video: str
    metadata: VideoMetadata
    status: str