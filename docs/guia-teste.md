# Guia para arquitetos — teste v1.1

## Preparação

Utilize o ZIP do repositório e importe a skill em um assistente que ofereça esse recurso. Se a sua interface não oferecer instalação, anexe o SKILL.md e os documentos de referência necessários à conversa e peça que sejam seguidos. Não é necessário fornecer chave de API.

## Primeiro teste

Anexe assets/fixtures/01-facade.png ou uma imagem de projeto cuja utilização você esteja autorizado a fazer. Envie:

> Utilize a Controlus Render Intelligence v1.1 em modo gratuito e fidelidade estrita. Analise a referência, registre os elementos geométricos que não podem mudar, gere uma visualização realista, preserve câmera, volumetria, posição e quantidade das aberturas. Compare o resultado com a imagem original, identifique divergências e informe tentativas, limites e custo adicional. Não use APIs pagas. Aplique a inscrição Controlus Render Intelligence discretamente no rodapé sem alterar os elementos arquitetônicos.

Experimente também a planta 04-floorplan.png. Solicite humanização em vista superior, sem deslocar paredes, portas ou janelas. Não invente cotas.

## Avaliação

Compare lado a lado a entrada e a saída. Avalie:

- Estrutura, posição das aberturas e câmera (0–5).
- Realismo (0–5).
- Materiais (0–5).
- Tempo, tentativas, créditos e custo adicional efetivo, se conhecido.
- Qualquer alteração não solicitada.

Registre o provedor, data e prompt. O [protocolo de benchmark](../references/benchmark.md) descreve os pesos. Se desejar, abra uma Issue compartilhando apenas dados e imagens que você pode divulgar.

## Limites

As imagens são conceituais. A geometria não é garantida pela geração de IA; sempre revise o resultado. A geração nativa pode consumir a franquia da conta, mesmo sem cobrança adicional. Caso não esteja disponível, a skill entrega análise e instruções em vez de simular um render. Não é uma integração automática com SketchUp, Revit ou outro CAD/BIM.
