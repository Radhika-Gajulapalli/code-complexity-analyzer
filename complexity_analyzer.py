import ast

file_name = input("Enter Python file name: ")

with open(file_name, "r") as f:
    code = f.read()

tree = ast.parse(code)

functions = 0
classes = 0

for node in ast.walk(tree):
    if isinstance(node, ast.FunctionDef):
        functions += 1
    elif isinstance(node, ast.ClassDef):
        classes += 1

lines = len(code.split("\n"))

print("\nCode Analysis")
print("-----------------")
print("Total Lines:", lines)
print("Functions:", functions)
print("Classes:", classes)