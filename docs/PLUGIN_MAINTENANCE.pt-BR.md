# Manutenção do Plugin CS Navigator

> **CS Navigator Community 0.22.0 — One Click:** [baixar plugin completo](https://github.com/eusourmr/chatgpt-skills/releases/latest/download/cs-navigator-community.zip) · [baixar Skill curadora](https://github.com/eusourmr/chatgpt-skills/releases/latest/download/cs-navigator-skill.zip). Download permanente; instalação depende da interface. Onboarding simplificado, pacote de submissão skills-only preparado; publicação no diretório oficial não verificada. Web privada 0.21.0 preservada. [Install / instalação](INSTALL_COMMUNITY_0220.md).


> **Checkpoint histórico Community 0.21.0 — download público no GitHub:** edição portátil de seis Skills, sem app privado ou MCP obrigatório. Baixe o plugin completo ou os ZIPs individuais na [release](https://github.com/eusourmr/chatgpt-skills/releases/tag/cs-navigator-v0.21.0). Use apenas as opções de instalação disponíveis na conta. Distribuição GitHub não é aprovação no diretório OpenAI nem homologação de host. O núcleo 0.17.0 permanece como pacote legado separado; Web privada 0.21.0 preservada. [Installation / instalação](INSTALL_COMMUNITY_0210.md).


> **Web 0.21.0:** linha privada de consolidação, sem sufixo beta; mesma identidade e app Registry. 0.21.0 instalada e relida em 04/12/2026; beta.9 preservada para rollback. A sessão aberta ainda leu beta.9; ativação em novo chat pendente. A qualificação comportamental e distribuição pública são independentes. [0.21.0](CS_WEB_0210.md).


> Candidato histórico (não atual): **CS Navigator 0.9.2 R3-final**. ZIP SHA-256: `890b4a7f8257021e2dedce10bce0abfa415ca4ebbed44de7966d5b90ca38117b`. A requalificação nativa ainda está pendente; publicação pública exige revisão, aprovação e publicação explícita pela OpenAI.

**Estado revisado em 04/12/2026:** núcleo Evergreen legado `0.17.0`; Web pessoal `0.21.0` instalada e fonte conferida em 04/12; `0.20.0-beta.9` rollback histórico verificado em 26/11 e `0.20.0-beta.10` experimento preservado. Ativação em novo chat e homologação pendentes. Aprovação/publicação no diretório público não verificadas. Veja [estado atual](CS_CURRENT_STATE.md).

[English](PLUGIN_MAINTENANCE.md)

Este documento é o checklist permanente de release e atualização do CS Navigator. O slug técnico continua sendo `cs-navigator`.

## Nunca confundir estes caminhos de distribuição

| Caminho | Uma mudança no GitHub atualiza usuários automaticamente? | O que fazer em uma nova versão |
|---|---|---|
| Marketplace GitHub importado em workspace e acompanhando `main` | **Sim, depois da sincronização do marketplace** | Fazer merge de mudanças válidas e aguardar o sync diário ou usar **Sync now** |
| Marketplace GitHub fixado em tag/SHA | **Não muda de versão sozinho** | Alterar deliberadamente o ref para a nova tag/SHA qualificada |
| Plugin enviado manualmente por ZIP no workspace | **Não** | Abrir o plugin e enviar a nova versão |
| Plugin Directory público da OpenAI | **Não para mudanças de metadata/skills empacotadas** | Enviar novo ZIP para o **mesmo plugin existente**, passar checks/review e publicar a versão aprovada |
| Implementação MCP hospedada de plugin já publicado | Mudanças elegíveis do servidor/ferramentas podem entrar pelo fluxo de scans MCP | Publicar o servidor e revisar/solicitar rescan quando necessário; isso não atualiza Skills/metadados empacotados do CS Navigator |

## Regra atual do CS Navigator

A arquitetura estável 0.17.0 é **Skills + MCP remoto somente leitura**; a Web Labs privada usa o vínculo com o app Registry existente, sem MCP portátil duplicado. Pacotes históricos skills-only não representam a arquitetura atual. Atualizações pessoais são explícitas; sync do GitHub não prova alteração na conta.

Portanto, uma nova versão do CS Navigator **não deve ser considerada atualizada no Plugin Directory público só porque o GitHub mudou**.

Em toda release pública que altere skills, metadata, assets ou o pacote:

1. concluir a qualificação no repositório;
2. congelar a revisão exata do source;
3. construir o ZIP de produção a partir dessa revisão;
4. verificar SHA-256 e conteúdo;
5. atualizar a versão em `plugins/cs-navigator/plugin.json`;
6. atualizar `submission/cs-navigator-<versão>.json`;
7. criar tag/release no GitHub;
8. abrir o **plugin CS Navigator já existente** no portal de submissão da OpenAI;
9. enviar o novo ZIP como nova versão do pacote — **não criar outro plugin duplicado**;
10. resolver findings automáticos;
11. concluir o fluxo de review exigido;
12. depois da aprovação, publicar a nova versão;
13. verificar se o diretório público mostra a versão desejada;
14. registrar a evidência da publicação na issue da release.

Publicar uma atualização aprovada substitui a versão do pacote anteriormente publicada no diretório público.

## Regra do marketplace GitHub

Usar dois modos de forma consciente:

### Desenvolvimento / qualificação

Acompanhar `main` ou branch candidata apenas em workspaces controlados.

- Quando suportado pelo host, o marketplace gerenciado pode verificar atualizações; confirmar cadência e disponibilidade antes da release.
- Use **Sync now** quando precisar atualizar imediatamente.
- Se uma atualização de plugin for inválida, o ChatGPT mantém a última versão importada que funcionava.

### Estável / produção

Prefira tag de release qualificada ou commit SHA imutável.

Exemplo:

```text
cs-navigator-v0.17.0
```

Uma tag/SHA fica fixada de propósito. Ela não avança para uma versão posterior só porque a `main` avançou. Mude o ref do marketplace apenas depois que a nova release passar por todos os gates.

## Lembrete obrigatório de release

Toda release do CS Navigator deve responder a todos estes itens antes de ser encerrada:

- [ ] A versão do plugin foi atualizada?
- [ ] O ZIP de produção foi reconstruído a partir do source qualificado?
- [ ] O SHA-256 coincide com o artefato qualificado?
- [ ] A tag/release do GitHub foi criada?
- [ ] O marketplace GitHub do workspace foi atualizado/sincronizado ou ficou intencionalmente fixado?
- [ ] Se o CS Navigator estiver publicado no diretório público, o **plugin público existente** recebeu o novo ZIP?
- [ ] Os checks/review da OpenAI foram concluídos para a atualização pública?
- [ ] A versão aprovada foi publicada?
- [ ] A versão exibida no diretório público foi verificada?
- [ ] A evidência dessa publicação foi registrada na issue da release?

## Regra para afirmar publicação pública

Release no GitHub, importação em marketplace de workspace ou QA nativo **não provam, sozinhos, publicação no Plugin Directory público**.

Só afirmar “disponível no Plugin Directory público da OpenAI” depois de verificar o plugin publicado no portal/diretório da OpenAI.

## Referências oficiais a conferir antes de cada release pública

- OpenAI Help: Plugins in ChatGPT
- OpenAI Help: Importing and syncing plugin marketplaces from GitHub
- OpenAI Developers: Upload and submit your plugin

As regras da plataforma podem mudar; conferir a documentação oficial antes de toda release pública.

Projeto comunitário independente. Não afiliado nem endossado pela OpenAI.
