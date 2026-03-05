import pytest
import rust_to_python


def test_sum_as_string():
    assert rust_to_python.sum_as_string(1, 1) == "2"
