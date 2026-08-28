import numpy as np
import pytest

from baseball_ai.video.frame import VideoFrame
from baseball_ai.video.sampling import sample_every_n_frames


def make_frame(index: int) -> VideoFrame:
    return VideoFrame(
        index=index,
        timestamp_seconds=index / 60.0,
        image=np.zeros((2, 2, 3), dtype=np.uint8),
    )


def test_sample_every_n_frames() -> None:
    frames = [make_frame(i) for i in range(10)]

    sampled = list(
        sample_every_n_frames(
            frames,
            step=3,
        )
    )

    assert [frame.index for frame in sampled] == [0, 3, 6, 9]


def test_sample_every_n_frames_rejects_invalid_step() -> None:
    frames = [make_frame(0)]

    with pytest.raises(
        ValueError,
        match="step must be positive",
    ):
        list(
            sample_every_n_frames(
                frames,
                step=0,
            )
        )
