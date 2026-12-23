import os
ENTRY = 'I drove past your street last night and almost knocked, not because I want us back, just because nobody else knows why I still laugh at that broken umbrella.'
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    pass
print(ENTRY)
# v2: final after draft review against the brief (one sentence <=240 chars, unsent text message, specific human moment, natural text voice, no explanation, no second sentence); 157 characters, within the 240-character gate.
