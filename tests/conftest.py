#pytest专门用来放“测试共享配置/fixture”的文件 
# 给多个test准备公共测试资源
#

from pathlib import Path

import pytest


@pytest.fixture

def sample_video_path() -> Path:
    project_root = Path(__file__).resolve().parents[1]

    return project_root / "data/samples/swing.mov"
#别忘记文件改名的时候修改这里


