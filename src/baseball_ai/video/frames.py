#顺序streaming

from collections.abc import Iterator
from pathlib import Path

import cv2

from baseball_ai.video.frame import VideoFrame


def iter_video_frames(video_path: Path) -> Iterator[VideoFrame]:
    capture = cv2.VideoCapture(str(video_path))

    if not capture.isOpened():
        raise ValueError(f"Unable to open video: {video_path}")

    fps = capture.get(cv2.CAP_PROP_FPS)

    try:
        index = 0

        while True:
            success, image = capture.read()

            if not success:
                break

            timestamp_seconds = index / fps if fps > 0 else 0.0

            yield VideoFrame(
                index=index,
                timestamp_seconds=timestamp_seconds,
                image=image,
            )

            index += 1

    finally:
        capture.release()