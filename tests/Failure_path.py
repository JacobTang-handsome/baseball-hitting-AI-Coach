import pytest
from pathlib import Path

from baseball_ai.video.reader import read_video_metadata


def test_invalid_video_path_raises_error() -> None:
    video_path = Path("does_not_exist.mp4")

    with pytest.raises(ValueError):
        read_video_metadata(video_path)