"""Conteúdo das 300 apostilas da JL Code (100 por tecnologia).

Cada módulo de faixa define ``LESSONS`` com 25 aulas. Cada aula é um dict com:
number, title, objective, explanation (4 parágrafos), code, code_explanation,
example2_title, example2_context, code2, example2_explanation, hands_on
(6 passos), exercise, solution_code, solution_explanation, challenge,
common_error, quiz (3 perguntas com resposta e explicação), summary e
next_bridge.
"""

from . import (
    css_01_25,
    css_26_50,
    css_51_75,
    css_76_100,
    html_01_25,
    html_26_50,
    html_51_75,
    html_76_100,
    javascript_01_25,
    javascript_26_50,
    javascript_51_75,
    javascript_76_100,
)

HTML = (
    html_01_25.LESSONS
    + html_26_50.LESSONS
    + html_51_75.LESSONS
    + html_76_100.LESSONS
)
CSS = (
    css_01_25.LESSONS
    + css_26_50.LESSONS
    + css_51_75.LESSONS
    + css_76_100.LESSONS
)
JAVASCRIPT = (
    javascript_01_25.LESSONS
    + javascript_26_50.LESSONS
    + javascript_51_75.LESSONS
    + javascript_76_100.LESSONS
)

__all__ = ["HTML", "CSS", "JAVASCRIPT"]
