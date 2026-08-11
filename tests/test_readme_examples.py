#!/usr/bin/env python3
"""Verify C API examples in c/README.md are written as C, not C++."""

import re
from pathlib import Path

def test_c_examples_are_not_cpp():
    repo = Path(__file__).resolve().parent.parent
    readme = repo / "c" / "README.md"
    content = readme.read_text()

    c_blocks = re.findall(r"```c\n(.*?)```", content, re.DOTALL)
    assert c_blocks, "No C code blocks found in c/README.md"

    for block in c_blocks:
        assert "std::" not in block, "C example uses C++ std:: namespace"
        assert "#include <thread>" not in block, "C example includes C++ <thread>"
        assert "#include <chrono>" not in block, "C example includes C++ <chrono>"
        assert "std::this_thread" not in block, "C example uses std::this_thread"

