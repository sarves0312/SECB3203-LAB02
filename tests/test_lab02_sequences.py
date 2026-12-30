import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from lab02_sequences import find_motif
from src.lab02_sequences import find_motif

def test_find_motif_normal():
    """Test standard motif finding."""
    assert find_motif("ACGTACGT", "CG") == [1, 5]

def test_find_motif_overlapping_boundary():
    """Test boundary case with overlapping matches (e.g., finding AA in AAAA)."""
    assert find_motif("AAAA", "AA") == [0, 1, 2]

def test_find_motif_invalid_empty():
    """Test that passing an empty motif raises a ValueError."""
    with pytest.raises(ValueError):
        find_motif("ACGT", "")