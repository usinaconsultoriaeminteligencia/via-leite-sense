# Auditoria de UX do painel — dezembro de 2026

> Data: 04/12/2026 · Tipo: auditoria (só leitura). Nenhuma tela foi mudada.
> Código lido: `origin/master` no commit `ba7016f`. O frontend em produção
> (`via-leite-sense.vercel.app`) é igual a esse commit em `index.html`, `app.js`
> e `styles.css` (conferido em 04/12/2026; a única diferença é o fim de linha).
> Skill de referência: `ui-ux-pro-max` (`references/quick-reference.md`).

---

## 1. Como contar

- **TELA** = visão ou janela que a pessoa abre. A rota "Operação" conta pelas suas 3 abas.
- **MENU** = grupo de navegação. Os itens de cada menu são contados à parte.
- **AÇÃO** = botão, link, envio ou controle que faz algo diferente. Um botão repetido em cada linha de tabela conta uma vez.
- Campos de formulário não contam como ação. O botão de envio conta.
- Links do menu e abas são itens de menu, não ações.
- Avisos do navegador (`alert`) não contam como tela: a pessoa não os abre.
- Tecnologia: HTML + JavaScript puro + CSS, servido pela Vercel com um proxy (`frontend/api/proxy.js`).

**Como refazer a contagem:**

```
python docs/auditoria_ux_contagem.py
```

O script só lê `frontend/index.html` e `frontend/app.js`. Ele mostra os totais de hoje e a diferença para esta auditoria. Com `--checar-auditoria`, sai com erro se os totais não forem 11 / 2 / 11 / 26 (o estado do commit `ba7016f`).

## 2. Totais de hoje

| Telas | Menus | Itens de menu | Ações |
|---:|---:|---:|---:|
| **11** | **2** | **11** | **26** |

- Menu 1: menu lateral com 8 itens (`index.html:37-44`).
- Menu 2: abas da Operação com 3 itens (`app.js:852-854`).

## 3. Funcionalidades

| # | Funcionalidade | Quem usa | Telas | Menus | Itens | Ações | Prova |
|---|---|---|---:|---:|---:|---:|---|
| 1 | Navegação e filtros (marca, 4 filtros, Limpar filtros, Cadastrar fazenda) | todos | 0 | 1 | 8 | 7 | `index.html:28, 37-44, 66-67, 74, 83, 89, 95` |
| 2 | Painel executivo | gestor de captação | 1 | 0 | 0 | 0 | `index.html:99`; `app.js:710-776` |
| 3 | Fazendas (carteira) | gestor | 1 | 0 | 0 | 0 | `index.html:100`; `app.js:778-786` |
| 4 | Radar de Risco (agrupar por Produtor, Rota, Laticínio) | gestor, qualidade | 1 | 0 | 0 | 3 | `index.html:101`; `app.js:524, 589` |
| 5 | Fazenda 360 (escolher fazenda) | gestor, técnico | 1 | 0 | 0 | 1 | `index.html:102`; `app.js:802` |
| 6 | Operação › Cadastro de fornecedores (Salvar, Limpar formulário, Editar, Inativar) | gestor | 1 | 1 | 3 | 4 | `app.js:852-854, 894, 895, 1615, 1616` |
| 7 | Janela "Inativar …?" | gestor | 1 | 0 | 0 | 0 | `app.js:1085` |
| 8 | Operação › Lançamentos (Salvar, Limpar lançamentos) | gestor | 1 | 0 | 0 | 2 | `app.js:936, 937` |
| 9 | Operação › Onboarding de cliente (Executar) | administrador | 1 | 0 | 0 | 1 | `app.js:968` |
| 10 | Planos inteligentes (Sincronizar, Concluir/Reabrir, Atualizar, Excluir, Salvar andamento) | gestor, técnico | 1 | 0 | 0 | 5 | `app.js:1342, 1374, 1377, 1380, 1409` |
| 11 | Via Leite Edge (sensores simulados) | demonstração | 1 | 0 | 0 | 0 | `index.html:105`; `app.js:1494-1581` |
| 12 | Pitch mode (3 controles deslizantes) | apresentação | 1 | 0 | 0 | 3 | `app.js:1459-1461` |
| | **Total** | | **11** | **2** | **11** | **26** | |

"Quem usa" vem do `CONTEXT.md` e do texto das telas. Não houve pesquisa com pessoas reais.

## 4. Problemas encontrados

Cada item cita a regra da `ui-ux-pro-max` usada.

