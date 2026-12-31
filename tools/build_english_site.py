"""검색기 HTML 한 파일에서 사이트용 파일 묶음을 만든다: index.html, words.csv, exact.json

    python tools/build_english_site.py [나갈 폴더]

한 파일짜리(tools/english_kkutu_search_shield.html)는 사전과 수읽기 자료를 품고 있어 인터넷 없이도 열린다.
사이트는 화면이 먼저 뜨도록 두 자료를 곁의 파일로 뺀다. 코드는 똑같다.
"""
import json
from pathlib import Path
import re
import sys

SOURCE = Path(__file__).with_name("english_kkutu_search_shield.html")


def take(html, name):
    """<script id=name> 의 내용을 꺼내고 비운다."""
    found = re.search(rf'(<script id="{name}" type="text/plain">)(.*?)(</script>)', html, re.S)
    return found.group(2).strip(), html[:found.end(1)] + html[found.start(3):]


def main(argv):
    out = Path(argv[0] if argv else "english_site")
    out.mkdir(parents=True, exist_ok=True)
    words, html = take(SOURCE.read_text(encoding="utf-8"), "dict")
    exact, html = take(html, "exact")
    head, data = exact.split("\n", 1)
    (out / "index.html").write_text(html, encoding="utf-8")
    (out / "words.csv").write_text("word\n" + words + "\n", encoding="utf-8")
    (out / "exact.json").write_text(json.dumps([{"head": json.loads(head), "data": data.strip()}]) + "\n", encoding="utf-8")
    for path in sorted(out.iterdir()):
        print(path.name, f"{path.stat().st_size:,}바이트")


if __name__ == "__main__":
    main(sys.argv[1:])
