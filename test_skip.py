# 测试行级别跳过字符串规范化
x = "single"  # 正常情况，应被规范化为双引号
y = 'world'  # black: skip-string-normalization   # 应保持单引号
z = "both" + 'hello'  # black: skip-string-normalization   # 多个字符串全部保持原样
w = "double"  # 无注释，应被规范化为单引号
