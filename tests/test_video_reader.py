'''
测试
read metadata successfully
missing file
invalid video
'''

from pathlib import Path

import pytest

from baseball_ai.video.reader import read_video_metadata


def test_read_video_metadata_success(sample_video_path: Path) -> None:
    metadata = read_video_metadata(sample_video_path)

    assert metadata.fps > 0
    assert metadata.frame_count > 0
    assert metadata.width > 0
    assert metadata.height > 0
    assert metadata.duration_seconds > 0


def test_read_video_metadata_raises_for_missing_file() -> None:
    video_path = Path("does_not_exist.mp4")

    with pytest.raises(
        FileNotFoundError,
        match="Video file does not exist",
    ):
        read_video_metadata(video_path)


def test_read_video_metadata_raises_for_invalid_video(tmp_path: Path) -> None:
    invalid_video = tmp_path / "invalid.mp4"
    invalid_video.write_text("this is not a real video")

    with pytest.raises(
        ValueError,
        match="Unable to decode video",
    ):
        read_video_metadata(invalid_video)