| # | Problema | Onde | Regra |
|---|---|---|---|
| 1 | Telas repetidas no menu: "Fazendas" e "Fazenda 360" são lista e detalhe da mesma carteira; "Painel executivo" e "Radar de Risco" mostram os mesmos números de risco | `index.html:37-40` | `nav-hierarchy`, `progressive-disclosure` |
| 2 | 8 itens no menu. No celular (até 1060 px) vira uma grade de 8 links no topo | `styles.css:801-815` | `bottom-nav-limit` (até 5) |
| 3 | Demonstração misturada com produto: "Via Leite Edge" usa dados simulados e "Pitch mode" é simulador para a banca | `app.js:1513`; `index.html:43-44` | `nav-hierarchy` |
| 4 | Ferramenta interna exposta: o Onboarding pede caminhos de pastas do servidor e roda a importação lá | `app.js:957-959, 1181` | `progressive-disclosure` |
| 5 | Apagar sem perguntar: "Limpar lançamentos" apaga todos os lançamentos; "Excluir" plano também apaga sem confirmação | `app.js:1143-1144, 1305-1309` | `confirmation-dialogs`, `undo-support` |
| 6 | Duas ações principais na mesma tela: "Cadastrar fazenda" aparece em todas as telas, junto do envio dos formulários | `index.html:67` | `primary-action` |
| 7 | Botões pequenos para toque: Editar, Inativar, Concluir e Excluir têm 32 px de altura | `styles.css:680` | `touch-target-size` (44 px) |
| 8 | Foco do teclado não aparece: o CSS não tem estilo `:focus` | `styles.css` | `focus-states` |
| 9 | Letra pequena: 15 regras com letra de 12–13 px | `styles.css` | `readable-font-size` (16 px no celular) |
| 10 | Erro em janela do navegador (`alert`), e não ao lado do campo | `app.js:1036, 1176` | `persistent-errors`, `inline-validation` |
| 11 | Botão sem retorno durante o envio: fica ativo enquanto a API responde | `app.js` (formulários) | `loading-buttons` |
| 12 | Nomes trocados: o menu diz "Fazendas", as telas dizem "Carteira de fornecedores" e "Selecionar fornecedor" | `app.js:781, 799` | `navigation-consistency` |
| 13 | Marca: "Via Leite" aparece sozinho em "Via Leite Edge" e "Score VIA LEITE". A marca deve aparecer sempre completa: "VIA LEITE SENSE" | `index.html:43`; `app.js:558, 1503, 1517` | regra de marca do projeto |
| 14 | Dado pessoal: o cadastro pede "CPF ou CNPJ" e, se a API falhar, guarda o cadastro no navegador (`localStorage`) | `app.js:881, 1059, 430` | LGPD |
| 15 | Função escondida: a API gera relatório PDF por fornecedor, mas o painel não tem botão para ele. Só registro; não entra na contagem | `app.js` (nenhum "pdf") | — |

**O que já está bom:**

- Contraste: texto claro 15,8:1, texto cinza 6,3:1, verde 9,3:1 (`color-contrast`).
- Cada campo tem rótulo visível (`form-labels`).
- Cada tela tem endereço próprio com `#` (`deep-linking`).
- Não há animações; `reduced-motion` não se aplica.

## 5. Decisões tomadas (04/12/2026)

| Decisão | Resposta |
|---|---|
| D1 (revista em 04/12/2026) | Menu com **3 itens**: Painel, Fazendas e Planos. Cadastro e lançamentos abrem pelos botões da tela Fazendas. Cada tela segue a regra 4-1-3-3 da `ux-landing-flows` (título de até 4 palavras, subtítulo de 1 linha, até 3 opções); o Painel mostra 3 números e as prioridades, e o resto fica em "Ver detalhes". Quando a `ux-landing-flows` e a `ui-ux-pro-max` discordarem, vale a mais enxuta. "Via Leite Edge", "Pitch mode" e Onboarding ficam escondidos em modo demonstração ou administrador. A versão anterior (4 itens, com Cadastros) foi trocada depois de uma revisão que achou a estrutura carregada |
| D2 | Remover "Limpar lançamentos". Criar a exclusão de um lançamento por vez, com confirmação. Hoje a API só apaga todos de uma vez |
| D3 | Manter "CPF ou CNPJ", com proteção: não guardar o documento no navegador quando a API falhar e mostrar só parte do número na tela |

As mudanças de código dessas decisões ficam para PRs próprios. Este documento só registra o estado de hoje.

## 6. O que não foi verificado

- Nada foi aberto no navegador. Ficam sem verificar: tamanho real dos botões na tela, rolagem para o lado no celular, ordem do Tab, leitor de tela e tempo de carga.
- As pessoas que usam o painel saíram dos documentos, não de conversas com usuários reais.
- As telas que mudam com os dados não mudam a contagem: botões repetidos contam uma vez.
