#随机读取特定frame

"""Frame extraction utilities for decoded video files."""
from pathlib import Path

import cv2
import numpy as np


def extract_frame(video_path: Path, frame_index: int) -> np.ndarray:
    """Return one BGR frame by its zero-based index.

    The frame is returned in OpenCV's native BGR colour order.  No images are
    written to disk at this layer; persistence belongs to a later pipeline
    stage so extraction remains deterministic and easy to test.
    """
    path = Path(video_path)
    if not path.is_file():
        raise FileNotFoundError(f"Video file does not exist: {path}")
    if frame_index < 0:
        raise ValueError("frame_index must be non-negative")

    capture = cv2.VideoCapture(str(path))
    if not capture.isOpened():
        capture.release()
        raise ValueError(f"Unable to decode video: {path}")

    try:
        frame_count = int(capture.get(cv2.CAP_PROP_FRAME_COUNT))
        if frame_index >= frame_count:
            raise IndexError(
                f"frame_index {frame_index} is outside video frame range 0..{frame_count - 1}"
            )

        capture.set(cv2.CAP_PROP_POS_FRAMES, frame_index)
        ok, frame = capture.read()
        if not ok or frame is None:
            raise ValueError(f"Could not read frame {frame_index} from video: {path}")
        return frame
    finally:
        capture.release()
