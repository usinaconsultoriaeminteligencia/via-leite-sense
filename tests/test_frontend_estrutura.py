"""Sensores de estrutura do painel (frontend/), criterios CA-06 e CA-09 do Spec Pack.

Leem o HTML e o JS como texto: nao precisam de navegador nem de API.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

FRONTEND = Path(__file__).resolve().parents[1] / "frontend"
APP_JS = (FRONTEND / "app.js").read_text(encoding="utf-8")
INDEX_HTML = (FRONTEND / "index.html").read_text(encoding="utf-8")


def handlers_com_delete(codigo: str) -> list[str]:
    """Devolve o trecho de cada handler de clique que chama a API com DELETE.

    O trecho vai do addEventListener("click" mais proximo antes do DELETE
    ate o proprio DELETE.
    """
    trechos = []
    for achado in re.finditer(r'method:\s*"DELETE"', codigo):
        inicio = codigo.rfind('addEventListener("click"', 0, achado.start())
        trechos.append(codigo[inicio if inicio >= 0 else 0 : achado.end()])
    return trechos


class FrontendEstruturaTests(unittest.TestCase):
    def test_ca09_toda_acao_de_apagar_pergunta_antes(self) -> None:
        trechos = handlers_com_delete(APP_JS)
        self.assertTrue(trechos, "nenhuma chamada DELETE encontrada: o sensor ficou cego")
        for trecho in trechos:
            self.assertIn("confirm(", trecho, f"DELETE sem confirmacao:\n{trecho[-300:]}")

    def test_ca09_sem_botao_que_apaga_tudo(self) -> None:
        self.assertNotIn("clearEvents", APP_JS + INDEX_HTML)
        self.assertNotIn("Limpar lançamentos", APP_JS + INDEX_HTML)

    def test_erro_aparece_ao_lado_do_campo_e_nao_em_alert(self) -> None:
        self.assertNotRegex(APP_JS, r"\balert\(")

    def test_ca06_menu_com_ate_5_itens(self) -> None:
        menu = re.search(r'<nav class="nav-list">(.*?)</nav>', INDEX_HTML, re.S)
        self.assertIsNotNone(menu)
        itens = re.findall(r"data-route=", menu.group(1))
        self.assertGreaterEqual(len(itens), 1)
        self.assertLessEqual(len(itens), 5)


if __name__ == "__main__":
    unittest.main()
