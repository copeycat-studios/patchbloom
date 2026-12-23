"""Render local Git activity as a self-contained HTML file."""
import argparse
from collections import Counter
from html import escape
from pathlib import Path
import subprocess


def report(repo, limit):
    data = subprocess.check_output([
        'git', '-C', str(repo), 'log', 'HEAD', '--no-color', '--no-show-signature',
        '--decorate=short', '--decorate-refs=refs/tags/*', f'-n{limit}',
        '--format=%h%x00%as%x00%D%x00%s%x00'
    ]).decode('utf-8', 'replace').strip().split(chr(0))
    commits = list(zip(data[::4], data[1::4], data[2::4], data[3::4]))
    days = Counter(day for _, day, _, _ in commits)
    peak = max(days.values())
    def plural(n, noun):
        return str(n) + " " + noun + ("s" if n != 1 else "")
    bars = ''.join(
        f'<div title="{day} · {plural(count, "commit")}" style="height:{100*count/peak:.2f}%"></div>'
        for day, count in sorted(days.items()))
    rows = []
    for sha, day, tags, subject in commits:
        label = f'<b>{escape(tags)}</b>' if tags else ''
        rows.append(f'<li><small>{day} ／ {sha.strip()}</small> {label}<br>{escape(subject)}</li>')
    name = escape(repo.resolve().name)
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name} · PatchBloom</title>
<style>
body{{background:#07162b;color:#fff5e7;font:17px/1.5 system-ui;width:min(90%,860px);margin:6vh auto}}
header,small{{color:#a4debf;letter-spacing:.06em}}h1{{font-size:clamp(36px,7vw,80px);margin:15px 0;line-height:1.1}}
section{{display:flex;align-items:end;height:120px;gap:3px;margin:25px 0 4px}}
section div{{background:#93d4aa;flex:1;border-radius:6px 6px 0 0;min-height:3px}}
section div:hover,b{{background:#ff653e;color:#091526}}b{{padding:2px 8px;border-radius:10px}}
ol{{padding:0 0 0 24px;border-left:2px solid #93d4aa;margin:36px 8px;list-style:none}}
li{{position:relative;padding:0 0 24px}}li:before{{content:'';position:absolute;left:-32px;top:6px;width:14px;height:14px;border-radius:50%;background:#fff5e7}}
li:has(b):before{{background:#ff653e}}body{{overflow-wrap:anywhere}}
</style><header>PATCHBLOOM / COPEYCAT STUDIO</header><h1>{name}</h1>
{plural(len(commits), "commit")} · {plural(len(days), "active day")} · {plural(sum(bool(c[2]) for c in commits), "tagged commit")}
<section aria-label="Commits per active day">{bars}</section><small>{min(days)} → {max(days)} · Active days only</small>
<ol>{''.join(rows)}</ol></html>"""


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repo', type=Path, nargs='?', default=Path.cwd())
    parser.add_argument('--limit', type=int, default=150)
    parser.add_argument('--out', type=Path, default=Path('patchbloom.html'))
    args = parser.parse_args()
    if not 1 <= args.limit <= 1000:
        parser.error('Choose between 1 and 1000 commits.')
    try:
        page = report(args.repo, args.limit)
        with args.out.open('x', encoding='utf-8') as output:
            output.write(page)
    except (OSError, subprocess.CalledProcessError) as error:
        parser.error(str(error))
    print(args.out.resolve())

