# Controlus Render Intelligence v1.1

Skill experimental da Controlus Sistemas Inteligentes para visualização arquitetônica com IA, priorizando fidelidade ao projeto e controle de custos.

## O que faz

- Render a partir de croquis, plantas e imagens de referência.
- Humanização de plantas, estudos de materiais, fachadas e interiores.
- Geometry Guard: identifica elementos que devem permanecer fixos e revisa divergências.
- Comparação visual e métricas heurísticas offline, quando o enquadramento é equivalente.
- Geração nativa de imagens na conta do arquiteto, sem APIs pagas por padrão.
- Assinatura visual discreta Controlus Render Intelligence no rodapé; pode ser omitida a pedido. Não há cobrança ou verificação de assinatura nesta versão.

## Comece aqui

1. Leia o [guia de teste](docs/guia-teste.md).
2. Baixe o repositório em **Code → Download ZIP**.
3. Em um assistente compatível com skills, importe a pasta extraída (ou compacte a pasta conforme o importador). O arquivo de entrada é [SKILL.md](SKILL.md).
4. Se não houver importador, anexe SKILL.md, referências e a imagem do caso em uma conversa e solicite que o assistente siga as instruções.
5. Experimente primeiro uma fachada ou uma planta sintética. A geração depende da disponibilidade e dos limites do seu assistente.

## Referências sintéticas próprias

| Caso | Referência |
|---|---|
| Fachada | [01-facade.png](assets/fixtures/01-facade.png) |
| Croqui | [02-sketch.png](assets/fixtures/02-sketch.png) |
| Interior | [03-interior.png](assets/fixtures/03-interior.png) |
| Planta | [04-floorplan.png](assets/fixtures/04-floorplan.png) |
| Controle de materiais | [05-material-control.png](assets/fixtures/05-material-control.png) |
| Controle com janela deslocada | [06-drift-control.png](assets/fixtures/06-drift-control.png) |

Os desenhos foram criados para teste; não são plantas de clientes nem renders produzidos por IA.

## Testes locais

Com Python 3, Pillow e NumPy instalados:

```sh
python -m pip install Pillow numpy
python scripts/self_test.py
```

Dez testes offline aprovados na publicação. Nenhuma chamada de rede durante a bancada. A comparação não comprova medidas, compatibilidade BIM ou conformidade com normas.

## Feedback

Use a aba **Issues** para relatar a qualidade, alterações de geometria, número de tentativas e dificuldades. Não publique projetos confidenciais, credenciais ou dados de clientes. Se o projeto ajudar no seu trabalho, uma estrela no GitHub é bem-vinda.

**Versão experimental:** não é software CAD/BIM, nem substitui a revisão do arquiteto. O repositório é público para consulta e testes; uma licença de distribuição ainda não foi definida.
