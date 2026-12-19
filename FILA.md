# Fila de postagens - Virou o Jogo

Link público de cada vídeo: https://raw.githubusercontent.com/Levizokka/kartema12345-viroujogo-videos/videos/videos/ARQUIVO.mp4

## Postados
- 2026-12-18 virou_o_jogo_marmita.mp4 (2D, demitida/marmita) | IG 17918655741565315 | FB 1784576522608163 | YT FGSziPMS1GM | TT 7720900297349975302 (19/12 ~03:36)
- 2026-12-19 07:53 virou_o_jogo_morango_sogra.mp4 (3D frutas, sogra/bolo, 33 s) | IG 17922736143550865 | FB 1465540023315570_122102507565585538 (vídeo 1180700684436404) | YT aPZy2UW925A | TT 7720966478987660564 (Buffer 6b26621ea35e6e409dbad6ae)

## O que o público gosta
Atualizado 19/12 07:55 (pouco dado, só 1 vídeo com >24 h; não tirar conclusão forte ainda)
| # | Vídeo | YT views | IG views/alcance | FB views | TT views | Curtidas (YT/IG/TT) |
|---|---|---|---|---|---|---|
| 1 | marmita (2D, demitida que vira dona de marmitaria) | 959 | 189 / 149 | 233 | 4 | 12 / 4 / 1 |
| 2 | morango_sogra (3D) | recém-postado | - | - | - | - |
- Retenção: IG tempo médio 27,7 s no marmita; FB 14 views completas de 208 (~7%) -> gancho segura no início mas perde no meio.
- YouTube Shorts é de longe a rede que mais entrega (959 views em <1 dia). TikTok quase nada (4 views): conta nova, precisa de vídeos >1 min e constância.
- Comentários e compartilhamentos = 0 em tudo: reforçar pergunta polêmica no final ("você daria...?") e CTA de comentar.
- Ainda sem dados de temas/frutas 3D.
- REGRA: todo vídeo novo com 61 s ou mais (TikTok Creator Rewards só conta >1 min; morango_sogra de 33 s não conta).

## Horários
Views nas primeiras 24 h, por horário de postagem (BRT):
| Data/hora | Vídeo | YT | IG | FB | TT |
|---|---|---|---|---|---|
| 18/12 (hora não registrada) | marmita | 959 | 189 | 233 | 4 (postado 19/12 ~03:36) |
| 19/12 07:53 | morango_sogra | ? | ? | ? | ? |

## Próximos (em ordem)
1. virou_o_jogo_uva_garconete.mp4 (3D frutas, 66 s)
   - Título YT: Ele terminou com ela no aniversário porque ela era "só garçonete"... 😱🍇 #shorts
   - Duração: 66 s
   - Legenda: Ele largou ela no dia do aniversário e nem abriu o presente 😢 Um ano depois, ele entrou no café dela pedindo emprego... e descobriu o que tinha na caixa 🍇☕ Você dava a vaga pra ele? 👇 Segue pra mais novelinhas 🍓 #novelinha #novelinhadefrutas #frutasfalantes #historias #virouojogo #ex #superação
2. virou_o_jogo_heranca_horta.mp4 (3D frutas, 71 s)
   - Título YT: O vovô deu a mansão pros netos e só uma horta velha pro Laranja... 😱🍊 #shorts
   - Duração: 71 s
   - Legenda: Os irmãos riram: "ele herdou mato!" 😂 Mas a carta do vovô escondia um segredo... e o final ninguém esperava 🍊👴 Você dividia a herança com os irmãos? 👇 Segue pra mais novelinhas 🍓 #novelinha #novelinhadefrutas #frutasfalantes #historias #virouojogo #heranca #familia

## Reserva (2D antigo - postar só se não houver vídeo 3D pronto)
1. virou_o_jogo_videogame.mp4
   - Título YT: A mãe jogou o videogame no lixo... hoje ele paga a conta de luz 🎮 #shorts
   - Legenda: "Isso não vai te levar a lugar nenhum" 🎮 Ele tirou o videogame do lixo e provou o contrário 😂 Marca alguém que já ouviu isso! #gamer #superação #historias #youtuber #virouojogo
2. virou_o_jogo_autoescola.mp4
   - Título YT: Reprovou 7 vezes na autoescola... adivinha quem é o aluno dele agora 🚗 #shorts
   - Legenda: 7 vezes REPROVADO 🚗 O examinador até fugiu do carro... mas olha o final 😂 Quantas vezes você reprovou? 👇 #autoescola #cnh #superação #historias #virouojogo
3. virou_o_jogo_vovo.mp4
   - Título YT: O neto riu da vovó de 70 anos... e perdeu a corrida 🏊‍♀️ #shorts
   - Legenda: "Vó, você vai afundar igual pedra!" 🪨 Aos 70 anos ela aprendeu a nadar... e o final 😂 Nunca é tarde! Marca sua avó 👵 #nuncaétarde #vovó #superação #historias #virouojogo
4. virou_o_jogo_faxineira.mp4
   - Título YT: A faxineira que lia escondido... hoje é a diretora 📚 #shorts
   - Legenda: Ela limpava o escritório à noite e lia escondida os livros esquecidos nas mesas 📚 Um dia, o diretor viu... 🥹 #superação #historias #motivação #estudos #virouojogo

## Gerador
ATUAL: gerador3d/ (estilo 3D de frutas, ver gerador3d/FORMATO.md). O gerador/ (2D) é o antigo, só usar se o 3D falhar.

## Gerador 2D antigo
Pasta gerador/ (cairocffi + ffmpeg + kokoro-onnx, voz pf_dora, lang pt-br).
Modelos: https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx e voices-v1.0.bin, salvos como /home/claude/tts/kokoro.onnx e /home/claude/tts/voices.bin.
Histórias ficam no dicionário STORIES do video.py. Rodar: python3 video.py all NOME (saída em out/).
