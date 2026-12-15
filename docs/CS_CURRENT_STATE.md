# CS Navigator — current state / estado atual

> **CS Navigator Community 0.22.0 — One Click:** [baixar plugin completo](https://github.com/eusourmr/chatgpt-skills/releases/latest/download/cs-navigator-community.zip) · [baixar Skill curadora](https://github.com/eusourmr/chatgpt-skills/releases/latest/download/cs-navigator-skill.zip). Download permanente; instalação depende da interface. Onboarding simplificado, pacote de submissão skills-only preparado; publicação no diretório oficial não verificada. Web privada 0.21.0 preservada. [Install / instalação](INSTALL_COMMUNITY_0220.md).


> **Historical Community 0.21.0 — public GitHub download:** the portable six-Skill edition has no private app binding or mandatory MCP. Download the complete plugin or individual curator/specialist Skill ZIPs from [Releases](https://github.com/eusourmr/chatgpt-skills/releases/tag/cs-navigator-v0.21.0); use only supported installation surfaces. GitHub distribution does not establish OpenAI directory approval or host qualification. The original 0.17.0 Evergreen Core is a separate legacy package; the private Web 0.21.0 remains unchanged. [Installation / instalação](INSTALL_COMMUNITY_0210.md).


> **Web 0.21.0 — Natural Intelligence:** private stable-version track consolidates CS-SQ-01, CS-WEB-01 and CS-HUM-01 across the six existing Skills. 0.21.0 was installed and read back on 4 Dec 2026 (24 files, six Skills); beta.9 is the rollback baseline and beta.10 is a historical development checkpoint. This already-open session still returned beta.9 via the Skill reader; fresh-chat activation remains unverified. Host qualification, comparative benefit and public approval remain unverified. See [usage and release boundaries](CS_WEB_0210.md).


**Revisão:** 15/12/2026. Este documento é o ponto de referência ativo; notas datadas, manifests de release e evidências históricas permanecem imutáveis. Não confundir qualidade editorial, fonte, CI, instalação, leitura no host, execução e resultado real.

| Dimensão | Estado confirmado | Limite |
| --- | --- | --- |
| Community 0.22.0 | Fonte portátil, onboarding CS-ON-01, metadados de diretório, links permanentes de download; publicação automatizada por workflow após merge | Sem aprovação do diretório ou homologação independente |
| Community 0.21.0 — histórico | Distribuição pública GitHub: plugin portátil e seis ZIPs de Skill, publicada, oito ativos confirmados pela API em 15/12 | Sem aprovação OpenAI ou homologação independente; sem app privado |
| GitHub núcleo Evergreen legado | [0.17.0](https://github.com/eusourmr/chatgpt-skills/releases/tag/cs-navigator-v0.17.0), release histórica verificada pela API, publicada 11/10/2026 | Não prova publicação no diretório OpenAI |
| CLI npm | 0.4.0, linha independente conforme metadados do projeto | Não instala automaticamente o plugin Web |
| 0.18 RC3 | Candidata histórica com testes MCP CI | Não homologada no host |
| Web Labs pessoal — rollback | 0.20.0-beta.9, instalação e 21 arquivos verificados em 26/11; substituída pela 0.21.0 em 04/12 | Sessão de 04/12 devolveu beta.9; leitura de 15/12 confirmou 0.21.0 |
| Web 0.21.0 | Instalada em 04/12, 24 arquivos relidos, seis Skills com CS-HUM-01, quatro com CS-WEB-01; 11/11 workflows da PR #149 aprovados | Nesta sessão de 15/12 a leitura direta confirmou 0.21.0; homologação independente pendente |
| Web Labs histórica | 0.20.0-beta.10, experimento isolado na main via [PR #147](https://github.com/eusourmr/chatgpt-skills/pull/147), merge 4bfbbdddbc397618d0462b2f8863dd67d33953c2 | Não instalada; 0 casos WEB de host executados |
| CI beta.10 | Quatro workflows concluídos com sucesso no head e308ee4c274c047cecefc4fab95d94cf87f7c390; [build e artefato](https://github.com/eusourmr/chatgpt-skills/actions/runs/47343690966) | Hash do artefato externo do Actions não é hash do ZIP interno; não inferir homologação |
| Registry | Chamada real registry_status em 04/12: 61 capacidades distribuíveis, publicação declarada 11/10/2026, snapshot revisado em 23/11 | Metadados somente leitura; não significa 61 capacidades instaladas |
| Catálogo | 79 itens de qualidade, 80 editoriais (uma coleção), 63 autorais, 48 rascunhos, 31 com revisão vencida (>90 dias) em 15/12 | Sem promoção de rascunhos por contagem |
| Diretório público OpenAI | Aprovação/publicação não verificadas nesta revisão | Último registro de portal é histórico |

## Proveniência do Registry (F3.2)
Em 04/12/2026, a resposta conectada confirmou `source_commit=946723c75683021ab5e733e83c08aa44522f540d`, `source_git_blob_sha1=96128c4ef9bbc09415e01c09d6e7aa64bb115877`, `raw_source_commit=development`, `provenance_state=snapshot_content_verified_original_publication_unknown`, `original_publication_commit_verified=false`. O snapshot atual está fixado; o commit original de publicação não é conhecido. Preservar a data histórica e o [recibo de 23/11](../trust/qualification/registry/live-provenance-checkpoint-2026-11-23.json). A nova chamada verificou apenas status; não repetiu todos os testes de exclusão.

## CS-WEB-01
[Experimento beta.10](../experiments/modern-web-guidance-beta10/README.md), licença upstream Apache-2.0, commit fixado 9eb7c2884b645e85d6da1731fcaa96f5146f01a6. Inventário de 237 guias/referências; duas entradas de Skill e trechos de 16 guias examinados. Síntese própria, quatro especialistas ampliados, duas Skills inalteradas, sem nova dependência, permissão ou Registry. O índice não equivale à leitura integral. CI verificou build determinístico, checksum, seis Skills e vínculo de app preservado. A fonte histórica beta.9 continua em `plugins/cs-navigator-web-labs-current`; o experimento beta.10 é preservado; a fonte ativa 0.21.0 está em `plugins/cs-navigator-web-stable`. Artefato Actions ID 15846941830 (digest externo sha256:c067bac6a244f4f1d8f3bbc1b3d4a35fa018302032664019975f78b6476c684b).

## Recibo da instalação 0.21.0

Em 04/12/2026, o Plugin Creator atualizou o mesmo plugin pessoal privado, release `pluginrel_6b12c46a1a788191abf88527d1b531c4` (anterior `pluginrel_6b08162e0b748191ab234f0e0b2a1b90`). A leitura posterior confirmou 24 arquivos, seis Skills com CS-HUM-01 e CS-SQ-01, quatro com CS-WEB-01, manifesto com 17 hashes e vínculo Registry preservado. O ZIP de CI foi conferido localmente, SHA-256 `d6fbe9f47411f7a8d2d681ed536b69e888dc35fd54f88b8a749b3103b713f91c`. [PR #149](https://github.com/eusourmr/chatgpt-skills/pull/149), [build](https://github.com/eusourmr/chatgpt-skills/actions/runs/47347054984). Leitura direta nesta sessão ainda retornou beta.9; não presumir cache ou atualização automática. Registry respondeu 61 capacidades após a atualização. Não houve execução independente dos casos de host.

## Portões abertos
- P0 Community 0.22.0: confirmar elegibilidade de publicador skills-only, upload no portal, identidade, scans e atestações; publicação oficial somente após aprovação. [Submissão](SUBMISSION_COMMUNITY_0220.md).
- P0 Web 0.21.0: build, atualização privada e leitura posterior concluídos; confirmar versão carregada em novo chat e executar WEB01–12 e HUM01–12. [Modo de uso](CS_WEB_0210.md).
- P0 F3.1/CUR08: doze casos em sessões independentes, inventário e leitura reais; congelar versão alvo antes da execução.
- P0 PC-04: controle sem CS, tratamento isolado, mesmos prompts/modelo/configuração e revisão independente; [issue #144](https://github.com/eusourmr/chatgpt-skills/issues/144).
- P0 WEB01–12: qualificar a 0.21.0 no host; instalação privada e comportamento são evidências distintas.
- P1 Frescor: 31 registros vencidos por idade, revisão de fonte necessária; nenhum timestamp renovado sem evidência.
- P1 F3.3: três revisões iniciais de fonte, 12 casos planejados, 48 rascunhos ainda não promovidos.
- P1 F4: testar instalação/atualização/rollback por terceiro, sincronização pessoal não demonstrada. Build canônico F4.1 está concluído; F3.2 snapshot verificado, origem histórica desconhecida.
- P2 distribuição pública somente após requisitos externos e revisão explícita.

## Política de manutenção
Não alterar releases estáveis ou registros históricos para simular avanço. Atualizar o estado ativo somente mediante evidência datada; o progresso editorial gerado mantém seus próprios denominadores e datas. UMNOO/Noem não integrado; não misturar projetos. Não alegar inteligência treinada, eficácia comparativa, ativação universal ou publicação sem prova.

[Roadmap](../ROADMAP.md) · [Instalação beta.9](CS_BETA9_PLUGIN_INSTALL_2026-11-26.md) · [Histórico](../CHANGELOG.md).
