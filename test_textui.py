# test_textui.py
"""
Tests for TextUI module.
"""

import unittest
from textui import TextUI

class TestTextUI(unittest.TestCase):
    """Test cases for TextUI class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = TextUI()
        self.assertIsInstance(instance, TextUI)
        
    def test_run_method(self):
        """Test the run method."""
        instance = TextUI()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
