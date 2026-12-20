# Gerador 3D (estilo novelinha de frutas)

REGRA DE MONETIZAÇÃO: todo vídeo precisa ter MAIS DE 1 MINUTO (alvo 65-80 s), porque o TikTok só paga vídeos com mais de 1 minuto. Use 13-17 cenas. Depois de gerar, confira a duração com ffprobe; se ficar abaixo de 62 s, acrescente cenas ou falas e gere de novo (as cenas prontas são reaproveitadas). No YouTube continua sendo Shorts (limite de 3 min).

## Como rodar
1. `cd gerador3d && npm i` (instala o three.js)
2. `pip install --break-system-packages kokoro-onnx soundfile numpy pillow playwright` e ffmpeg; precisa de google-chrome (ou `python3 -m playwright install chromium`).
3. Modelos de voz Kokoro em /home/claude/tts/kokoro.onnx e voices.bin (links no FILA.md). Outra pasta: variável TTS_DIR.
4. Servidor local na pasta gerador3d: `python3 -m http.server 8765 &`
5. Prévia: `python3 render.py still NOME` gera out/prev_NOME.jpg (1 quadro por cena). Olhe e corrija.
6. Vídeo: `nohup python3 render.py all NOME > out/NOME.log 2>&1 &` (leva ~20-25 min; cenas já feitas em out/NOME/cN.mp4 são reaproveitadas, então se parar é só rodar de novo). Saída: out/NOME.mp4.

## Formato da história (historias/NOME.json) - veja morango_sogra.json
- titulo_topo: texto no topo da 1ª cena. fim_texto: botão final (padrão "SEGUE PRA MAIS!").
- narrador: {voz, vel}. Vozes pt-br: pf_dora (feminina), pm_alex e pm_santa (masculinas). vel 0.85-1.15.
- cenarios: opções por cenário, ex. {"loja": {"placa": "TEXTO"}, "fachada": {"placa": "TEXTO"}, "sala": {"parede": "#cor", "ceu": "#cor"}}
- elenco: id -> {nome, fruta, roupa ("vestido" ou calça), roupa_cor, calca_cor, sapato, olho, voz, vel, e extras: avental, avental_cor, terno, gravata, colar, oculos, cilios, batom, bigode, laco, laco_cor, lenco, lenco_cor, chapeu ("chef"/"bone"), chapeu_cor, manga_curta, pantufa, sobrancelha}
  - frutas: morango, abacaxi, laranja, limao, maca, pera, melancia, uva, coco, pessego
- cenas: lista de {texto, fala (id do personagem que fala; sem fala = narrador), cenario, cam, atores, props, efeitos, selo, selo_cor, tremer, pausa}
  - cenarios: cozinha, sala, loja, fachada, escritorio, quarto (noite), piscina, rua
  - cam: geral, aberta, dupla, baixo, alto, medio:ID, close:ID
  - atores: {id, x, z, vira (rotação, + olha p/ direita da tela), pose, expr, x_fim/anda_ini/anda_dur (andar), pulo, olhar, inclina}
    - x de -2 a 2 cabe na tela; z de -1 a 0.6
  - poses: parada, apontar, celular, chorar, comemorar, bracos_cruzados, segurar, acenar, misturar, surpresa, maos_cintura, pensar, oferecer, comer
  - expr: neutra, feliz, triste, chorando, brava, choque, convencida, determinada, rindo, envergonhada, apaixonada
  - props: {tipo, mao: "ID:dir"/"ID:esq", off:[x,y,z], rot:[x,y,z]} ou {tipo, x, y, z, escala, surge (segundo em que aparece)}
    - tipos: celular, bolo, bolo_feio, tigela, livro, sacola, trofeu, dinheiro, carta, marmita, microfone, presente
  - efeitos: {tipo, ator}: lagrimas, coracoes, brilhos, raiva, exclamacao, confete, zzz
  - selo: faixa de texto no topo (ex. "6 MESES DEPOIS", "1 MILHÃO DE VIEWS")

## Conferir cenas quebradas
Se o sistema matar o chrome por falta de memória no meio do render, algumas cenas saem pretas ou brancas/borradas mesmo com "ok" no log. Antes de publicar, meça o brilho de cada cena (ffmpeg -vf fps=2,scale=60:-1 -f rawvideo -pix_fmt gray) e apague/regere as cN.mp4 com quadros muito escuros (<60) ou estourados no branco.
