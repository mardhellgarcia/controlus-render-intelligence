# Workflows arquitetônicos

## Princípios
- Preservar referência e proporção original. Evitar adicionar pessoas, vegetação ou veículos que ocultem os elementos a revisar, a menos que solicitado.
- Para cada render, identificar o que pode mudar, o que não pode mudar e o que é desconhecido.
- Se um usuário solicitar rigor dimensional, pedir o modelo CAD/BIM ou dados de medidas; imagem generativa não garante dimensões.
- Usar variantes com a mesma câmera antes de tentar novos ângulos.

## Fluxos
| Fluxo | Entrada | Alterações permitidas | Restrições |
|---|---|---|---|
| Exterior | foto/captura 3D | acabamentos, iluminação, entorno | massa, telhado, vãos, garagem, câmera |
| Interior | foto/captura 3D | revestimentos, luz, móveis solicitados | paredes, divisórias, portas, janelas, posição de câmera |
| Croqui | desenho | interpretação de materiais e luz | silhueta, vãos, linhas mestras; sinalizar partes ambíguas |
| Planta humanizada 2D | planta | textura, símbolos mobiliários | perímetro, compartimentos, circulação, portas e janelas |
| Planta 3D conceitual | planta | extrusão ilustrativa | não inferir alturas ou medidas como fatos; não equiparar a BIM |
| Materiais | imagem + referência | somente superfícies identificadas | contorno e objetos que não fazem parte da edição |
| Iluminação | imagem | exposição, sombras coerentes, luz artificial | câmera, volumes e composição; respeitar condições solicitadas |
| Staging | ambiente | mobiliário solicitado | estrutura, circulação e vãos; não inventar metragem |
| Melhoria | render existente | nitidez e realismo | preservar conteúdo; não chamar ampliação de resolução nativa |
| Vídeo | imagem aprovada | câmera suave ou atmosfera | continuidade; etapa futura se não houver ferramenta gratuita aprovada |

## Modelo de prompt reutilizável
"Usar a imagem fornecida como referência estrutural obrigatória. Transformar em visualização arquitetônica fotorrealista [interior/exterior], mantendo o mesmo enquadramento, perspectiva, proporção, silhueta e posição de cada abertura. Alterar exclusivamente [materiais/luz/entorno]. Aplicar [estilo e acabamentos], luz [horário], reflexos e sombras coerentes, texturas em escala plausível. Não criar, remover, mover ou redimensionar [lista de elementos protegidos]. Não redesenhar a arquitetura. Sem texto ou marcas d'água adicionados."

Na edição corretiva, mencionar somente a discrepância, referir de novo a fonte e pedir que o restante permaneça intacto. Se máscaras reais estiverem disponíveis, selecionar a menor região útil; caso contrário, não alegar edição pixel-preservada.
