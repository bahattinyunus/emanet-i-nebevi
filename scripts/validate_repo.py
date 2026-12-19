#!/usr/bin/env python3
"""
Emanet-i Nebevî — Depo Doğrulama ve İstatistik Betiği

Kontroller:
1. Gerekli kök dosyaların varlığı (README.md, CONTRIBUTING.md, LICENSE, CODE_OF_CONDUCT.md).
2. Tüm Markdown dosyalarının temiz UTF-8 (BOM'suz) kodlamaya sahip olması.
3. Dosya ve klasör isimlendirme kuralları (ASCII, küçük harf, tire).
4. Tüm Markdown dosyalarındaki göreli (relative) iç bağlantıların ve görsel yollarının varlığı.
5. Her içerik dosyasının H1 başlık, konum (breadcrumb) ve gezinme altbilgisi içermesi.
6. İçerik dosyalarının ana README.md içinde referans verilmesi (yetim dosya kontrolü).
7. Külliyat istatistikleri (dosya, satır, kelime ve sıhhat etiketi sayıları).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_ROOT_FILES = [
    "README.md",
    "CONTRIBUTING.md",
    "LICENSE",
    "CODE_OF_CONDUCT.md",
]

IGNORED_DIRS = {".git", ".github", "__pycache__", ".venv", "venv", "node_modules", "_site"}
ALLOWED_UPPER_FILES = {"README.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "LICENSE", "CHANGELOG.md"}

ASCII_KEBAB_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*(\.[a-z0-9]+)?$")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
CODE_BLOCK_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")


def strip_code_blocks(text: str) -> str:
    text = CODE_BLOCK_RE.sub("", text)
    return INLINE_CODE_RE.sub("", text)


def iter_md_files() -> list[Path]:
    files: list[Path] = []
    for path in sorted(ROOT.rglob("*.md")):
        if any(part in IGNORED_DIRS for part in path.parts):
            continue
        files.append(path)
    return files


def is_content_module(md: Path) -> bool:
    rel = md.relative_to(ROOT).as_posix()
    if rel in {"README.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "CHANGELOG.md"}:
        return False
    return not rel.endswith("/README.md")


def check_required_files(errors: list[str]) -> None:
    for rel in REQUIRED_ROOT_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"Eksik zorunlu kök dosya: {rel}")


def check_utf8_encoding(md_files: list[Path], errors: list[str]) -> None:
    for md in md_files:
        raw = md.read_bytes()
        if raw.startswith((b"\xff\xfe", b"\xfe\xff", b"\xef\xbb\xbf")):
            errors.append(f"UTF-8 (BOM'suz) olmayan kodlama: {md.relative_to(ROOT)}")
            continue
        try:
            raw.decode("utf-8")
        except UnicodeDecodeError:
            errors.append(f"Geçersiz UTF-8 dosya: {md.relative_to(ROOT)}")


def check_naming(errors: list[str]) -> None:
    for path in sorted(ROOT.rglob("*")):
        rel_parts = path.relative_to(ROOT).parts
        if any(part in IGNORED_DIRS for part in rel_parts):
            continue
        name = path.name
        if name.startswith(".") or name in ALLOWED_UPPER_FILES:
            continue
        if path.is_dir():
            if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", name):
                errors.append(f"Geçersiz klasör adı (ASCII küçük harf + tire olmalı): {path.relative_to(ROOT)}")
        else:
            if name.endswith(".py"):
                if not re.match(r"^[a-z0-9_]+\.py$", name):
                    errors.append(f"Geçersiz Python dosya adı: {path.relative_to(ROOT)}")
            elif not ASCII_KEBAB_RE.match(name):
                errors.append(f"Geçersiz dosya adı (ASCII küçük harf + tire olmalı): {path.relative_to(ROOT)}")


def check_links(md_files: list[Path], errors: list[str]) -> int:
    total_links = 0
    for md in md_files:
        content = strip_code_blocks(md.read_text(encoding="utf-8"))
        for match in LINK_RE.finditer(content):
            raw_target = match.group(1).strip()
            if not raw_target or raw_target.startswith(("#", "http://", "https://", "mailto:")):
                continue
            target_no_anchor = raw_target.split("#", 1)[0].split("?", 1)[0]
            if not target_no_anchor:
                continue
            total_links += 1
            decoded = unquote(target_no_anchor)
            resolved = (md.parent / decoded).resolve()
            if not resolved.exists():
                errors.append(f"Kırık bağlantı: {md.relative_to(ROOT)} -> {raw_target}")
    return total_links


def check_structure_and_coverage(md_files: list[Path], warnings: list[str]) -> None:
    readme_text = (ROOT / "README.md").read_text(encoding="utf-8")
    for md in md_files:
        if not is_content_module(md):
            continue
        rel = md.relative_to(ROOT).as_posix()
        text = md.read_text(encoding="utf-8")
        if rel not in readme_text:
            warnings.append(f"Ana README.md içinde doğrudan listelenmeyen içerik dosyası: {rel}")
        if not re.search(r"^#\s+.+", text, re.MULTILINE):
            warnings.append(f"H1 başlık (# ...) eksik: {rel}")
        if "> **Konum:**" not in text:
            warnings.append(f"Üst konum (breadcrumb) eksik: {rel}")
        if "> **Gezinme:**" not in text:
            warnings.append(f"Alt gezinme çubuğu eksik: {rel}")


def compute_stats(md_files: list[Path]) -> dict[str, int]:
    total_lines = 0
    total_words = 0
    sahih = 0
    hasen = 0
    zayif = 0
    content_modules = 0

    for md in md_files:
        text = md.read_text(encoding="utf-8")
        total_lines += len(text.splitlines())
        total_words += len(text.split())
        if is_content_module(md):
            content_modules += 1
            sahih += len(re.findall(r"\[SAHÎH(?:\s*/[^\]]+)?\]", text))
            hasen += len(re.findall(r"\[HASEN(?:\s*/[^\]]+)?\]", text))
            zayif += len(re.findall(r"\[İHTİLAFLI\s*/\s*ZAYIF[^\]]*\]", text))

    return {
        "md_files": len(md_files),
        "content_modules": content_modules,
        "lines": total_lines,
        "words": total_words,
        "sahih": sahih,
        "hasen": hasen,
        "zayif": zayif,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Emanet-i Nebevî depo doğrulama betiği")
    parser.add_argument("--json", action="store_true", help="Raporu JSON olarak yazdır")
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []

    md_files = iter_md_files()
    check_required_files(errors)
    check_utf8_encoding(md_files, errors)
    check_naming(errors)
    total_links = check_links(md_files, errors)
    check_structure_and_coverage(md_files, warnings)
    stats = compute_stats(md_files)
    stats["links_checked"] = total_links

    if args.json:
        print(json.dumps({"stats": stats, "warnings": warnings, "errors": errors}, ensure_ascii=False, indent=2))
        return 1 if errors else 0

    print("=== Emanet-i Nebevî Depo Doğrulama Raporu ===")
    print(f"Toplam Markdown dosyası : {stats['md_files']}")
    print(f"İçerik modülü sayısı    : {stats['content_modules']}")
    print(f"Toplam satır            : {stats['lines']:,}")
    print(f"Toplam kelime           : {stats['words']:,}")
    print(f"Kontrol edilen bağlantı : {total_links}")
    print(
        f"Sıhhat etiketleri       : [SAHÎH]={stats['sahih']} | "
        f"[HASEN]={stats['hasen']} | [İHTİLAFLI / ZAYIF]={stats['zayif']}"
    )

    if warnings:
        print(f"\nUyarılar ({len(warnings)}):")
        for w in warnings:
            print(f"  [UYARI] {w}")

    if errors:
        print(f"\nHatalar ({len(errors)}):")
        for e in errors:
            print(f"  [HATA] {e}")
        return 1

    print("\nSonuç: TÜM KONTROLLER BAŞARILI.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
