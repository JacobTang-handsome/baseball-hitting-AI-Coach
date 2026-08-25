from baseball_ai.video.metadata import VideoMetadata


def test_video_metadata_creation() -> None:
    metadata = VideoMetadata(
        fps=60.0,
        frame_count=120,
        width=1920,
        height=1080,
        duration_seconds=2.0,
    )

    assert metadata.fps == 60.0
    assert metadata.frame_count == 120
    assert metadata.duration_seconds == 2.0