from collections.abc import Iterable, Iterator

from baseball_ai.video.frame import VideoFrame


def sample_every_n_frames(
    frames: Iterable[VideoFrame],
    step: int,
) -> Iterator[VideoFrame]:
    if step <= 0:
        raise ValueError("step must be positive")

    for frame in frames:
        if frame.index % step == 0:
            yield frame