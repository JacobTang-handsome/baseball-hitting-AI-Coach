from pathlib import Path

from baseball_ai.video.frames import iter_video_frames


def test_iter_video_frames_returns_frames(sample_video_path: Path) -> None:
    frames = iter_video_frames(sample_video_path)

    try:
        first_frame = next(frames)

        assert first_frame.index == 0
        assert first_frame.timestamp_seconds == 0.0
        assert first_frame.image.size > 0
    finally:
        frames.close()


def test_frame_indices_are_sequential(sample_video_path: Path) -> None:
    frames = iter_video_frames(sample_video_path)

    try:
        first = next(frames)
        second = next(frames)

        assert first.index == 0
        assert second.index == 1
    finally:
        frames.close()


def test_frame_timestamp_increases(sample_video_path: Path) -> None:
    frames = iter_video_frames(sample_video_path)

    try:
        first = next(frames)
        second = next(frames)

        assert second.timestamp_seconds > first.timestamp_seconds
    finally:
        frames.close()
