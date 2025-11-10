import ast

def count_chars(words):
    return sum(len(w.replace(' ', '')) for w in words)

with open('num.txt', encoding='utf-8') as f:
    for i, line in enumerate(f, 1):
        if not line.strip():
            continue
        d = ast.literal_eval(line.strip())
        print(d)
        total = len(d['main'].replace(' ', '')) \
                + count_chars(d['plus']) \
                + count_chars(d['minus'])
        if total > 100:
            print(f"Line {i} exceeds 100 chars: {total}")