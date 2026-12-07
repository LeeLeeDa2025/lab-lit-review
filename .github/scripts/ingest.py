import os
import re
import sys

DATA_PATH = "literature.md"
MARKER = "lit-review-submit"
FIELD_COUNT = 9


def split_row(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    out, cur, i = [], "", 0
    while i < len(s):
        ch = s[i]
        if ch == "\\" and i + 1 < len(s) and s[i + 1] == "|":
            cur += "|"
            i += 2
            continue
        if ch == "|":
            out.append(cur.strip())
            cur = ""
            i += 1
            continue
        cur += ch
        i += 1
    out.append(cur.strip())
    return out


def is_separator(cells):
    joined = "".join(cells).replace(" ", "")
    return bool(joined) and all(c in "-:" for c in joined)


def emit(ok, msg=""):
    path = os.environ.get("GITHUB_OUTPUT")
    line_msg = " ".join(str(msg).split())[:200]
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write("ok=%s\n" % ("true" if ok else "false"))
            f.write("msg=%s\n" % line_msg)
    print(("OK " if ok else "SKIP ") + line_msg)


def main():
    body = os.environ.get("ISSUE_BODY", "")
    if MARKER not in body:
        emit(False, "not a submission issue")
        return

    row = None
    for raw in body.splitlines():
        line = raw.strip()
        if not line.startswith("|"):
            continue
        cells = split_row(line)
        if len(cells) != FIELD_COUNT:
            continue
        if is_separator(cells):
            continue
        if cells[0] in ("日期", "date", "Date"):
            continue
        row = cells
        break

    if row is None:
        emit(False, "没有找到 9 个字段的表格行")
        return

    date, presenter, title = row[0], row[1], row[2]
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        emit(False, "日期格式应为 YYYY-MM-DD，当前是：%s" % date)
        return
    if not presenter:
        emit(False, "汇报人不能为空")
        return
    if not title:
        emit(False, "文献标题不能为空")
        return

    row = [c.replace("|", "／") for c in row]
    new_line = "| " + " | ".join(row) + " |"

    if not os.path.exists(DATA_PATH):
        emit(False, "找不到 %s" % DATA_PATH)
        return

    with open(DATA_PATH, encoding="utf-8") as f:
        content = f.read()

    lines = content.splitlines()

    sep_idx = None
    for i, ln in enumerate(lines):
        s = ln.strip()
        if s.startswith("|") and is_separator(split_row(s)):
            sep_idx = i
            break
    if sep_idx is None:
        emit(False, "数据文件里找不到表头分隔行")
        return

    key = (date, presenter, title.strip())
    for ln in lines:
        s = ln.strip()
        if not s.startswith("|"):
            continue
        cells = split_row(s)
        if len(cells) < 3:
            continue
        if (cells[0], cells[1], cells[2].strip()) == key:
            emit(False, "这条文献已经在汇总里了：%s" % title)
            return

    insert_at = sep_idx + 1
    while insert_at < len(lines) and not lines[insert_at].strip().startswith("|"):
        break

    lines.insert(insert_at, new_line)

    out = "\n".join(lines)
    if not out.endswith("\n"):
        out += "\n"
    with open(DATA_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(out)

    emit(True, "已收录：%s / %s / %s" % (date, presenter, title))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        emit(False, "脚本异常：%s" % exc)
        sys.exit(0)
