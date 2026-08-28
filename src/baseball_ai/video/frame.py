#定义VideoFrame数据结构

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class VideoFrame:
    index: int
    timestamp_seconds: float
    image: np.ndarray