import json_lib

print("=== load: sample.json ===")
data = json_lib.load('sample.json')
for k, v in data.items():
    print(f"  {k!r}: {v!r}")

output_path = 'output.json'
new_data = {
    "project": "json_poc",
    "phases": ["lexer", "parser", "serializer", "integration"],
    "complete": True,
    "count": 4,
    "meta": {"tdd": True, "version": 1.0}
}

print(f"\n=== dump: {output_path} (indent=2) ===")
json_lib.dump(new_data, output_path, indent=2)
print(f"  저장 완료: {output_path}")

print(f"\n=== round-trip 검증: load({output_path}) ===")
loaded = json_lib.load(output_path)
assert loaded == new_data, "round-trip 불일치!"
print("  round-trip 성공: 원본 == 복원")
for k, v in loaded.items():
    print(f"  {k!r}: {v!r}")
