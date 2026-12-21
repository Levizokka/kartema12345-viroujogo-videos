# Gerador 3D (estilo novelinha de frutas)

> REGRA MÁXIMA 21/12 (Levi): só ideias NOVAS. Leia primeiro o topo do FILA.md e as seções "TEMAS QUE MAIS DÃO VIEWS NA INTERNET", "ANÁLISE TIKTOK 21/12" e "DIREÇÃO DO LEVI 21/12". Proibido sogra x nora, Dona Pêssego/Limão, cunhada e Natal. Curtos 62-70 s. As regras abaixo continuam valendo para capa, variedade e técnica, mas onde falarem de tema (sogra, rodízio antigo) vale a REGRA MÁXIMA.

## REGRAS DE VARIEDADE E CAPA (20/12/2026, OBRIGATÓRIAS)
Bronca do Levi em 20/12: "você tá colocando praticamente o mesmo vídeo... a foto do vídeo é literalmente a mesma antes de abrir... seja profissional". Os 4 vídeos de 20/12 abriram com o MESMO quadro (close da Dona Pêssego brava, fundo rosa, título apagado), e o 1º quadro é a capa no TikTok, no Facebook e no Instagram. Nunca mais repetir isso.

1. CAPA PRÓPRIA EM TODO VÍDEO. Ponha no json: "capa": {"cena": N, "t": 0.6, "texto": "3 A 6 PALAVRAS", "tag": "ETIQUETA CURTA", "zoom": 1.0}.
   - cena = o momento mais forte (a revelação/flagra/choque), NUNCA a cena 0. Prefira um rosto com SURPRESA/CHOQUE ou RAIVA bem visível, ou 2 personagens em confronto (dados da Adobe sobre capas do TikTok: texto na capa +19,5% de engajamento, 5-10 palavras, texto no centro-baixo; surpresa = mais views, raiva = mais engajamento, tristeza = pior).
   - texto = curiosidade sem entregar o final ("O MOTORISTA ERA O DONO DO SALÃO", "O BEBÊ NÃO ERA DELE?", "ELA ACHOU A CARTA ESCONDIDA"). Diferente do titulo_topo.
   - O render.py gera out/NOME_capa.jpg e põe a capa nos 3 primeiros quadros do mp4 (0,1 s). Copie os DOIS para videos/: virou_o_jogo_NOME.mp4 e virou_o_jogo_NOME_capa.jpg (e o .mp4.capa). Olhe a capa com Read antes de pôr na fila.
   - Para um mp4 pronto sem capa: python3 capa.py videos/virou_o_jogo_NOME.mp4 SEGUNDO "TEXTO" --tag "ETIQUETA" (veja o --help no topo do arquivo; --sem-video só gera o jpg).
   - Compare com as capas dos 3 últimos vídeos (videos/*_capa.jpg): personagem, cenário e cor de fundo têm que ser DIFERENTES.
2. ABERTURA DIFERENTE A CADA VÍDEO. A cena 0 não pode repetir o mesmo personagem + cenário + câmera de nenhum dos 3 vídeos anteriores (olhe o json deles). Alterne o tipo de abertura:
   a) FLAGRA: 2 personagens em "dupla" ou "medio", alguém pego no ato (celular na mão, carta, presente escondido);
   b) FLASH-FORWARD: começa no clímax (ex.: o casamento parado, a família em choque) com selo "3 DIAS DEPOIS..." e depois volta ("Mas tudo começou quando...");
   c) OBJETO MISTERIOSO: close num prop (carta, celular com mensagem, exame de DNA, presente) com a fala de choque por cima;
   d) GRITO DE CONFLITO em close (o que já usamos): no máximo 1 a cada 3 vídeos, e nunca com o mesmo personagem do vídeo anterior.
   Gancho entregue em até 2-2,5 s. Nada de narração calma na abertura.
3. CENÁRIO E CORES: varie o cenário da abertura (rua, loja, fachada, piscina, escritório, quarto à noite, cozinha, sala) e mude parede/céu em "cenarios" ({"sala": {"parede": "#cor"}}): nada de parede rosa padrão em dois vídeos seguidos.
4. TEMAS EM RODÍZIO (pesquisa 20/12 sobre a trend "novela das frutas"/Moranguete: o que viraliza é traição, segredo de paternidade/DNA, gravidez inesperada, casamento, dívida/dinheiro, vingança, briga de família, sempre com cliffhanger e "Parte 2"). Regra: no máximo 2 vídeos de sogra seguidos; a cada 5 vídeos, pelo menos 1 de traição/flagra de casal, 1 de segredo de família (DNA, herança, irmã escondida) e 1 de trabalho/dinheiro/vizinha. Protagonista de fruta diferente a cada vídeo. Sem conteúdo sexual, sem violência, nada sobre peso ou corpo.
5. HISTÓRIAS EM PARTES (o motor da trend): cerca de 2 em cada 5 vídeos são "PARTE 1" que termina no ápice da tensão, SEM resolver, com selo "PARTE 1" e fim_texto "SEGUE PRA PARTE 2!". A PARTE 2 tem que entrar na fila logo em seguida (mesma execução, ou json pronto para a próxima produção) e abre com "Na parte 1..." em 1 cena curta. Título YT com "(Parte 1)" / "(Parte 2)".
6. RITMO: corte a cada 2-4 s; informação nova a cada 5-7 s; primeira revelação até os 15 s. Falas de até ~10 palavras.
7. Duração: continua MAIS DE 1 MINUTO (regra abaixo), mas sem enrolar: se precisar de tempo, acrescente uma virada, não falas repetidas.

REGRA TIKTOK 21/12: alvo 62-70 s (nunca passar de 70 s nos curtos), 1ª fala = a frase mais chocante, cena 0 e revelações com "punch": true (zoom rápido da câmera, automático na cena 0 e em tremer). Ver FILA.md "ANÁLISE TIKTOK 21/12".

REGRA DE MONETIZAÇÃO: todo vídeo precisa ter MAIS DE 1 MINUTO (alvo 62-70 s), porque o TikTok só paga vídeos com mais de 1 minuto. Use 13-17 cenas. Depois de gerar, confira a duração com ffprobe; se ficar abaixo de 62 s, acrescente cenas ou falas e gere de novo (as cenas prontas são reaproveitadas). No YouTube continua sendo Shorts (limite de 3 min).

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
    - tipos: celular, bolo, bolo_feio, tigela, livro, sacola, trofeu, dinheiro, carta, marmita, microfone, presente, vassoura
  - efeitos: {tipo, ator}: lagrimas, coracoes, brilhos, raiva, exclamacao, confete, zzz
  - selo: faixa de texto no topo (ex. "6 MESES DEPOIS", "1 MILHÃO DE VIEWS")

## Conferir cenas quebradas
Se o sistema matar o chrome por falta de memória no meio do render, algumas cenas saem pretas ou brancas/borradas mesmo com "ok" no log. Antes de publicar, meça o brilho de cada cena (ffmpeg -vf fps=2,scale=60:-1 -f rawvideo -pix_fmt gray) e apague/regere as cN.mp4 com quadros muito escuros (<60) ou estourados no branco.
ATENÇÃO (21/12, longo_mansao_ep1): num render longo o Chrome/WebGL degrada depois de ~15-20 cenas na mesma sessão: a imagem vai ficando cinza e depois um círculo branco com legendas "fantasmas" sobrepostas (o brilho médio NÃO acusa, fica ~160). Por isso o render.py agora reabre o navegador a cada 10 cenas (RESTART=10, mude por variável de ambiente). Mesmo assim, confira a fração de pixels brancos (>245) no meio de cada cN.mp4: acima de 0,3 é cena quebrada.
