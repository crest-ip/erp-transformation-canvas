"""Build an exact committed revision into a deterministic, uploadable ZIP.

No network access, credentials, DNS changes or publication.
Usage: python3 scripts/prepare_release.py <git-ref> [output-directory]
"""
import argparse
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
BASELINE = 'd8dc810c45b0db52a9a1155bf039bcd2977bf87f5eacaaa54a0aa501a50db3a0'


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('revision')
    parser.add_argument('output', nargs='?', default=str(ROOT / 'releases'))
    parser.add_argument('--expected-sha256', default=BASELINE, help='Exact artifact hash for an explicitly authorized preview revision')
    args = parser.parse_args()
    sha = git('rev-parse', '--verify', args.revision + '^{commit}').decode().strip()
    archive = git('archive', '--format=zip', sha)
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp)
        with zipfile.ZipFile(io.BytesIO(archive)) as z:
            for entry in z.infolist():
                if Path(entry.filename).is_absolute() or '..' in Path(entry.filename).parts:
                    raise ValueError('Unsafe archive path')
            z.extractall(source)
        accepted = (source / 'dist/index.html').read_bytes()
        data = {p.stem: json.loads(p.read_text(encoding='utf-8'))
                for p in (source / 'content').glob('*.json')}
        area_ids = {row[0] for row in data['transformation-areas']}
        if len(area_ids) != 12 or set(data['pilots']) != area_ids:
            raise ValueError('Expected exactly 12 matching area/pilot IDs')
        subprocess.run(['node', '--check', 'src/canvas.js'], cwd=source, check=True)
        subprocess.run([sys.executable, 'build.py'], cwd=source, check=True)
        built = (source / 'dist/index.html').read_bytes()
        if built != accepted:
            raise ValueError('Committed dist differs from clean source build')
        if digest(built) != args.expected_sha256:
            raise ValueError('Artifact differs from the explicitly expected hash')
        subprocess.run([sys.executable, 'build.py'], cwd=source, check=True)
        if (source / 'dist/index.html').read_bytes() != built:
            raise ValueError('Build is not repeatable')
    # Keep inline CSS/JS and dynamic tooltip styles working. No CSP is introduced
    # without browser verification. Preview indexing is controlled by HTTP header.
    headers = ('/*\n'
               '  Cache-Control: no-cache\n'
               '  X-Content-Type-Options: nosniff\n'
               '  Referrer-Policy: no-referrer\n'
               '  X-Robots-Tag: noindex, nofollow\n').encode()
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    bundle = out / (sha + '-preview.zip')
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for name, body in [('index.html', built), ('_headers', headers)]:
            entry = zipfile.ZipInfo(name, date_time=(2026, 12, 1, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.external_attr = 0o100644 << 16
            z.writestr(entry, body)
    payload = buffer.getvalue()
    if bundle.exists() and bundle.read_bytes() != payload:
        raise ValueError('Refusing to overwrite a different release bundle')
    bundle.write_bytes(payload)
    manifest = {'commit': sha, 'artifact_sha256': digest(built),
                'zip_sha256': digest(payload), 'files': ['index.html', '_headers'],
                'environment': 'preview', 'published': False,
                'production_approval': False}
    (out / (sha + '-preview.json')).write_text(json.dumps(manifest, indent=2) + '\n')
    print(json.dumps(manifest, indent=2))


if __name__ == '__main__':
    main()
