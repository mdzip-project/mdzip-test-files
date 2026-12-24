"""Updates files.json and the file tables in README.md and large/README.md.

Run after adding, changing or removing a test file:  python tools/update.py

- Fills in each file's size and SHA-256 in files.json. A TextBundle folder is one
  entry: its total size, and a SHA-256 over each file's path and SHA-256, sorted.
- Fails if a test file isn't listed in files.json, or a listed file is missing.
- Rewrites the tables between the <!-- files --> markers.
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / 'files.json'

# Repository files that aren't test files.
NOT_TEST_FILES = {
    'README.md', 'LICENSE', 'files.json', '.gitattributes', '.gitignore',
    'tools/update.py', 'large/README.md', 'merge/README.md',
    'edge-cases/read-only/make-read-only.ps1', 'edge-cases/read-only/make-read-only.sh',
    'imports/textbundle/make-textbundles.py',
}
IGNORED_DIRS = {'.git', '.vs', 'merge-demo', '.merge-demo-src', '__pycache__'}


# Folders that are one document, such as a TextBundle, are listed as a single entry.
PACKAGE_SUFFIXES = ('.textbundle',)


def package_of(rel):
    parts = rel.split('/')
    for i, part in enumerate(parts[:-1]):
        if part.endswith(PACKAGE_SUFFIXES):
            return '/'.join(parts[:i + 1])
    return None


def test_files():
    for path in ROOT.rglob('*'):
        if path.is_file() and not IGNORED_DIRS.intersection(path.relative_to(ROOT).parts):
            rel = path.relative_to(ROOT).as_posix()
            if rel not in NOT_TEST_FILES:
                yield package_of(rel) or rel


def measure(path):
    """Size and SHA-256 of a file; for a package folder, its total size and a hash over
    each file's relative path and SHA-256, sorted."""
    if path.is_file():
        data = path.read_bytes()
        return len(data), hashlib.sha256(data).hexdigest()
    lines, size = [], 0
    for f in sorted(p for p in path.rglob('*') if p.is_file()):
        data = f.read_bytes()
        size += len(data)
        lines.append(f'{f.relative_to(path).as_posix()}\0{hashlib.sha256(data).hexdigest()}\n')
    return size, hashlib.sha256(''.join(lines).encode('utf-8')).hexdigest()


def size_text(size):
    for unit in ('bytes', 'KB', 'MB', 'GB'):
        if size < 1000 or unit == 'GB':
            return f'{size:,} {unit}' if unit == 'bytes' else f'{size:.1f} {unit}'
        size /= 1000


def table(entries, link):
    rows = ['| File | Size | What it tests | Source |', '|---|---:|---|---|']
    for e in entries:
        target = e.get('url') or link(e['path'])
        rows.append(f"| [`{e['path']}`]({target.replace(' ', '%20')}) | {size_text(e['size'])} "
                    f"| {e['tests']} | {e['source']} |")
    return '\n'.join(rows)


def replace_table(readme, text):
    content = readme.read_text(encoding='utf-8')
    start, end = '<!-- files -->', '<!-- /files -->'
    if start not in content or end not in content:
        sys.exit(f'{readme.relative_to(ROOT)}: missing {start} ... {end} markers')
    head, rest = content.split(start, 1)
    _, tail = rest.split(end, 1)
    readme.write_text(f'{head}{start}\n{text}\n{end}{tail}', encoding='utf-8', newline='\n')


def main():
    catalog = json.loads(CATALOG.read_text(encoding='utf-8'))
    listed = {e['path'] for e in catalog['files']}
    on_disk = set(test_files())
    problems = [f'not in files.json: {p}' for p in sorted(on_disk - listed)]
    problems += [f'listed but missing: {p}' for p in sorted(listed - on_disk)]
    if problems:
        sys.exit('\n'.join(problems))

    for e in catalog['files']:
        e['size'], e['sha256'] = measure(ROOT / e['path'])
    CATALOG.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + '\n',
                       encoding='utf-8', newline='\n')

    replace_table(ROOT / 'README.md', table(catalog['files'], lambda p: p))
    replace_table(ROOT / 'large' / 'README.md',
                  table(catalog['downloads'], lambda p: p) + '\n\nSHA-256:\n\n'
                  + '\n'.join(f"- `{e['path']}`: `{e['sha256']}`" for e in catalog['downloads']))
    print(f"{len(catalog['files'])} files and {len(catalog['downloads'])} downloads up to date.")


if __name__ == '__main__':
    main()
