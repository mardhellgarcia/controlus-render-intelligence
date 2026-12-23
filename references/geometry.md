# Geometry Guard v1.0

## Registro de elementos protegidos
Anotar tipo, quantidade, posição relativa, orientação, proporção aparente, e opcionalmente caixa delimitadora de cada elemento (coordenadas normalizadas x1,y1,x2,y2 entre 0 e 1). Exemplos: portas, janelas, pilares, telhado/platibanda, paredes, escada, acessos, perímetro de planta. Para cada item, registrar se é confirmado ou ambíguo.

## Comparação
- Visual: verificar se houve adição, omissão, deslocamento, mudança de escala, perspectiva ou oclusão. Separar alterações solicitadas de alterações não autorizadas.
- Quando referência e candidato têm mesma câmera, proporção e recorte, comparar contornos com tolerância espacial. Textura, sombra, iluminação e decoração podem criar ou remover bordas sem mudar a geometria.
- Quando caixas estiverem anotadas nos dois arquivos, comparar por IoU e identificar chaves ausentes/extras. Não inventar caixas; o script não identifica automaticamente objetos.
- Executar:
  `python scripts/compare_geometry.py original.png candidato.png --output-dir resultado`
  ou acrescentar `--landmarks-original original.json --landmarks-candidate candidato.json`.
- JSON de landmarks: objeto {"janela_1":[0.2,0.3,0.4,0.6],"porta_1":[0.5,0.3,0.6,0.8]}. Mesmos IDs significam o mesmo elemento. O manifest inclui anotações de fixtures para demonstração.
- Relatório: cobertura de bordas originais e precisão de bordas candidatas, F1 de bordas, IoU por elemento marcado, aviso de proporção, painel lado a lado e mapa colorido. Os limiares são diagnósticos, não limites arquitetônicos certificados.
- Não usar resultado numérico para alegar precisão dimensional, construção segura ou conformidade. Confirmar visualmente com profissional. Caso a geração mude câmera ou escala, marcar comparação como não aplicável.

## Execução local
Os scripts requerem Python 3, Pillow e NumPy (nenhuma GPU e nenhuma chamada de rede). Se dependências ou arquivos estiverem indisponíveis, não inventar métricas; fazer revisão visual e informar a limitação. No mapa de bordas, verde indica correspondências aproximadas, vermelho indica bordas originais sem correspondência e azul indica bordas candidatas sem correspondência. A pontuação global pode permanecer alta mesmo com erro importante localizado; priorizar a checagem de cada elemento protegido.
