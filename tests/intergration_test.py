from pathlib import Path

from baseball_ai.video.reader import read_video_metadata


def test_read_video_metadata() -> None:
    video_path = Path("data/samples/swing_test1.mov")

    metadata = read_video_metadata(video_path)

    assert metadata.fps > 0
    assert metadata.frame_count > 0
    assert metadata.width > 0
    assert metadata.height > 0
    assert metadata.duration_seconds > 0