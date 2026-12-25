# test_saffronnode.py
"""
Tests for SaffronNode module.
"""

import unittest
from saffronnode import SaffronNode

class TestSaffronNode(unittest.TestCase):
    """Test cases for SaffronNode class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = SaffronNode()
        self.assertIsInstance(instance, SaffronNode)
        
    def test_run_method(self):
        """Test the run method."""
        instance = SaffronNode()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
