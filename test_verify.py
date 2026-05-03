#!/usr/bin/env python3
"""Clear test for string normalization behavior."""

import sys
from pathlib import Path

src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

import black
from black.mode import Mode


def test_explanation():
    """Explain Black's default behavior."""
    print("=" * 60)
    print("Black 默认字符串规范化规则:")
    print("=" * 60)
    print()
    print("1. 默认使用双引号 (\") 作为标准形式")
    print("2. 单引号 (') 会被转换为双引号")
    print("3. 如果字符串本身包含双引号，则使用单引号")
    print()
    print("示例:")
    print("  'hello'    -> \"hello\"    (单引号转双引号)")
    print("  \"hello\"    -> \"hello\"    (已是双引号，不变)")
    print("  'say \"hi\"' -> 'say \"hi\"' (含双引号，保持单引号)")
    print()
    print("行级别跳过注释:")
    print("  # black: skip-string-normalization")
    print("  这个注释会让该行的所有字符串保持原样")
    print()


def test_clear_cases():
    """Test clear cases that demonstrate the behavior."""
    
    print("=" * 60)
    print("测试用例:")
    print("=" * 60)
    
    test_cases = [
        # (input, description, expected_with_normalization, expected_with_skip)
        (
            "x = 'hello'\n",
            "单引号字符串，无注释",
            'x = "hello"\n',
            "x = 'hello'\n",
        ),
        (
            "x = 'hello'  # black: skip-string-normalization\n",
            "单引号字符串，有跳过注释",
            "x = 'hello'  # black: skip-string-normalization\n",
            "x = 'hello'  # black: skip-string-normalization\n",
        ),
        (
            "a = 'first' + 'second'\n",
            "多个单引号字符串，无注释",
            'a = "first" + "second"\n',
            "a = 'first' + 'second'\n",
        ),
        (
            "b = 'first' + 'second'  # black: skip-string-normalization\n",
            "多个单引号字符串，有跳过注释",
            "b = 'first' + 'second'  # black: skip-string-normalization\n",
            "b = 'first' + 'second'  # black: skip-string-normalization\n",
        ),
    ]
    
    all_passed = True
    
    for input_code, description, expected_norm, expected_skip in test_cases:
        print(f"\n测试: {description}")
        print(f"  输入: {repr(input_code)}")
        
        # Test with string normalization (default)
        mode_norm = Mode(string_normalization=True)
        result_norm = black.format_str(input_code, mode=mode_norm)
        
        # Test without string normalization (--skip-string-normalization)
        mode_skip = Mode(string_normalization=False)
        result_skip = black.format_str(input_code, mode=mode_skip)
        
        print(f"  预期(规范化): {repr(expected_norm)}")
        print(f"  实际(规范化): {repr(result_norm)}")
        if result_norm == expected_norm:
            print(f"  ✓ 规范化测试通过")
        else:
            print(f"  ✗ 规范化测试失败")
            all_passed = False
        
        print(f"  预期(全局跳过): {repr(expected_skip)}")
        print(f"  实际(全局跳过): {repr(result_skip)}")
        if result_skip == expected_skip:
            print(f"  ✓ 全局跳过测试通过")
        else:
            print(f"  ✗ 全局跳过测试失败")
            all_passed = False
    
    return all_passed


def test_mixed_lines():
    """Test a file with mixed lines (some with skip comment, some without)."""
    
    print("\n" + "=" * 60)
    print("测试混合行 (部分行有跳过注释):")
    print("=" * 60)
    
    input_code = '''\
x = 'hello'
y = 'world'  # black: skip-string-normalization
z = 'test'
a = 'first' + 'second'
b = 'first' + 'second'  # black: skip-string-normalization
'''
    
    expected_code = '''\
x = "hello"
y = 'world'  # black: skip-string-normalization
z = "test"
a = "first" + "second"
b = 'first' + 'second'  # black: skip-string-normalization
'''
    
    print(f"输入:\n{input_code}")
    print(f"预期:\n{expected_code}")
    
    mode = Mode(string_normalization=True)
    result = black.format_str(input_code, mode=mode)
    
    print(f"实际:\n{result}")
    
    if result == expected_code:
        print("✓ 混合行测试通过")
        return True
    else:
        print("✗ 混合行测试失败")
        print("\n差异:")
        for i, (exp, act) in enumerate(zip(expected_code.splitlines(), result.splitlines())):
            if exp != act:
                print(f"  行 {i+1}:")
                print(f"    预期: {repr(exp)}")
                print(f"    实际: {repr(act)}")
        return False


if __name__ == '__main__':
    test_explanation()
    
    test1 = test_clear_cases()
    test2 = test_mixed_lines()
    
    print("\n" + "=" * 60)
    if test1 and test2:
        print("✓ 所有测试通过!")
    else:
        print("✗ 部分测试失败!")
        sys.exit(1)
