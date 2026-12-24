#!/usr/bin/env python3
"""Extract only the Unity dummy reference assemblies needed by the wrist-menu build.

These are compile-time reference stubs from the decompiler export. They are NOT runtime
Unity assemblies and must never be packaged into or installed with the game.
"""
from __future__ import annotations

import argparse
import sys
import zipfile
from pathlib import Path

ASSEMBLIES = (
    "UnityEngine.CoreModule.dll",
    "UnityEngine.XRModule.dll",
    "UnityEngine.TextRenderingModule.dll",
    "UnityEngine.SharedInternalsModule.dll",
)
DUMMY_DLL_PREFIX = "unity/scripts/il2cpp/DummyDll/"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("archive", type=Path, help="Munk decompiler ZIP")
    parser.add_argument("--out", type=Path, default=Path("lib"), help="Output directory")
    args = parser.parse_args()

    if not args.archive.is_file():
        print(f"Archive not found: {args.archive}", file=sys.stderr)
        return 2

    args.out.mkdir(parents=True, exist_ok=True)

    try:
        with zipfile.ZipFile(args.archive) as archive:
            names = set(archive.namelist())
            missing = [
                name for name in ASSEMBLIES
                if DUMMY_DLL_PREFIX + name not in names
            ]
            if missing:
                print("Missing required reference assemblies:", file=sys.stderr)
                for name in missing:
                    print(f"  - {name}", file=sys.stderr)
                return 3

            for name in ASSEMBLIES:
                source = DUMMY_DLL_PREFIX + name
                destination = args.out / name
                destination.write_bytes(archive.read(source))
                print(f"Extracted {source} -> {destination} "
                      f"({destination.stat().st_size:,} bytes)")
    except (OSError, zipfile.BadZipFile) as exc:
        print(f"Could not read archive: {exc}", file=sys.stderr)
        return 4

    print()
    print("Reference stubs are ready for compilation only.")
    print("Do not ship these DLLs in the mod or APK.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
