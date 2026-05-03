x = 'hello'
y = 'world'  # black: skip-string-normalization
z = "test"

a = 'first' + 'second'
b = 'first' + 'second'  # black: skip-string-normalization

# output
x = "hello"
y = 'world'  # black: skip-string-normalization
z = "test"

a = "first" + "second"
b = 'first' + 'second'  # black: skip-string-normalization
