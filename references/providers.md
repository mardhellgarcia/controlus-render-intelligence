# Provedores e controle de custos

## Ordem de execução
1. Ferramenta nativa de imagens disponível na sessão, franquia incluída, sem custo marginal adicional confirmado; não assumir uso ilimitado.
2. Se necessário, demonstração gratuita do Hugging Face ZeroGPU / Gradio, escolhida e confirmada em tempo real. Não automatizar sem permissão do serviço, não subir imóveis reais ou informação confidencial a serviços externos sem autorização.
3. Comparação manual com planos gratuitos de Render AI, mnml.ai, Renderize AI ou ReRender AI. Créditos da interface não implicam API gratuita.
4. Provedor comercial somente com autorização específica, preço atualizado, orçamento explícito, credencial por variável de ambiente e integração implementada. Esta versão não possui conectores pagos.

## Referências oficiais
- ChatGPT Images: https://help.openai.com/en/articles/11084440-images-in-chatgpt
- HF ZeroGPU: https://huggingface.co/docs/hub/spaces-zerogpu
- HF Spaces API: https://huggingface.co/docs/hub/spaces-api-endpoints
- fal: https://fal.ai/pricing
- Google Cloud: https://cloud.google.com/model-garden/pricing
- mnml: https://developers.mnml.ai/
- FLUX.2: https://github.com/black-forest-labs/flux2
- Depth Anything V2: https://github.com/DepthAnything/Depth-Anything-V2

## Controle
Usar `python scripts/cost_guard.py --mode free --provider native --count 1 --confirmed-included` para uma operação nativa quando a franquia estiver confirmada. O sinalizador é confirmação humana/operacional, não consulta de quota.

Para estimativa paga offline: `python scripts/cost_guard.py --mode professional --provider external --count 3 --usd-per-call 0.10 --fx 5.50 --budget-brl 5`. Sem `--approved`, o trabalho continua bloqueado. Inserir preço verificado, incluindo entradas, saída, tentativas e taxas. A saída nunca efetua cobrança ou autorização real de um serviço. Não executar API a partir desse script.
