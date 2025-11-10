import math
import os
import sys

def read_words(filename):
    with open(filename, encoding='utf-8') as f:
        return [line.strip() for line in f if line.strip()]

def count_chars(words):
    # Count characters in all words in a list (excluding spaces)
    return sum(len(w) for w in words)

province = "kts"

# Ensure stdout/stderr are configured to use UTF-8 so printing Unicode
# works on platforms where the default encoding is a legacy code page
# (for example, Windows cp1252). This uses sys.stdout.reconfigure when
# available (Python 3.7+); otherwise we replace the stream with a TextIO
# wrapper using utf-8 encoding.
try:
    # Python 3.7+: reconfigure is available
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
except Exception:
    # Fallback: replace stdout/stderr with TextIOWrapper
    try:
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
    except Exception:
        # If all else fails, continue; prints may still raise but we don't crash here
        pass

kc_words = read_words(os.sep.join([province, 'kc.txt']))
kp_words = read_words(os.sep.join([province, 'kp.txt']))
kl_words = read_words('kl.txt')

result = []

for word in kc_words:
    index_plus = 0
    while index_plus < len(kp_words)-1:
        entry = {
            "main": [w.strip() for w in word.split(',')],
            "plus": [],
            "minus": [w.strip() for w in kl_words]
        }
        # Start with main and minus
        total_chars = len(word) + count_chars(kl_words)
        # Add kp words one by one until limit
        for _i in range(index_plus, len(kp_words)):
            kp = kp_words[_i]
            kp_len = len(kp)
            if total_chars + kp_len > 100 or _i == len(kp_words) - 1:
                index_plus = _i
                break
            entry["plus"].append(kp)
            total_chars += kp_len
        result.append(entry)

with open(os.sep.join([province, 'num.txt']), 'w', encoding='utf-8') as f:
    for item in result:
        f.write(str(item) + '\n')

print(result)


