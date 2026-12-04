"""Reconta telas, menus, itens de menu e acoes do painel (frontend/).

Usado pela auditoria docs/AUDITORIA_UX_2026-12.md. So le arquivos; nao muda nada.

Regras de contagem (mesmas da auditoria):
- TELA: cada rota do menu lateral, trocando a rota "gestao" pelas suas abas,
  mais cada janela de confirmacao (confirm) que a pessoa ve antes de agir.
- MENU: grupo de navegacao (menu lateral e abas da Operacao).
- ITEM DE MENU: link ou aba dentro de um menu.
- ACAO: botao, link, envio ou controle que faz algo diferente. Repetido por
  linha de tabela conta uma vez. Links de menu e abas nao contam como acao.

Uso:
  python docs/auditoria_ux_contagem.py                     mostra os totais de hoje
                                                           e a diferenca para a auditoria
  python docs/auditoria_ux_contagem.py --checar-auditoria  sai com codigo 1 se nao der
                                                           11 / 2 / 11 / 26 (o estado do
                                                           commit ba7016f, de 04/12/2026)

Telas que saem do menu (ex.: Edge e Pitch mode, desde o passo 5a) nao entram na contagem.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1] / "frontend"
# Totais da auditoria de 04/12/2026 (commit ba7016f).
ESPERADO = {"telas": 11, "menus": 2, "itens": 11, "acoes": 26}


def ler(nome: str) -> str:
    return (RAIZ / nome).read_text(encoding="utf-8")


def unicos(padrao: str, texto: str) -> list[str]:
    vistos: list[str] = []
    for achado in re.findall(padrao, texto):
        if achado not in vistos:
            vistos.append(achado)
    return vistos


def contar() -> dict[str, object]:
    html = ler("index.html")
    js = ler("app.js")

    nav = re.search(r'<nav class="nav-list">(.*?)</nav>', html, re.S)
    rotas = unicos(r'data-route="([^"]+)"', nav.group(1) if nav else "")
    abas = unicos(r'data-management-tab="([a-z]+)"', js)
    janelas = re.findall(r"confirm\(", js)

    # Acoes do topo e filtros (index.html)
    marca = len(re.findall(r'<a class="brand"', html))
    filtros = len(re.findall(r'<(?:select|input) id="(?:risk|dairy|region|search)Filter"', html))
    topo = len(unicos(r'<button[^>]*id="(resetFilters|openManagement|openEvents)"', html))

    # Acoes renderizadas pelo app.js
    radar = re.search(r"RADAR_DIM_LABELS\s*=\s*\{(.*?)\}", js, re.S)
    radar_dims = len(re.findall(r"(\w+)\s*:\s*\"", radar.group(1))) if radar else 0
    fornecedor_360 = 1 if "data-supplier=" in js else 0
    simulador = len(re.findall(r'\$\{slider\("', js))

    ids_de_acao = [
        # Cadastro de fornecedores: envio, limpar, editar, inativar
        "Salvar fornecedor",
        'id="resetSupplierForm"',
        "data-edit-supplier=",
        "data-delete-supplier=",
        # Lancamentos: envio, limpar tudo
        "Salvar lançamento",
        'id="clearEvents"',
        # Onboarding: envio
        "Executar onboarding",
        # Planos: sincronizar, concluir/reabrir, atualizar, excluir, salvar andamento
        'id="syncSuggestedPlans"',
        "data-toggle-plan=",
        "data-edit-plan=",
        "data-delete-plan=",
        "Salvar andamento",
    ]
    faltando = [item for item in ids_de_acao if item not in js]
    botoes_js = len(ids_de_acao) - len(faltando)

    telas = (len(rotas) - 1) + len(abas) + len(janelas)
    acoes = marca + filtros + topo + radar_dims + fornecedor_360 + botoes_js + simulador

    return {
        "telas": telas,
        "menus": int(bool(rotas)) + int(bool(abas)),
        "itens": len(rotas) + len(abas),
        "acoes": acoes,
        "_detalhe": {
            "rotas": rotas,
            "abas_operacao": abas,
            "janelas_confirm": len(janelas),
            "acoes_topo_e_filtros": marca + filtros + topo,
            "radar_dims": radar_dims,
            "fornecedor_360": fornecedor_360,
            "botoes_operacao_e_planos": botoes_js,
            "controles_simulador": simulador,
            "nao_encontrados": faltando,
        },
    }


def main() -> int:
    checar = "--checar-auditoria" in sys.argv[1:]
    resultado = contar()
    for chave, valor in resultado["_detalhe"].items():
        print(f"  {chave}: {valor}")
    ok = True
    for chave, esperado in ESPERADO.items():
        achado = resultado[chave]
        marca = "igual" if achado == esperado else f"{achado - esperado:+d}"
        ok = ok and achado == esperado
        print(f"{chave:>6}: {achado} (auditoria: {esperado}) {marca}")
    return 0 if ok or not checar else 1


if __name__ == "__main__":
    sys.exit(main())
