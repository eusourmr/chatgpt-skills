# CS Navigator Community 0.21.0 — instalação / installation

**O canivete suíço de Skills, acessível pelo GitHub.** Projeto independente, MIT.

## Comece pelo menor caminho

[Downloads / release 0.21.0](https://github.com/eusourmr/chatgpt-skills/releases/tag/cs-navigator-v0.21.0).

1. **Skill curadora:** baixe `cs-navigator-community-skill-0.21.0.zip`. No ChatGPT, se a interface permitir, abra Plugins > Habilidades (Skills) > Adicionar > Enviar do computador. Instale e abra um chat novo; peça **Ativar CS Navigator**. O curador pode aplicar suas referências próprias, mas não instala outros especialistas.
2. **Plugin completo:** baixe `cs-navigator-community-0.21.0.zip`. Se o host oferece upload de plugins, envie esse ZIP e confirme a instalação. Inclui seis Skills sem app privado ou MCP obrigatório. Em workspace gerenciado, o administrador pode importar o marketplace GitHub do repositório; escolha a entrada **CS Navigator — Community** (nome técnico `cs-navigator-community`). O antigo `cs-navigator` continua 0.17.0; não é uma atualização automática da identidade antiga.
3. **Especialistas opcionais:** os cinco ZIPs individuais permitem instalar somente os fluxos necessários. Não envie o ZIP do plugin como Skill individual.

Sem upload disponível, copie esta preferência nas Instruções personalizadas: "Sempre que o CS Navigator estiver disponível, use-o como curador de qualidade; responda diretamente, selecione a menor capacidade suficiente, preserve fatos, voz e significado, confira a entrega. Se não estiver disponível, responda nativamente." Isso não instala nem ativa o plugin. Não prometer ativação global. A disponibilidade varia com plano, produto, permissões e workspace.

## English

Use the standalone curator Skill ZIP on a supported Skills upload surface, or the complete Community plugin ZIP on a supported plugin installation surface. In managed workspaces, import the GitHub marketplace and choose the Community entry, not the legacy 0.17.0 entry. Optional specialist ZIPs are separate. In a new chat where the curator is available, say "Use CS Navigator as my curator in this conversation." No account-specific app or required MCP. The optional read-only Registry can only be used if a separately authorized tool is exposed by the host.

## Integrity and limitations

Verify checksums with `sha256sum -c SHA256SUMS.txt` after downloading all seven ZIPs, or compare an individual file with its corresponding checksum. On Windows PowerShell use `Get-FileHash -Algorithm SHA256 <file.zip>`. Source and deterministic build are public. GitHub availability is not an OpenAI Plugin Directory listing. Independent third-party installation and host/A/B tests remain pending (#144). No claims of universal compatibility, global interception or tested superiority.

Official guidance: [Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), [Plugins](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt), [GitHub marketplace](https://help.openai.com/en/articles/20001504-importing-and-syncing-plugin-marketplaces-from-github).
