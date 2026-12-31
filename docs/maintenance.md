# Maintenance · Manutenção

## English

Use Python 3.10 or later from the repository root. No third-party packages are required for the checks.

```sh
python -B release.py
```

The script checks both manifests, the 19 skills, 28 shortcuts, internal links, inventory, spending totals and a simulated forecast. It runs the unit tests and builds a complete plugin ZIP in `dist/`. Keep both manifest versions in sync. Publish only the generated ZIP as the installable asset.

For conversational testing, start a fresh chat for each prompt in [the 25 scenarios](../tests/scenarios.json). Check the loaded version, sources, budget and exclusions. Expect a mean of 4 from scores 0 and 8 with one unrated wear. The only eligible seller in the three-offer exercise is C. Never recommend a seller with an unknown identity.

The [optional Playwright configuration](playwright-mcp.optional.json) is for a local MCP client. Review [the upstream project](https://github.com/microsoft/playwright-mcp) before enabling it. It can download software on first use. Use only public pages without credentials. Browser isolation does not restrict network access.

## Português

Use Python 3.10 ou superior na raiz do repositório. Os testes usam apenas a biblioteca padrão.

```sh
python -B release.py
```

O script verifica os dois manifestos, 19 especialidades, 28 atalhos, links internos, acervo, gastos e uma previsão simulada. Executa os testes unitários e gera o ZIP completo em `dist/`. Atualize a versão nos dois manifestos e publique o ZIP gerado como pacote instalável.

Abra uma conversa nova para cada pergunta dos [25 cenários](../tests/scenarios.json). Confira versão, fontes, orçamento e exclusões. A média das notas 0 e 8 com um uso sem avaliação deve ser 4. No exercício das três ofertas, apenas C é elegível. Nunca recomende um vendedor sem identificação.

A [configuração opcional do Playwright](playwright-mcp.optional.json) destina-se a um cliente MCP local. Revise o [projeto original](https://github.com/microsoft/playwright-mcp) antes de ativar. O primeiro uso pode baixar software. Use apenas páginas públicas sem credenciais. O isolamento do navegador não restringe o acesso à rede.
