#!/usr/bin/env python3
"""Restore supplementary files omitted from the OpenMX 4.0 Git snapshot."""
import argparse
import hashlib
from pathlib import Path
import shutil
import tarfile
import tempfile
from urllib.request import urlopen

URL = "https://www.openmx-square.org/openmx4.0.tar.gz"
SHA256 = "8d5338faf70885f276352bbd2826cdfed2ffd08f33eca58752666d79a7d0c3bf"
ROOT = Path(__file__).resolve().parents[1]
EXTRAS = {
    "source/libopenmx_api.a",
    "source/libopenmx_api_pic.a",
    # This file in the release is a tar archive despite its suffix.
    "work/geoopt_example/B2C62_BFGS.dat",
}


def selected(name, include_all):
    if name.startswith("DFT_DATA19/"):
        return True
    return include_all and (
        name in EXTRAS or
        (name.startswith("work/") and not name.endswith((".dat", ".in", ".inp", ".config", ".toml")))
    )


def restore(archive, include_all):
    digest = hashlib.sha256()
    for chunk in iter(lambda: archive.read(1024 * 1024), b""):
        digest.update(chunk)
    if digest.hexdigest() != SHA256:
        raise SystemExit("SHA-256 mismatch for openmx4.0.tar.gz. No files were extracted.")
    archive.seek(0)
    added = kept = 0
    with tarfile.open(fileobj=archive, mode="r|gz") as package:
        for member in package:
            if not member.isfile():
                continue
            top, _, name = member.name.partition("/")
            if top != "openmx4.0" or not selected(name, include_all):
                continue
            dest = ROOT / member.name
            if ".." in dest.parts or dest.parent.resolve() != dest.parent:
                raise SystemExit(f"Unexpected path or symbolic link in {dest.parent}")
            dest.parent.mkdir(parents=True, exist_ok=True)
            # Exclusive creation preserves local files, including broken symlinks.
            try:
                target = dest.open("xb")
            except FileExistsError:
                kept += 1
                continue
            try:
                with target, package.extractfile(member) as source:
                    shutil.copyfileobj(source, target)
                if member.mode & 0o111:
                    dest.chmod(dest.stat().st_mode | 0o111)
            except BaseException:
                dest.unlink()
                raise
            added += 1
    print(f"Restored {added} files. Kept {kept} existing files.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="Use a local openmx4.0.tar.gz")
    parser.add_argument("--all", action="store_true",
                        help="Also restore reference results, support scripts, the archived example and prebuilt libraries")
    args = parser.parse_args()
    if args.archive:
        with args.archive.open("rb") as archive:
            restore(archive, args.all)
    else:
        print(f"Downloading {URL}")
        with tempfile.TemporaryFile() as archive:
            with urlopen(URL, timeout=120) as source:
                shutil.copyfileobj(source, archive)
            archive.seek(0)
            restore(archive, args.all)


if __name__ == "__main__":
    main()
