#!/usr/bin/env python3
"""Test script for skip-string-normalization-line feature."""

import sys
from pathlib import Path

# Add src directory to path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

import black
from black.mode import Mode


def test_skip_string_normalization_line():
    """Test that # black: skip-string-normalization comment works."""
    
    test_code = '''\
x = 'hello'
y = 'world'  # black: skip-string-normalization
z = "test"
'''
    
    expected = '''\
x = "hello"
y = 'world'  # black: skip-string-normalization
z = "test"
'''
    
    mode = Mode()
    result = black.format_str(test_code, mode=mode)
    
    print("Input:")
    print(repr(test_code))
    print()
    print("Expected:")
    print(repr(expected))
    print()
    print("Actual result:")
    print(repr(result))
    print()
    
    assert result == expected, f"Expected:\n{expected}\n\nGot:\n{result}"
    print("✓ Test passed: basic skip-string-normalization comment")


def test_multiple_strings_on_same_line():
    """Test that multiple strings on the same line are all preserved."""
    
    test_code = '''\
a = 'first' + 'second'
b = 'first' + 'second'  # black: skip-string-normalization
'''
    
    expected = '''\
a = "first" + "second"
b = 'first' + 'second'  # black: skip-string-normalization
'''
    
    mode = Mode()
    result = black.format_str(test_code, mode=mode)
    
    print("Input:")
    print(repr(test_code))
    print()
    print("Expected:")
    print(repr(expected))
    print()
    print("Actual result:")
    print(repr(result))
    print()
    
    assert result == expected, f"Expected:\n{expected}\n\nGot:\n{result}"
    print("✓ Test passed: multiple strings on same line")


def test_with_global_skip_string_normalization():
    """Test that line-level comment takes priority over global setting."""
    
    test_code = '''\
x = 'hello'  # black: skip-string-normalization
y = 'world'
'''
    
    # With global --skip-string-normalization, all strings should be preserved
    # including the one with the comment
    expected = '''\
x = 'hello'  # black: skip-string-normalization
y = 'world'
'''
    
    mode = Mode(string_normalization=False)
    result = black.format_str(test_code, mode=mode)
    
    print("Input:")
    print(repr(test_code))
    print()
    print("Expected (with global skip):")
    print(repr(expected))
    print()
    print("Actual result:")
    print(repr(result))
    print()
    
    assert result == expected, f"Expected:\n{expected}\n\nGot:\n{result}"
    print("✓ Test passed: with global skip-string-normalization")


def test_without_space_in_comment():
    """Test that # black:skip-string-normalization (without space) also works."""
    
    test_code = '''\
x = 'hello'
y = 'world'  # black:skip-string-normalization
z = "test"
'''
    
    expected = '''\
x = "hello"
y = 'world'  # black:skip-string-normalization
z = "test"
'''
    
    mode = Mode()
    result = black.format_str(test_code, mode=mode)
    
    print("Input:")
    print(repr(test_code))
    print()
    print("Expected:")
    print(repr(expected))
    print()
    print("Actual result:")
    print(repr(result))
    print()
    
    assert result == expected, f"Expected:\n{expected}\n\nGot:\n{result}"
    print("✓ Test passed: without space in comment")


if __name__ == '__main__':
    test_skip_string_normalization_line()
    test_multiple_strings_on_same_line()
    test_with_global_skip_string_normalization()
    test_without_space_in_comment()
    print("\n✓ All tests passed!")
