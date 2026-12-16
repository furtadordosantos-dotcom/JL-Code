"""Gera as 300 apostilas da JL Code (100 de HTML, 100 de CSS, 100 de JavaScript).

Cada apostila é uma aula completa e mão na massa: objetivo, explicação
aprofundada, dois exemplos de código específicos com explicação, prática
guiada passo a passo, exercício com gabarito comentado, desafio, erro comum,
quiz de fixação com respostas, resumo e ponte para a próxima aula.

O conteúdo das aulas vive no pacote ``apostilas_content`` (um módulo por
faixa de 25 aulas). Este script gera os PDFs em ``private/apostilas/`` e o
catálogo ``apostilas-catalogo.sql`` para o banco D1.

Uso:
    pip install reportlab
    python generate_apostilas.py
"""

from __future__ import annotations

from html import escape
from pathlib import Path
from textwrap import dedent

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    XPreformatted,
)

from apostilas_content import CSS, HTML, JAVASCRIPT

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "private" / "apostilas"

CATALOG = [
    ("HTML", "BETA", HTML),
    ("CSS", "PRO", CSS),
    ("JAVASCRIPT", "PRO", JAVASCRIPT),
]

PLAN_LABEL = {"BETA": "Plano Beta", "PRO": "Plano Pro"}


def styles():
    base = getSampleStyleSheet()
    base.add(ParagraphStyle(
        name="JLTitle", parent=base["Title"], fontName="Helvetica-Bold",
        fontSize=24, leading=30, textColor=HexColor("#1b85e8"), spaceAfter=10,
    ))
    base.add(ParagraphStyle(
        name="JLSub", parent=base["BodyText"], fontSize=10, leading=14,
        textColor=HexColor("#6884a2"), alignment=TA_CENTER, spaceAfter=18,
    ))
    base.add(ParagraphStyle(
        name="JLHeading", parent=base["Heading2"], fontName="Helvetica-Bold",
        fontSize=15, leading=19, textColor=HexColor("#0b5da7"),
        spaceBefore=16, spaceAfter=7, keepWithNext=True,
    ))
    base.add(ParagraphStyle(
        name="JLHeading3", parent=base["Heading3"], fontName="Helvetica-Bold",
        fontSize=12, leading=16, textColor=HexColor("#0b5da7"),
        spaceBefore=12, spaceAfter=5, keepWithNext=True,
    ))
    base.add(ParagraphStyle(
        name="JLBody", parent=base["BodyText"], fontSize=10.8, leading=16.5,
        spaceAfter=9, alignment=4,  # justificado
    ))
    base.add(ParagraphStyle(
        name="JLCode", parent=base["Code"], fontName="Courier", fontSize=8.8,
        leading=12.5, backColor=HexColor("#edf5ff"),
        borderColor=HexColor("#b9d8f7"), borderPadding=9,
        spaceBefore=5, spaceAfter=10,
    ))
    base.add(ParagraphStyle(
        name="JLNote", parent=base["BodyText"], fontSize=10.4, leading=15.5,
        backColor=HexColor("#fff5d6"), borderColor=HexColor("#e6bd54"),
        borderPadding=9, spaceBefore=8, spaceAfter=10,
    ))
    base.add(ParagraphStyle(
        name="JLAnswer", parent=base["BodyText"], fontSize=10.4, leading=15.5,
        backColor=HexColor("#e9f9ef"), borderColor=HexColor("#57b87e"),
        borderPadding=9, spaceBefore=8, spaceAfter=10,
    ))
    return base


def code_block(code: str, style) -> XPreformatted:
    text = escape(dedent(code).strip("\n"))
    return XPreformatted(text, style)


def rich(text: str) -> str:
    """Escapa o texto e converte `trechos` em fonte monoespaçada."""
    out = escape(text)
    parts = out.split("`")
    for i in range(1, len(parts), 2):
        parts[i] = f'<font face="Courier" size="9.5">{parts[i]}</font>'
    return "".join(parts)


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(HexColor("#1b85e8"))
    canvas.setLineWidth(1)
    canvas.line(2 * cm, 1.45 * cm, A4[0] - 2 * cm, 1.45 * cm)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(HexColor("#54718e"))
    canvas.drawString(2 * cm, 0.9 * cm, "JL Code — Formação em Programação")
    canvas.drawRightString(A4[0] - 2 * cm, 0.9 * cm, f"Página {doc.page}")
    canvas.restoreState()


def numbered(items, style):
    return [
        Paragraph(f"<b>{i}.</b> {rich(item)}", style)
        for i, item in enumerate(items, 1)
    ]


def bullets(items, style):
    return [Paragraph(f"• {rich(item)}", style) for item in items]


