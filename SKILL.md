---
name: controlus-render-intelligence
description: "Renderização e visualização arquitetônica Controlus: transformar croquis, plantas, capturas de SketchUp/BIM e fotografias em renders interiores/exteriores, editar materiais, iluminação e mobiliário, preservar geometria, comparar versões e estimar custos. Use em pedidos de Render AI, archviz, Geometry Guard, plantas humanizadas, validação visual ou testes gratuitos de motores de imagem."
---

# Controlus Render Intelligence — v1.0

Operar em português por padrão. Tratar toda imagem como visualização conceitual, não como projeto executivo, BIM ou prova de medidas.

## Regra de custo zero

- Iniciar em modo gratuito: usar a ferramenta nativa de imagens quando disponível e dentro da franquia incluída, sem comprar créditos. Informar que ela consome a franquia e pode ter limites.
- Não chamar APIs externas pagas, ativar faturamento, comprar créditos, fornecer chave ou trocar automaticamente para um serviço pago. Quando houver limite, parar ou entregar análise/prompt e pedir decisão.
- Para alternativa externa gratuita, confirmar acesso, custo realmente zero, licença, quota e autorização do usuário para transferir arquivos. Nunca enviar projetos privados a demos públicas sem consentimento específico. Não contornar limites.
- Não confundir API gratuita com crédito gratuito de interface. Não inventar endpoint, saldo, preço ou disponibilidade.
- Ler [provedores e custos](references/providers.md) antes de integrar qualquer provedor. Usar `scripts/cost_guard.py` para orçamento offline e bloqueio de custo desconhecido. O script não chama nenhuma API.
- Modos econômico/profissional só após orçamento, autorização explícita e confirmação de limite; não estão integrados nesta versão.

## Procedimento

1. Identificar origem, ambiente, intenção, enquadramento e restrições. Caso o usuário não forneça referência para teste, selecionar uma das imagens sintéticas em [assets/fixtures](assets/fixtures/manifest.json).
2. Ler [workflows](references/workflows.md) para escolher o fluxo e [Geometry Guard](references/geometry.md) para registrar itens protegidos. Criar uma lista de elementos invariantes; identificar ambiguidades sem inventar medidas.
3. Formular instruções positivas e restrições; distinguir pedido de ajuste de material de pedido de redesign. No modo estrito, fixar câmera, proporção, volumetria, aberturas e posição relativa. Manter a referência como entrada na edição de imagem, quando a ferramenta permitir.
4. Gerar inicialmente uma única versão em resolução moderada; não prometer máscara, seed, mapa de profundidade ou parâmetro que a ferramenta não ofereça. Se ferramenta nativa indisponível, parar ou usar alternativa gratuita confirmada; não simular resultados.
5. Visualizar lado a lado o original e o candidato. Se houver acesso aos arquivos raster, executar `scripts/compare_geometry.py` conforme Geometry Guard; os indicadores são heurísticos, não prova geométrica. Para imagens com outro ângulo, crop ou planta convertida em perspectiva, não usar comparação pixel a pixel. Fazer inspeção visual e registrar divergências.
6. Corrigir somente áreas divergentes com referência original; preservar as demais. Limitar a duas novas tentativas por padrão e pedir autorização se não convergir. Nunca declarar um resultado fiel apenas com base no prompt.
7. Entregar o(s) arquivo(s) realmente gerado(s), referência identificada, lista de alterações, discrepâncias ou incertezas, modo/provedor, custo adicional efetivo se conhecido e estado de revisão. Salvar arquivos de trabalho sem sobrescrever originais, seguindo as regras de entrega do ambiente.

## Testes e referências

- O conjunto original sintético contém fachada frontal, croqui, interior em perspectiva, planta baixa e uma variante esquemática de materiais. Há uma variante de controle com janela deslocada.
- Para executar a bancada offline: `python scripts/self_test.py`. Não faz chamadas de rede nem gera imagens por IA.
- Para regenerar as referências sintéticas: `python scripts/make_fixtures.py --out assets/fixtures`.
- Para benchmark manual de provedores, ler [protocolo](references/benchmark.md). Registrar custos e resultados reais, nunca preencher estimativas como medições.
