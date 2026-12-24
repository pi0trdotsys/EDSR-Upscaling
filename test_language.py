"""Every message is in Polish and in English: a Polish text may stand only inside tr(…). Needs no OpenCV."""
import ast
import re
from pathlib import Path


def test_polish_text_stands_only_next_to_english():
    tree = ast.parse(Path(__file__).with_name("ai_upscaling.py").read_text(encoding="utf-8"))
    pairs = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "tr"]
    assert pairs and all(len(n.args) == 2 for n in pairs)
    inside = {id(x) for n in pairs for x in ast.walk(n)}
    printed = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in inside]
    assert [n.value for n in printed if re.search("[ąćęłńóśźż]", n.value, re.I)] == []


if __name__ == "__main__":
    test_polish_text_stands_only_next_to_english()
    print("ok")
