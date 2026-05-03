#!/usr/bin/env python3
"""Test script to verify string normalization behavior."""

import sys
from pathlib import Path

src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

import black
from black.mode import Mode


def test_without_skip_comment():
    """Test that lines WITHOUT skip comment are still normalized."""
    
    test_code = '''\
x = 'hello'
y = 'world'  # black: skip-string-normalization
z = 'test'
'''
    
    # Expected: x and z should be normalized to double quotes
    # y should stay as single quotes
    expected = '''\
x = "hello"
y = 'world'  # black: skip-string-normalization
z = "test"
'''
    
    mode = Mode()  # string_normalization defaults to True
    result = black.format_str(test_code, mode=mode)
    
    print("Test: without skip comment")
    print("=" * 50)
    print("Input:")
    print(repr(test_code))
    print()
    print("Expected:")
    print(repr(expected))
    print()
    print("Actual result:")
    print(repr(result))
    print()
    
    if result == expected:
        print("✓ PASSED")
    else:
        print("✗ FAILED")
        print()
        print("Difference:")
        for i, (exp_line, act_line) in enumerate(zip(expected.splitlines(), result.splitlines())):
            if exp_line != act_line:
                print(f"  Line {i+1}:")
                print(f"    Expected: {repr(exp_line)}")
                print(f"    Actual:   {repr(act_line)}")
    
    return result == expected


def test_with_global_skip():
    """Test with global --skip-string-normalization option."""
    
    test_code = '''\
x = 'hello'
y = "world"  # black: skip-string-normalization
z = 'test'
'''
    
    # With global skip, all strings should be preserved
    expected = '''\
x = 'hello'
y = "world"  # black: skip-string-normalization
z = 'test'
'''
    
    mode = Mode(string_normalization=False)  # Like --skip-string-normalization
    result = black.format_str(test_code, mode=mode)
    
    print()
    print("Test: with global --skip-string-normalization")
    print("=" * 50)
    print("Input:")
    print(repr(test_code))
    print()
    print("Expected:")
    print(repr(expected))
    print()
    print("Actual result:")
    print(repr(result))
    print()
    
    if result == expected:
        print("✓ PASSED")
    else:
        print("✗ FAILED")
    
    return result == expected


if __name__ == '__main__':
    test1_passed = test_without_skip_comment()
    test2_passed = test_with_global_skip()
    
    print()
    print("=" * 50)
    if test1_passed and test2_passed:
        print("✓ All tests passed!")
    else:
        print("✗ Some tests failed!")
        sys.exit(1)
