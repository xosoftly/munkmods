#!/usr/bin/env python3
"""Read-only structural audit for the original Munk Android APK.

Reads the APK as a ZIP, checks its IL2CPP metadata header, confirms embedded
Unity runtime version strings, and prints a small set of type declarations.
It does not modify or unpack the APK.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import struct
import sys
import zipfile
from pathlib import Path

# global-metadata.dat section pairs for Unity IL2CPP metadata version 31.
# These positions are version-specific; fail closed for other versions.
SECTION_INDEX = {
    "strings": 2,
    "methods": 5,
    "fields": 11,
    "nested_types": 15,
    "type_definitions": 19,
    "images": 20,
}


def require_entry(archive: zipfile.ZipFile, name: str) -> zipfile.ZipInfo:
    try:
        return archive.getinfo(name)
    except KeyError as exc:
        raise ValueError(f"APK is missing required entry: {name}") from exc


def read_section(metadata: bytes, index: int) -> tuple[int, int]:
    offset, size = struct.unpack_from("<ii", metadata, 8 + index * 8)
    if offset < 0 or size < 0 or offset + size > len(metadata):
        raise ValueError(f"Invalid metadata section header at index {index}")
    return offset, size


def decode_string(metadata: bytes, string_section: tuple[int, int], index: int) -> str:
    section_offset, section_size = string_section
    start = section_offset + index
    end_limit = section_offset + section_size
    if index < 0 or start >= end_limit:
        return ""
    end = metadata.find(b"\0", start, end_limit)
    if end < 0:
        return ""
    return metadata[start:end].decode("utf-8", errors="replace")


def inspect_metadata(metadata: bytes) -> dict[str, object]:
    if len(metadata) < 8:
        raise ValueError("IL2CPP metadata file is too small")
    magic, version = struct.unpack_from("<Ii", metadata, 0)
    if magic != 0xFAB11BAF:
        raise ValueError(f"Unexpected IL2CPP metadata magic: 0x{magic:08x}")
    if version != 31:
        raise ValueError(
            f"This type parser is pinned to metadata version 31; found {version}"
        )

    strings = read_section(metadata, SECTION_INDEX["strings"])
    type_offset, type_size = read_section(metadata, SECTION_INDEX["type_definitions"])
    image_offset, image_size = read_section(metadata, SECTION_INDEX["images"])
    field_offset, field_size = read_section(metadata, SECTION_INDEX["fields"])
    method_offset, method_size = read_section(metadata, SECTION_INDEX["methods"])
    nested_offset, nested_size = read_section(metadata, SECTION_INDEX["nested_types"])

    if (
        type_size % 88
        or image_size % 40
        or field_size % 12
        or method_size % 36
        or nested_size % 4
    ):
        raise ValueError("Metadata section sizes do not match the audited version-31 layout")

    types = [
        struct.unpack_from("<16i8H2I", metadata, type_offset + index * 88)
        for index in range(type_size // 88)
    ]
    fields = [
        struct.unpack_from("<3i", metadata, field_offset + index * 12)
        for index in range(field_size // 12)
    ]
    images = [
        struct.unpack_from("<10i", metadata, image_offset + index * 40)
        for index in range(image_size // 40)
    ]
    nested_type_indices = [
        struct.unpack_from("<i", metadata, nested_offset + index * 4)[0]
        for index in range(nested_size // 4)
    ]

    school_image = next(
        (
            image
            for image in images
            if decode_string(metadata, strings, image[0]) == "SchoolVR.dll"
        ),
        None,
    )
    if school_image is None:
        raise ValueError("SchoolVR.dll image record was not found in IL2CPP metadata")

    first_type, type_count = school_image[2], school_image[3]
    if first_type < 0 or first_type + type_count > len(types):
        raise ValueError("SchoolVR.dll type range is outside the type definition table")

    selected_types: dict[str, dict[str, list[str]]] = {}
    wanted = {"VRInput", "HandInput", "LocalRig", "Flight"}
    for type_index in range(first_type, first_type + type_count):
        row = types[type_index]
        short_name = decode_string(metadata, strings, row[0])
        if short_name not in wanted:
            continue

        namespace = decode_string(metadata, strings, row[1])
        full_name = f"{namespace}.{short_name}" if namespace else short_name
        first_field, first_method = row[8], row[9]
        method_count, field_count = row[16], row[18]

        if first_field < 0 or first_field + field_count > len(fields):
            raise ValueError(f"Invalid field range for {full_name}")
        if first_method >= 0 and first_method + method_count > method_size // 36:
            raise ValueError(f"Invalid method range for {full_name}")

        type_fields = [
            decode_string(metadata, strings, fields[idx][0])
            for idx in range(first_field, first_field + field_count)
        ]
        type_methods: list[str] = []
        if first_method >= 0:
            type_methods = [
                decode_string(
                    metadata,
                    strings,
                    struct.unpack_from(
                        "<i", metadata, method_offset + idx * 36
                    )[0],
                )
                for idx in range(first_method, first_method + method_count)
            ]

        selected_types[full_name] = {
            "fields": type_fields,
            "methods": type_methods,
        }

        if short_name == "VRInput":
            nested_start, nested_count = row[12], row[20]
            if nested_start >= 0 and nested_start + nested_count <= len(nested_type_indices):
                for nested_index in nested_type_indices[nested_start:nested_start + nested_count]:
                    if nested_index < 0 or nested_index >= len(types):
                        raise ValueError("Invalid nested type index in VRInput")
                    nested_row = types[nested_index]
                    nested_name = decode_string(metadata, strings, nested_row[0])
                    nested_namespace = decode_string(metadata, strings, nested_row[1])
                    nested_full_name = (
                        f"{full_name}.{nested_name}"
                        if not nested_namespace
                        else f"{nested_namespace}.{nested_name}"
                    )
                    nested_field_start = nested_row[8]
                    nested_field_count = nested_row[18]
                    if (
                        nested_field_start < 0
                        or nested_field_start + nested_field_count > len(fields)
                    ):
                        raise ValueError(f"Invalid field range for {nested_full_name}")
                    selected_types[nested_full_name] = {
                        "fields": [
                            decode_string(metadata, strings, fields[idx][0])
                            for idx in range(
                                nested_field_start,
                                nested_field_start + nested_field_count,
                            )
                        ],
                        "methods": [],
                    }

    return {
        "metadata_version": version,
        "metadata_bytes": len(metadata),
        "type_definition_count": len(types),
        "schoolvr_type_count": type_count,
        "schoolvr_declarations": selected_types,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("apk", type=Path, help="path to the original Android APK")
    args = parser.parse_args()
    if not args.apk.is_file():
        parser.error(f"file not found: {args.apk}")

    digest = hashlib.sha256()
    with args.apk.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)

    try:
        with zipfile.ZipFile(args.apk) as archive:
            required = [
                "AndroidManifest.xml",
                "classes.dex",
                "resources.arsc",
                "assets/bin/Data/Managed/Metadata/global-metadata.dat",
                "assets/bin/Data/ScriptingAssemblies.json",
            ]
            entry_sizes = {
                name: require_entry(archive, name).file_size for name in required
            }
            metadata = archive.read(required[3])
            assemblies_json = json.loads(
                archive.read(required[4]).decode("utf-8")
            )
            assembly_names = set(assemblies_json.get("names", []))

            native_paths = [
                name
                for name in archive.namelist()
                if name.startswith("lib/arm64-v8a/") and name.endswith(".so")
            ]
            unity_versions: dict[str, list[str]] = {}
            for library in (
                "lib/arm64-v8a/libunity.so",
                "lib/arm64-v8a/libil2cpp.so",
            ):
                data = archive.read(require_entry(archive, library).filename)
                versions = sorted(set(re.findall(rb"6000\.0\.\d+f\d+", data)))
                unity_versions[library] = [
                    item.decode("ascii") for item in versions
                ]

            report = {
                "apk": str(args.apk),
                "apk_bytes": args.apk.stat().st_size,
                "apk_sha256": digest.hexdigest(),
                "zip_entries": len(archive.namelist()),
                "required_entry_bytes": entry_sizes,
                "arm64_native_library_count": len(native_paths),
                "unity_version_strings": unity_versions,
                "scripting_assemblies_count": len(assembly_names),
                "key_assemblies_present": {
                    name: name in assembly_names
                    for name in (
                        "SchoolVR.dll",
                        "Assembly-CSharp.dll",
                        "Unity.InputSystem.dll",
                        "Unity.Netcode.Runtime.dll",
                        "UnityEngine.XRModule.dll",
                    )
                },
                "il2cpp": inspect_metadata(metadata),
            }
            print(json.dumps(report, indent=2, sort_keys=True))
    except (
        OSError,
        zipfile.BadZipFile,
        ValueError,
        KeyError,
        json.JSONDecodeError,
    ) as exc:
        print(f"APK audit failed: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
