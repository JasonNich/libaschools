from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path

from .config import load_spec, write_template
from .generator import generate_items, write_items_json
from .latex import render_student, render_teacher, write_tex


def _ensure_output_dir(spec) -> Path:
    output_dir = Path("build") / spec.paper_id
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "imagelib").mkdir(parents=True, exist_ok=True)
    return output_dir


def _compile_pdf(tex_path: Path) -> None:
    engine = shutil.which("tectonic")
    if engine:
        subprocess.run([engine, str(tex_path), "--outdir", str(tex_path.parent)], check=False)
        return
    latexmk = shutil.which("latexmk")
    if latexmk:
        subprocess.run([latexmk, "-pdf", "-interaction=nonstopmode", str(tex_path)], check=False)
        return
    print(
        "LaTeX engine not found. Install tectonic or latexmk/TeXLive to compile PDFs. "
        "Generated .tex files are available for manual compilation."
    )


def cmd_init(args: argparse.Namespace) -> None:
    path = Path(args.path)
    if path.exists() and not args.force:
        raise SystemExit(f"{path} already exists. Use --force to overwrite.")
    write_template(path)
    print(f"Wrote template config to {path}")


def _build(spec_path: Path) -> Path:
    spec = load_spec(spec_path)
    items = generate_items(spec)
    output_dir = _ensure_output_dir(spec)
    student_tex = render_student(spec, items, "imagelib")
    teacher_tex = render_teacher(spec, items, "imagelib") if spec.teacher_version else render_student(spec, items, "imagelib")
    write_tex(output_dir / "student.tex", student_tex)
    write_tex(output_dir / "teacher.tex", teacher_tex)
    write_items_json(output_dir / "items.json", items)
    return output_dir


def cmd_preview(args: argparse.Namespace) -> None:
    output_dir = _build(Path(args.config))
    print(f"Preview generated at {output_dir}")


def cmd_build(args: argparse.Namespace) -> None:
    output_dir = _build(Path(args.config))
    print(f"Build generated at {output_dir}")


def cmd_export(args: argparse.Namespace) -> None:
    output_dir = _build(Path(args.config))
    _compile_pdf(output_dir / "student.tex")
    _compile_pdf(output_dir / "teacher.tex")
    print(f"Export completed at {output_dir}")


def main() -> None:
    parser = argparse.ArgumentParser(prog="mathpaper", description="Math paper generator")
    subparsers = parser.add_subparsers(dest="command", required=True)

    init_parser = subparsers.add_parser("init", help="create config template")
    init_parser.add_argument("path", nargs="?", default="config.yml")
    init_parser.add_argument("--force", action="store_true")
    init_parser.set_defaults(func=cmd_init)

    build_parser = subparsers.add_parser("build", help="generate tex and items.json")
    build_parser.add_argument("--config", default="config.yml")
    build_parser.set_defaults(func=cmd_build)

    preview_parser = subparsers.add_parser("preview", help="generate tex only")
    preview_parser.add_argument("--config", default="config.yml")
    preview_parser.set_defaults(func=cmd_preview)

    export_parser = subparsers.add_parser("export", help="generate tex and compile PDFs")
    export_parser.add_argument("--config", default="config.yml")
    export_parser.set_defaults(func=cmd_export)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
