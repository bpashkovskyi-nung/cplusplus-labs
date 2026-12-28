from pathlib import Path
import re

files = sorted((Path(__file__).resolve().parents[1] / 'labs').glob('*.qmd'))
blocks = []
for path in files:
    text = path.read_text(encoding='utf-8')
    for match in re.finditer(r'```cpp\n(.*?)```', text, re.S):
        code = match.group(1)
        blocks.append((path.name, code))

print('code_blocks=', len(blocks))
forbidden = ['using namespace std;', 'std::vector', 'new[]', 'delete[]', 'while (!input.eof())']
for item in forbidden:
    hits = [(name, item) for name, code in blocks if item in code]
    print(item, 'hits=', len(hits))
missing_include = []
for name, code in blocks:
    if 'std::cout' in code or 'std::cin' in code:
        if '#include <iostream>' not in code:
            missing_include.append((name, 'iostream'))
    if 'std::string' in code or 'std::getline' in code:
        if '#include <string>' not in code:
            missing_include.append((name, 'string'))
    if 'std::ifstream' in code or 'std::ofstream' in code:
        if '#include <fstream>' not in code:
            missing_include.append((name, 'fstream'))
print('missing_includes=', missing_include[:20], 'count=', len(missing_include))
print('blocks_with_main=', sum('int main' in code for _, code in blocks))
