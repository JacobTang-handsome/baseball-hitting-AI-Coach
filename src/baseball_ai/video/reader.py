from pathlib import Path

import cv2

from baseball_ai.video.metadata import VideoMetadata


def read_video_metadata(video_path: Path) -> VideoMetadata:
    path = Path(video_path)

    if not path.is_file():
        raise FileNotFoundError(
            f"Video file does not exist: {path}"
        )

    capture = cv2.VideoCapture(str(path))

    if not capture.isOpened():
        capture.release()
        raise ValueError(
            f"Unable to decode video: {path}"
        )

    try:
        fps = capture.get(cv2.CAP_PROP_FPS)
        frame_count = int(capture.get(cv2.CAP_PROP_FRAME_COUNT))
        width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))

        duration_seconds = (
            frame_count / fps if fps > 0 else 0.0
        )

        return VideoMetadata(
            fps=fps,
            frame_count=frame_count,
            width=width,
            height=height,
            duration_seconds=duration_seconds,
        )

    finally:
        capture.release()