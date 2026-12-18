#!/usr/bin/env python3
"""Flag generic AI-sounding phrases in English and Indonesian text.

Not a detector and not proof of anything - a style linter. If your draft
trips several of these, it reads like a template; rewrite those lines in
your own words. Usage: python3 anti_slop.py file.md [more...]  (or stdin)
Exit code 1 when findings exist, so it can gate a CI/docs check.
"""
import re, sys

PATTERNS = [
    (r"\bdelve into\b", "delve into -> look at / dig into"),
    (r"\bin today'?s fast-paced world\b", "fast-paced world opener -> cut it"),
    (r"\bit'?s important to note\b", "important to note -> just say it"),
    (r"\bgame[- ]changer\b", "game-changer -> say what actually changes"),
    (r"\bunlock the (power|potential|secrets?)\b", "unlock the power -> name the benefit"),
    (r"\belevate your\b", "elevate your -> improve / raise, with specifics"),
    (r"\bseamless(ly)?\b", "seamless -> say what friction disappeared"),
    (r"\bmoreover,|furthermore,|additionally,", "stacked connectors -> vary or cut"),
    (r"\bin conclusion,?\b", "in conclusion -> end on the point itself"),
    (r"\bwhether you'?re a .{0,40} or a\b", "whether you're X or Y -> pick your reader"),
    (r"\bdi era digital (ini|sekarang)\b", "di era digital ini -> langsung ke poin"),
    (r"\btidak dapat dipungkiri\b", "tidak dapat dipungkiri -> buktikan, jangan klaim"),
    (r"\bsangat penting untuk\b", "sangat penting untuk -> sebut akibat konkretnya"),
    (r"\bdalam artikel ini,? (kita|kami) akan\b", "dalam artikel ini kita akan -> mulai saja"),
    (r"\bsemoga bermanfaat\b", "semoga bermanfaat -> tutup dengan langkah berikutnya"),
    (r"\bjangan ragu untuk\b", "jangan ragu untuk -> ajakan langsung saja"),
]

def lint(text):
    findings=[]
    for n,line in enumerate(text.splitlines(),1):
        for pat,hint in PATTERNS:
            if re.search(pat,line,re.IGNORECASE):
                findings.append((n,hint,line.strip()[:100]))
    return findings

def main():
    files=sys.argv[1:]
    sources=[(f,open(f,encoding="utf-8").read()) for f in files] or [("<stdin>",sys.stdin.read())]
    total=0
    for name,text in sources:
        for n,hint,line in lint(text):
            print(f"{name}:{n}: {hint}\n    {line}"); total+=1
    print(f"{total} finding(s)")
    sys.exit(1 if total else 0)

if __name__=="__main__": main()
