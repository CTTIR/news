"""Content rules shared by the checks.

#news only presents public material: every GitHub repository it links to,
directly or through its GitHub Pages site, must be public. Security-related
and military content is never published here, whatever its source.
"""
import re

# Matched case-insensitively against the full source text of every post and
# page. Tool names that merely contain such a word are not
# matched: the patterns
# require whole words or phrases with a military or security meaning.
BLOCKED = re.compile(
    r"(?i)\b(?:"
    r"milit\w*|bundeswehr\w*|bwk|armed forces|army|navy|air force|soldier\w*|"
    r"veteran\w*|combat\w*|battle\w*|warfare|war[- ]?time|wartime|weapon\w*|"
    r"munition\w*|ammunition|ballistic\w*|gunshot\w*|firearm\w*|explosive\w*|"
    r"blast (?:injur\w*|wave\w*|exposure)|improvised explosive|ied|"
    r"defen[cs]e (?:ministry|forces|research|medicine)|ministry of defen[cs]e|bmvg|"
    r"nato|tactical combat|tccc|casualty care|mass casualt\w*|field hospital|"
    r"classified (?:information|material|documents?|data)|verschlusssache|vs-nfd|nur f[üu]r den dienstgebrauch|"
    r"cyber\w*|malware|ransomware|exploit\w*|penetration test\w*|vulnerabilit\w*|"
    r"intrusion|surveillance|espionage|counter-?terror\w*|terror\w*"
    r")\b"
)


def blocked_terms(text: str) -> list[str]:
    return sorted({m.group(0).lower() for m in BLOCKED.finditer(text)})
