"""Fail-closed input preparation for the conditional sum-product check.
Adapted from McCaffrey, PR #15 (7f15a48ac6372f351d2fc8112b939946e5f1e98f).
The reader supplies the authentic archive; no statement is redistributed.
Use --self-test for synthetic archive tests, not a Lean or authentic-input check.
"""
import argparse
import hashlib
import io
import os
from pathlib import Path
import tarfile
import tempfile

ARCHIVE_SHA256 = '8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796'
MEMBER_SHA256 = '2d5088decf56c641885be63a178bd882cf7690d654696a39921437ce50d12384'
MEMBER = 'ErdosSzemeredi.lean'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def verified_member(blob, archive_sha=ARCHIVE_SHA256, member_sha=MEMBER_SHA256):
    if digest(blob) != archive_sha:
        raise ValueError('archive SHA-256 mismatch; nothing parsed or emitted')
    with tarfile.open(fileobj=io.BytesIO(blob), mode='r:gz') as archive:
        matches = [m for m in archive.getmembers() if m.name.rstrip('/').split('/')[-1] == MEMBER]
        if len(matches) != 1 or not matches[0].isfile():
            raise ValueError('require exactly one matching regular archive member')
        data = archive.extractfile(matches[0]).read()
    if digest(data) != member_sha:
        raise ValueError('member SHA-256 mismatch')
    text = data.decode('utf-8')
    if len(text.splitlines()) != 65 or text.count('sorry') != 1:
        raise ValueError('member shape mismatch')
    return data


def atomic_write(path, data):
    path = Path(path)
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
            temp = Path(out.name)
            out.write(data)
            out.flush()
            os.fsync(out.fileno())
        os.replace(temp, path)
    finally:
        if temp is not None and temp.exists():
            temp.unlink()


def prepare(blob, emit=None, **pins):
    data = verified_member(blob, **pins)
    if emit is not None:
        atomic_write(emit, data)
    return data


def self_test():
    data = b'-- synthetic test\n' * 64 + b'sorry\n'
    def pack(entries):
        out = io.BytesIO()
        with tarfile.open(fileobj=out, mode='w:gz') as tar:
            for name, value in entries:
                info = tarfile.TarInfo(name)
                if value is None:
                    info.type = tarfile.SYMTYPE
                    info.linkname = 'elsewhere'
                    tar.addfile(info)
                else:
                    info.size = len(value)
                    tar.addfile(info, io.BytesIO(value))
        return out.getvalue()
    valid = pack([('archive/' + MEMBER, data)])
    with tempfile.TemporaryDirectory() as root:
        target = Path(root) / MEMBER
        target.write_bytes(b'old')
        trials = [
            (valid, '0'*64, digest(data)),
            (valid, digest(valid), '0'*64),
            (pack([('x/'+MEMBER, data), ('y/'+MEMBER, data)]), None, digest(data)),
            (pack([('x/'+MEMBER, None)]), None, digest(data)),
            (pack([('other', data)]), None, digest(data)),
            (pack([('x/'+MEMBER, b'sorry\n')]), None, digest(b'sorry\n')),
        ]
        for blob, archive_sha, member_sha in trials:
            try:
                prepare(blob, target, archive_sha=archive_sha or digest(blob), member_sha=member_sha)
            except ValueError:
                pass
            else:
                raise AssertionError('invalid input accepted')
            assert target.read_bytes() == b'old'
        assert prepare(valid, target, archive_sha=digest(valid), member_sha=digest(data)) == data
        assert target.read_bytes() == data
    print('6 rejected inputs preserve destination; 1 valid synthetic input emitted atomically')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', nargs='?')
    parser.add_argument('--emit')
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        if args.archive or args.emit:
            parser.error('--self-test takes no archive or destination')
        self_test()
        return 0
    if not args.archive:
        parser.error('archive required')
    try:
        prepare(Path(args.archive).read_bytes(), args.emit)
    except (OSError, ValueError, tarfile.TarError) as error:
        print('FAILED:', error)
        return 1
    print('pinned archive and member verified' + ('; atomic emission complete' if args.emit else ''))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
