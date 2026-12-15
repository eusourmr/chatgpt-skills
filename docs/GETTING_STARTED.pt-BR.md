# CS Navigator — Como usar no ChatGPT, Codex e no repositório

> **CS Navigator Community 0.22.0 — One Click:** [baixar plugin completo](https://github.com/eusourmr/chatgpt-skills/releases/latest/download/cs-navigator-community.zip) · [baixar Skill curadora](https://github.com/eusourmr/chatgpt-skills/releases/latest/download/cs-navigator-skill.zip). Download permanente; instalação depende da interface. Onboarding simplificado, pacote de submissão skills-only preparado; publicação no diretório oficial não verificada. Web privada 0.21.0 preservada. [Install / instalação](INSTALL_COMMUNITY_0220.md).


> **Checkpoint histórico Community 0.21.0 — download público no GitHub:** edição portátil de seis Skills, sem app privado ou MCP obrigatório. Baixe o plugin completo ou os ZIPs individuais na [release](https://github.com/eusourmr/chatgpt-skills/releases/tag/cs-navigator-v0.21.0). Use apenas as opções de instalação disponíveis na conta. Distribuição GitHub não é aprovação no diretório OpenAI nem homologação de host. O núcleo 0.17.0 permanece como pacote legado separado; Web privada 0.21.0 preservada. [Installation / instalação](INSTALL_COMMUNITY_0210.md).


> **Web 0.21.0 — Natural Intelligence:** linha privada com versão estável, consolidando CS-SQ-01, CS-WEB-01 e CS-HUM-01 nas seis Skills existentes. 0.21.0 instalada e relida em 04/12/2026 (24 arquivos, seis Skills); beta.9 é rollback e beta.10 é checkpoint histórico. Esta sessão ainda retornou beta.9 na leitura direta da Skill; falta testar um novo chat. Homologação no host, ganho comparativo e aprovação pública ainda não comprovados. Veja [como usar](CS_WEB_0210.md).


**Revisão operacional inicial:** 06/11/2026. **Instalação verificada:** 26/11/2026. **Estado do repositório revisado:** 04/12/2026. Guia operacional, não anúncio de publicação pública.

## Comece pelo problema, não pela pasta

> **Instalação privada histórica (26/11/2026):** [`0.20.0-beta.9`](https://chatgpt.com/plugins/plugins_6aee22530eb88191bed0e982d96d1218), com 21 arquivos, seis Skills e CS-SQ-01 confirmados após atualização. A versão `0.20.0-beta.8` permanece como rollback. **Roteamento automático e ganho comparativo em conversas novas ainda não homologados.** [Checkpoint](CS_BETA9_PLUGIN_INSTALL_2026-11-26.md). Marco histórico HOST-03R: [`0.20.0-beta.4`](CS_NAVIGATOR_ESTADO_E_CONTINUIDADE_2026-11-06.md).

> **Checkpoint histórico beta.10 (04/12/2026):** Web Labs `0.20.0-beta.10` integrada como experimento isolado ([PR #147](https://github.com/eusourmr/chatgpt-skills/pull/147)); build reproduzível e quatro workflows CI aprovados. CS-WEB-01 amplia quatro das seis Skills, com 237 caminhos de referência indexados e 16 guias examinados por amostragem, não integralmente. **Não instalada nem homologada no host.** A fonte beta.10 permanece preservada; 0.21.0 substitui beta.9 na conta privada. [Estado atual](CS_CURRENT_STATE.md). Use a 0.21.0 instalada em novo chat; confirme a versão antes de depender dela.

- Para uma tarefa simples, use o ChatGPT normalmente. **Não é necessário instalar uma skill** para perguntar, escrever, criar ou analisar com os recursos nativos.
- Para um workflow reutilizável, verifique se há uma skill **disponibilizada pela interface** ou um plugin que realmente a contenha. Use o seletor `@` quando ele aparecer ou siga a invocação suportada pelo seu host.
- Para trabalho de programação local, use Codex/CLI/IDE e configure as skills no ambiente local. O pacote npm `chatgpt-skills` é uma ferramenta de descoberta/instalação **local**; executar `npx` não instala automaticamente um plugin no ChatGPT web ou Android.
- Para acesso a catálogo remoto/ferramentas MCP, um plugin precisa estar instalado, acessível e com servidor real configurado. Um arquivo ZIP ou link de GitHub **não** constitui conexão.

## Quatro estados que não podem ser confundidos

| Estado | Evidência necessária |
|---|---|
| Descoberta | A capacidade consta no catálogo versionado; isso não é ativação |
| Instalação | O host/conta indica o recurso instalado ou plugin cadastrado; ZIP baixado não conta |
| Carregamento | O host expõe o recurso na conversa ou evidencia leitura do arquivo de skill |
| Execução | Registros de chamada/ferramenta/resultado e, separadamente, evidência do objetivo do usuário |

A ausência de uma skill numa lista **da sessão atual** é apenas ausência de evidência de disponibilização naquela sessão, não prova de ausência no backend da conta. Uma frase como "use CS Navigator" não executa por si uma ferramenta MCP.

## ChatGPT — caminho para usuário final

1. Abra **Plugins** na barra lateral e examine o que está disponível para sua conta e espaço de trabalho.
2. Se houver uma seção **Habilidades/Skills**, confira se existe uma skill instalada ou criável. A disponibilidade para skills autônomas depende do plano, da configuração do workspace e da interface; não presuma que esteja presente.
3. Para plugins, use o diretório para instalar um plugin compatível ou o Plugin Creator quando disponível. A permissão de **upload de ZIP de plugin** pode depender de um administrador/workspace na interface web.
4. Em uma nova conversa, selecione/mencione pelo `@` **somente se a interface realmente apresentar** o plugin ou a skill. Verifique o comportamento e se ferramentas esperadas aparecem.
5. Se não houver recurso instalável na interface, ainda é possível usar uma instrução de curadoria como **preferência conversacional**, mas não atribua a ela execução de skill, registro, persistência ou MCP.

**Exemplos de tarefas**
- Sem plugin: "Analise esta decisão e diga o próximo passo com os fatos disponíveis." (ChatGPT nativo).
- Com recurso **realmente disponível**: selecione `@CS Navigator` na interface e diga "Escolha o caminho mais simples para revisar meu texto sem mudar seus fatos".
- Para teste: "Quais ferramentas deste plugin você realmente tem disponíveis e quais invocou? Distinga instruções carregadas de ferramentas executadas."

## Codex e instalações locais

- Uma pasta contendo `SKILL.md` pode ser usada no ambiente local/IDE/CLI compatível. Leia a documentação da ferramenta e veja seu diretório de destino.
- A CLI npm `chatgpt-skills` não sincroniza automaticamente skills com a conta ChatGPT. A presença de arquivos no seu dispositivo é apenas evidência local.
- Reabra/recarregue o host quando necessário; confirme que o recurso é listado antes de declarar sucesso.

## Projeto CS — situação verificável (em 06/11/2026)

| Linha | Evidência e limite |
|---|---|
| Catálogo do GitHub | `catalog/skills.json` contém 80 entradas editoriais; uma é coleção; `catalog.json` contém 79 itens classificados para acompanhamento |
| Core autoral | 63 skills no catálogo editorial, mas a maior parte permanece em estado de projeto e não possui piloto de execução individual |
| Web 0.21.0 | Plugin pessoal instalado e fonte conferida; seis Skills; beta.9 é rollback; roteamento em novo chat ainda a testar |
| Plugin privado 0.17 | Versão 0.17.0 está registrada no backend da conta em inspeção anterior; isso não garante visibilidade ou instalação nesta sessão |
| RC3/0.18 | Testes de MCP no CI passaram; pacote de avaliação não prova instalação ou ativação no ChatGPT |
| Submissão pública | Não tratar como aprovada/publicada sem confirmação do portal e fonte atual |
| MCP | Registry é metadado; nenhuma skill externa arbitrária é automaticamente executável por estar indexada |

Os documentos históricos da 0.9.4, 0.15 e da 0.16 são registros de versão, não guia de instalação atual.

## Quando um ZIP serve

**ZIP de skill independente**: tem formato de skill e só deve ser enviado à superfície compatível quando disponibilizada.

**ZIP de plugin**: tem raiz `plugin.json` e `skills/<nome>/SKILL.md`; um `mcp.json` válido é necessário se o plugin declarar um servidor. A interface de envio, permissões e disponibilidade são específicas do host.

**ZIP de avaliação/CI**: pode conter instruções, relatórios e checksums sem estrutura instalável. **Não instalar como se fosse plugin**.

## Solução de problemas

1. Se "não aparece em Criados por você", confira o **escopo correto** (plugin vs habilidade), a conta/workspace e a forma como o pacote foi efetivamente cadastrado.
2. Se o plugin consta no backend, mas não está selecionável, considere a ativação **pendente**, não "testada".
3. Se a skill é visível, mas o MCP não, examine endpoint, permissão, autenticação, superfície e versão do servidor — sem inventar logs.
4. Não envie dados privados a um endpoint experimental; use objetivos sintéticos.
5. Se a instalação autônoma não está disponível no seu plano/workspace, use o ChatGPT nativo ou um plugin compatível; não prometa um botão inexistente.

## Documentação de referência

- [OpenAI — Skills no ChatGPT](https://help.openai.com/pt-br/articles/20001066-skills-in-chatgpt)
- [OpenAI — Plugins no ChatGPT](https://help.openai.com/pt-br/articles/20001256-plugins-in-chatgpt)
- [OpenAI — Build Skills](https://learn.chatgpt.com/docs/build-skills)
- [OpenAI — Package your plugin](https://developers.openai.com/plugins/build/plugins)

**Política de linguagem:** diferenciar `designed`, `CI-tested`, `host-loaded`, `tool-invoked` e `outcome-verified`. Nunca inferir os últimos três pelos anteriores.
