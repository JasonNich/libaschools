from __future__ import annotations

from pathlib import Path
from typing import List

from jinja2 import Template

from .models import Item, PaperSpec


STUDENT_TEMPLATE = Template(
    r"""
\\documentclass[12pt]{article}
\\usepackage{amsmath, amssymb}
\\usepackage{geometry}
\\usepackage{graphicx}
\\geometry{a4paper, margin=1in}
\\begin{document}
\\begin{center}
{\Large {{ spec.exam_type }} Mock Paper}\\\\
{\small Paper ID: {{ spec.paper_id }}}
\\end{center}
\\vspace{1em}
\\noindent Instructions: Answer all questions. Show working where appropriate.\\par
\\vspace{1em}
\\begin{enumerate}
{% for item in items %}
  \\item {{ item.prompt_tex }}\\hfill [{{ item.points }}]
  {% if item.images %}
  \\begin{center}
  {% for img in item.images %}
  \\includegraphics[width=0.6\\linewidth]{ {{ img }} }
  {% endfor %}
  \\end{center}
  {% endif %}
{% endfor %}
\\end{enumerate}
\\end{document}
"""
)


TEACHER_TEMPLATE = Template(
    r"""
\\documentclass[12pt]{article}
\\usepackage{amsmath, amssymb}
\\usepackage{geometry}
\\usepackage{graphicx}
\\geometry{a4paper, margin=1in}
\\begin{document}
\\begin{center}
{\Large {{ spec.exam_type }} Mock Paper (Teacher)}\\\\
{\small Paper ID: {{ spec.paper_id }}}
\\end{center}
\\vspace{1em}
\\noindent Instructions: Provide full solutions.\\par
\\vspace{1em}
\\begin{enumerate}
{% for item in items %}
  \\item {{ item.prompt_tex }}\\hfill [{{ item.points }}]
  {% if item.images %}
  \\begin{center}
  {% for img in item.images %}
  \\includegraphics[width=0.6\\linewidth]{ {{ img }} }
  {% endfor %}
  \\end{center}
  {% endif %}
  \\paragraph{Answer.} {{ item.answer_tex }}
  \\paragraph{Solution.} {{ item.solution_tex }}
{% endfor %}
\\end{enumerate}
\\end{document}
"""
)


def render_student(spec: PaperSpec, items: List[Item], image_dir: str) -> str:
    return STUDENT_TEMPLATE.render(spec=spec, items=items, image_dir=image_dir)


def render_teacher(spec: PaperSpec, items: List[Item], image_dir: str) -> str:
    return TEACHER_TEMPLATE.render(spec=spec, items=items, image_dir=image_dir)


def write_tex(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")