def build_lesson(technology: str, lesson: dict, required_plan: str):
    number = lesson["number"]
    slug = f"{technology.lower()}-{number:02d}"
    out = OUT / f"{slug}.pdf"
    doc = SimpleDocTemplate(
        str(out), pagesize=A4,
        rightMargin=2 * cm, leftMargin=2 * cm,
        topMargin=1.8 * cm, bottomMargin=2 * cm,
        title=f"{technology} {number:02d} — {lesson['title']}",
        author="JL Code",
    )
    s = styles()
    story = [
        Paragraph("JL CODE", s["JLSub"]),
        Paragraph(f"{technology} {number:02d}: {escape(lesson['title'])}", s["JLTitle"]),
        Paragraph(
            f"<b>Trilha de {technology} — Apostila {number:02d} de 100</b><br/>"
            f"{PLAN_LABEL[required_plan]}. Estude com o editor aberto: nesta aula você "
            "lê, executa, altera e explica o código com as suas palavras.",
            s["JLBody"],
        ),
        Paragraph("Objetivo da aula", s["JLHeading"]),
        Paragraph(rich(lesson["objective"]), s["JLBody"]),
        Paragraph("Entendendo o conceito", s["JLHeading"]),
    ]
    story += [Paragraph(rich(p), s["JLBody"]) for p in lesson["explanation"]]

    story += [
        Paragraph("Primeiro exemplo", s["JLHeading"]),
        code_block(lesson["code"], s["JLCode"]),
        Paragraph("Explicação linha por linha", s["JLHeading3"]),
    ]
    story += bullets(lesson["code_explanation"], s["JLBody"])

    story += [
        Paragraph(escape(lesson["example2_title"]), s["JLHeading"]),
        Paragraph(rich(lesson["example2_context"]), s["JLBody"]),
        code_block(lesson["code2"], s["JLCode"]),
        Paragraph(rich(lesson["example2_explanation"]), s["JLBody"]),
        Paragraph("Mão na massa", s["JLHeading"]),
        Paragraph(
            "Agora é com você. Siga os passos na ordem, sem pular a observação "
            "do resultado em cada etapa:",
            s["JLBody"],
        ),
    ]
    story += numbered(lesson["hands_on"], s["JLBody"])

    story += [
        PageBreak(),
        Paragraph("Exercício guiado", s["JLHeading"]),
        Paragraph(rich(lesson["exercise"]), s["JLBody"]),
        Paragraph("Gabarito comentado", s["JLHeading"]),
        Paragraph(
            "Tente resolver antes de ler. Depois compare a sua solução com a "
            "abaixo: o importante é o raciocínio, não copiar igual.",
            s["JLBody"],
        ),
        code_block(lesson["solution_code"], s["JLCode"]),
        Paragraph(rich(lesson["solution_explanation"]), s["JLAnswer"]),
        Paragraph("Desafio extra", s["JLHeading"]),
        Paragraph(rich(lesson["challenge"]), s["JLBody"]),
        Paragraph(f"<b>Erro comum:</b> {rich(lesson['common_error'])}", s["JLNote"]),
        Paragraph("Quiz rápido de fixação", s["JLHeading"]),
        Paragraph(
            "Responda em voz alta ou por escrito antes de conferir as respostas "
            "no fim desta seção.",
            s["JLBody"],
        ),
    ]
    story += numbered([q["question"] for q in lesson["quiz"]], s["JLBody"])
    story.append(Paragraph("Respostas do quiz", s["JLHeading3"]))
    story += numbered(
        [f"<b>{rich(q['answer'])}</b> — {rich(q['explanation'])}" for q in lesson["quiz"]],
        s["JLBody"],
    )

    story += [
        Paragraph("Resumo da aula", s["JLHeading"]),
        Paragraph(rich(lesson["summary"]), s["JLBody"]),
        Paragraph("Próxima aula", s["JLHeading"]),
        Paragraph(rich(lesson["next_bridge"]), s["JLBody"]),
        Spacer(1, 0.4 * cm),
        Paragraph(
            "Guarde o arquivo que você criou nesta aula: ele é a prova do seu "
            "progresso e serve de referência nas próximas apostilas.",
            s["JLNote"],
        ),
    ]
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    return out


def make_catalog_sql() -> str:
    rows = [
        "-- Catálogo gerado: 300 apostilas individuais da JL Code",
        "-- (100 de HTML no plano Beta, 100 de CSS e 100 de JavaScript no plano Pro).",
        "-- Upsert por slug: preserva ids e acessos/progresso dos alunos existentes.",
    ]
    for technology, plan, lessons in CATALOG:
        for lesson in lessons:
            slug = f"{technology.lower()}-{lesson['number']:02d}"
            title = f"{technology} {lesson['number']:02d} — {lesson['title']}".replace("'", "''")
            description = lesson["objective"].replace("'", "''")
            rows.append(
                "INSERT INTO apostilas (course_id, slug, title, description, required_plan, private_filename) "
                f"VALUES ((SELECT id FROM courses WHERE code='{technology}'), '{slug}', '{title}', "
                f"'{description}', '{plan}', '{slug}.pdf') "
                "ON CONFLICT(slug) DO UPDATE SET title=excluded.title, "
                "description=excluded.description, required_plan=excluded.required_plan, "
                "private_filename=excluded.private_filename;"
            )
    return "\n".join(rows) + "\n"


def validate_catalog():
    for technology, _plan, lessons in CATALOG:
        numbers = [lesson["number"] for lesson in lessons]
        if numbers != list(range(1, 101)):
            raise SystemExit(
                f"A trilha de {technology} deve ter exatamente as aulas 1..100 "
                f"em ordem; encontrado: {numbers[:5]}...{numbers[-5:]} ({len(numbers)} aulas)."
            )


def main():
    validate_catalog()
    OUT.mkdir(parents=True, exist_ok=True)
    total = 0
    for technology, plan, lessons in CATALOG:
        for lesson in lessons:
            build_lesson(technology, lesson, plan)
            total += 1
    (ROOT / "apostilas-catalogo.sql").write_text(make_catalog_sql(), encoding="utf-8")
    print(f"Geradas {total} apostilas em {OUT}")
    print(f"Catálogo SQL em {ROOT / 'apostilas-catalogo.sql'}")


if __name__ == "__main__":
    main()
