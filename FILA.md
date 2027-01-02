# Fila de postagens - Virou o Jogo

> **NOVO (Levi, 21/12 22h): 2 Reels por dia, às 12:50 e 19:50 (Brasília). VÍDEO LONGO CANCELADO.** Uma única tarefa ("Virou o Jogo - 2 Reels por dia (cria e posta)") posta o 1º de "Próximos" e depois cria o próximo vídeo. As antigas tarefas de postagem (5/dia) e dos longos foram apagadas. YouTube: 12:50 pelo Buffer, 19:50 pela Windsor. Relatório diário na execução das 12:50.

> **NOVO (Levi, 24/12 tarde): "analise conteúdos lá de fora que bombaram, e seja o primeiro a postar aqui".** Ver seção "TENDÊNCIAS DE FORA" (antes de TEMAS): a cada ~3 vídeos, 1 traz primeiro para o Brasil uma tendência de fora; atualizar a pesquisa com WebSearch antes de criar.

> **REGRA MÁXIMA (Levi, 21/12 madrugada): "Aplique tudo para os próximos vídeos, não use a mesma ideia antiga, somente as novas."**
> A partir de 21/12, TODO vídeo novo (curto e longo) segue SÓ estas seções: "TEMAS QUE MAIS DÃO VIEWS NA INTERNET", "ANÁLISE TIKTOK 21/12", "DIREÇÃO DO LEVI 21/12 PARA OS CURTOS" e "Longos - DIREÇÃO DO LEVI 21/12".
> PROIBIDO a partir de agora: sogra x nora, Dona Pêssego/Limão, cunhada, presente de Natal, sabotagem de comida, e continuar a série longa "A Sogra Pêssego" (ENCERRADA). As regras antigas ("~70% sogra", "cena 1 = grito em close", alvo 65-80 s etc.) NÃO valem mais; servem só como histórico de métricas.
> Cada vídeo novo: enredo copiado de um tema viral (traição, troca de par, reality na mansão com votação, bilionário secreto, vingança da traída, segredo de família, fofoqueira vilã), elenco e cenário novos, 62-70 s, punch de câmera no gancho, feito para comentar (SIM/NÃO, escolhe o final 1 ou 2, Parte 2).

Link público de cada vídeo: https://raw.githubusercontent.com/Levizokka/kartema12345-viroujogo-videos/videos/videos/ARQUIVO.mp4

## LIMPEZA (pedido do Levi 21/12: "os vídeos com menos de 100 views você apaga"; escolheu "48 h, sem TikTok")
Em toda execução da postagem, depois de postar e coletar métricas:
- Para cada vídeo (curto ou longo) com 48 h ou mais no ar, veja as views em cada rede. Se tiver MENOS DE 100 views naquela rede, apague só naquela rede:
  - Instagram: Windsor instagram_delete_media (account 17841449179051857, media id).
  - Facebook: Windsor facebook_organic_delete_post (account 1465540023315570, post id). Como a Windsor dá post_video_views 0 no FB, use o ALCANCE como views.
  - YouTube: Zapier execute_zapier_write_action(YouTubeV4CLIAPI, _zap_raw_request, tool_name youtube_make_api_mutating_request, method DELETE, url https://www.googleapis.com/youtube/v3/videos?id=ID).
  - TikTok: NÃO apagar (conta nova; não há ferramenta). Só listar no relatório.
- Antes de apagar no YouTube, confira status com part=status: se publicStatsViewable=false (caso do Make), corrija e espere mais 24 h em vez de apagar.
- Se a métrica de uma rede falhar ou vier vazia, NÃO apague (sem dado = não apaga).
- Na linha do vídeo em "Postados", acrescente "APAGADO <rede> <data> (<views> views)". Liste no relatório das 7:50 o que foi apagado.
- Checagem 26/12 12:55: com 48 h+: fofoca_foto (48 h) YT 311, IG 651, FB 348; troca_par YT 338, IG 135, FB 215; demais ≥100 em YT/IG/FB → nada apagado. bebe_cha faz 48 h em 26/12 19:54 (YT 1294, IG 773, FB 243).
- Checagem 25/12 19:55: com 48 h+: troca_par (48 h) YT 325, IG 130, FB 215; outra_era_eu, vinganca_altar e antigos ≥100 → nada apagado. fofoca_foto faz 48 h em 26/12 12:56 (YT 278, IG 650, FB 348).
- Checagem 25/12 12:55: com 48 h+: outra_era_eu (48 h) YT 1308, IG 435, FB 191; vinganca_altar, reality_noiva_p2 e antigos ≥100 → nada apagado. troca_par (41 h: YT 310, IG 130, FB 215) e fofoca_foto/bebe_cha ainda sem 48 h.
- Checagem 24/12 19:55: com 48 h+: vinganca_altar (48 h) YT 846, IG 128, FB 203; reality_noiva_p2 (55 h) YT 243, IG 133, FB 204; traicao_dentista(+p2) e antigos ≥100 → nada apagado. troca_par faz 48 h em 25/12 19:54 (YT 262, IG 130, FB 214).
- Checagem 24/12 12:58: com 48 h+: reality_noiva_p2 (48 h) YT 240, IG 133, FB 204; traicao_dentista(+p2), reality_noiva IG/FB/TT, antigos: todos ≥100 → nada apagado. vinganca_altar faz 48 h às 19:53 (YT 802, IG 128, FB 203: acima de 100).
- Checagem 23/12 19:59: reality_noiva YT D2M4Zvdzi_0 (2 views, 48 h, público/stats visíveis) → APAGADO YT (a descrição da P2 irzBf7G6OlE ainda aponta para ela; P1 segue no IG/FB/TT). Demais com 48 h+: IG 127-1368, FB alcance 188-227, YT 1170+ → nada mais a apagar. IG do LONGO (3 views) segue: só pelo app.
- Checagem 22/12 19:58: YT conferido na API (públicos, stats visíveis) → APAGADO YT: sogra_madrugada iiBQqNv5AIQ (4 views, 74 h), sogra_colar 144wBr8P88w (1 view, 48 h), LONGO sogra_ep1 65Rdu1O3cHU (0 views, 52 h). IG do LONGO 18122579159080169 (3 views) NÃO deu para apagar: a Windsor só apaga mídia de conta ligada pelo Facebook Login e o IG está ligado pelo Instagram Login → Levi apaga no app (ou reconectar o IG na Windsor via Facebook). reality_noiva YT D2M4Zvdzi_0 (2 views) faz 48 h às 19:58 de 23/12: julgar amanhã 19:50. Demais acima de 100 em todas as redes.
- Checagem 22/12 12:57: sogra_gerente YT Mh25KVw_BD8 (4 views, 64 h, status público/stats visíveis) → APAGADO YT. Demais vídeos com 48 h+ acima de 100 em todas as redes. Ainda sem 48 h e abaixo de 100: LONGO sogra_ep1 (YT 0, IG 3; 48 h às 16:14 de hoje), sogra_madrugada YT 6 (48 h às 17:52), sogra_colar YT 1 (48 h às 19:56) → julgar na execução das 19:50.
- Checagem 21/12 17:55: heranca (48 h às 17:51) YT 1253, IG ~212, FB alcance ~196 → nada apagado. sogra_gerente (YT 4) faz 48 h às 19:53 e chefe (YT 1170) às 22:52: julgar na postagem das 22:50 (19:50 ainda é cedo para o gerente).
- Checagem 21/12 12:55: marmita, morango (YT 1549) e uva (YT 1229, IG ~139, FB alcance ~195) já têm 48 h; todos acima de 100 → nada apagado. sogra_gerente (YT 4) chega a 48 h às 19:53 de hoje.
- Checagem 21/12 00:10: só o marmita (18/12) tinha 48 h; YT 1305, IG 220, FB alcance ~203 → nada a apagar. Primeiros a serem julgados: vídeos de 19/12 a partir de 21/12 07:53 (sogra_gerente está com 4 views no YT).

## COMENTÁRIOS (pedido do Levi 26/12: "responda os comentários feitos pelos seguidores, e entenda quando for sarcasmo")
Como ler: Windsor get_data instagram (comment_id, comment_parent_id, comment_text, comment_username), tiktok_organic (comment_id, comment_video_id, comment_text), youtube (comment_id, comment_video_id, comment_text, comment_author; ou Zapier commentThreads allThreadsRelatedToChannelId=UCbjsHzPMf7TzGG-V5xelsiA), facebook_organic (comment_id, comment_text). Responder: instagram_reply_to_comment, tiktok_organic_reply_to_comment (account _000UZN5Lq8h_xnIv5jLHyB34EL2BVbMc1UM), youtube_reply_to_comment (account 226030). FACEBOOK NÃO DÁ: Windsor sem permissão pages_manage_engagement (erro #200) → Levi responde no app.
Tom: curto, divertido, no clima da novelinha, puxando o voto (1/2, SIM/NÃO) ou a Parte 2. Sarcasmo/ironia/zoeira: responder na mesma brincadeira, sem levar a sério nem se defender; crítica de verdade: agradecer curto; ofensa/spam: não responder.
Respondidos 26/12: IG batata_zoiudinhaa ("As duas ficam juntass", zoeira → brincadeira + Parte 2) e olivia_dmarcelino23 ("A maçaaaa" = voto 1); TT samntaizadorastrp ("não" = voto NÃO); YT "Oi. FRUTA" (ironia seca → "Oi, humano 🍇👋" + pergunta) e reddit.entre2destinos (sogra_pudim). Já respondido antes: IG cf_milishi. Sem texto: YT aPZy2UW925A (comentário vazio). FB: 1 comentário no reality_noiva (122105354547585538_2357875381661441) NÃO respondido (sem permissão).

## PARTE 1 / PARTE 2 (reclamação do Levi 21/12 18h: "postou parte 2 sendo que nem existe parte 1")
A Parte 1 existia (12:53), mas quem via a Parte 2 no feed não tinha como achar a Parte 1, e a legenda da P2 ainda dizia "Segue pra parte 2". Corrigido 21/12 18:10: descrição do YT da P2 com link da P1 e da P1 com link da P2; comentário no IG nas duas; texto do FB da P2 editado. TikTok não dá para editar.
REGRAS (produção e postagem):
- PRODUÇÃO: toda Parte 2 abre com RESUMO da Parte 1 em 4-6 s ("Na parte 1: ele namorava as duas e marcou jantar com elas...") e precisa fazer sentido sozinha. Legenda e legenda TikTok da P2 dizem "PARTE 2 👉 a Parte 1 está no perfil", NUNCA "Segue pra parte 2". Título com "(Parte 2)".
- POSTAGEM: antes de postar uma Parte 2, confirme nos Postados que a Parte 1 saiu em cada rede (só poste a P2 onde a P1 existir). Ao postar: YouTube com "▶️ PARTE 1: https://www.youtube.com/shorts/ID_P1" na 1ª linha da descrição e depois edite a descrição da P1 com o link da P2 (Windsor youtube_update_video_details, account 226030); Instagram: comentário na P2 com o link da P1 e na P1 com o link da P2 (instagram_create_comment); Facebook: 1ª linha "PARTE 2 — a Parte 1 é o Reel anterior na página"; TikTok: legenda "Parte 2 👉 Parte 1 no perfil".
- Parte 2 deve sair no máximo ~1 dia depois da Parte 1 (ideal: na postagem seguinte), para o público ainda lembrar.

## Postados
- 2026-12-18 virou_o_jogo_marmita.mp4 (2D, demitida/marmita) | IG 17918655741565315 | FB 1784576522608163 | YT FGSziPMS1GM | TT 7720900297349975302 (19/12 ~03:36)
- 2026-12-19 07:53 virou_o_jogo_morango_sogra.mp4 (3D frutas, sogra/bolo, 33 s) | IG 17922736143550865 | FB 1465540023315570_122102507565585538 (vídeo 1180700684436404) | YT aPZy2UW925A | TT 7720966478987660564 (Buffer 6b26621ea35e6e409dbad6ae)
- 2026-12-19 12:52 virou_o_jogo_uva_garconete.mp4 (3D frutas, ex/garçonete/café, 66 s) | IG 17956314273349777 | FB 1465540023315570_122102751303585538 (vídeo 29487748954252324) | YT h46sIe35ZzM via Buffer 19/12 14:34 (post 6b26c017ba690c34a1ea7b74; atrasado pelo limite do Windsor) | TT 7721043698183638290 (Buffer 6b26a8577e60991f2d5e0703)
- 2026-12-19 17:51 virou_o_jogo_heranca_horta.mp4 (3D frutas, herança/horta, 71 s) | IG 18102511616669021 | FB 1465540023315570_122103024411585538 (vídeo 1899218514541047) | TT 7721120791886187828 (Buffer 6b26ee7ccdca2b4c2a3a2b9f) | YT 25xa1EE6hYY via Metricool 19/12 20:47 (https://www.youtube.com/shorts/25xa1EE6hYY)
- 2026-12-19 19:53 virou_o_jogo_sogra_gerente.mp4 (3D frutas, sogra/nora/banco, 71 s) | APAGADO YT 22/12 (4 views) | IG 17924478447536944 | FB 1465540023315570_122103104403585538 (vídeo 2761568164262924) | TT 7721152107570547988 (Buffer 6b270af58853afb10bf090a9, sent 19:55) | YT Mh25KVw_BD8 via Metricool 19/12 20:55 
- 2026-12-19 22:52 virou_o_jogo_chefe_estagiario.mp4 (3D frutas, chefe/estagiário/dono disfarçado, 82 s) | IG 18070755506626021 | FB 1465540023315570_122103206979585538 (vídeo 2573272853148874) | TT 7721198441338113298 (Buffer 6b273519ba690c34a1126688) | YT wfFtH3npiU0 via Zapier 19/12 22:53 (https://www.youtube.com/shorts/wfFtH3npiU0)
- 2026-12-20 07:52 virou_o_jogo_natal_presente.mp4 (3D frutas, Natal/cunhada/presente repassado, 82 s) | IG 18157624066557670 | FB 1465540023315570_122103612057585538 (vídeo 2257851071476675) | TT 7721337587012521268 (Buffer 6b27b3a1425e7504c49b8b77, sent 07:55) | YT ixN--o-yPYs via Windsor 07:54 (https://www.youtube.com/shorts/ixN--o-yPYs)
- 2026-12-20 12:52 virou_o_jogo_sogra_pudim.mp4 (3D frutas, sogra Pêssego x nora Limão, sabotagem/pudim, 88 s) | IG 18166929496436058 | FB 1465540023315570_122103918915585538 (vídeo 2285109672035636) | TT 7721414936353574151 (Buffer 6b27f9fa544619e1601bf09c, sent 12:55) | YT llSSucDWZKQ via Metricool 12:56 (https://www.youtube.com/shorts/llSSucDWZKQ)
- 2026-12-20 17:52 virou_o_jogo_sogra_madrugada.mp4 (3D frutas, sogra Pêssego x nora Limão, segue a nora de madrugada/padaria, 87 s) | APAGADO YT 22/12 (4 views) | IG 18139234040506043 | FB 1465540023315570_122104195389585538 (vídeo 1831720221452619) | TT 7721492011001466132 (Buffer 6b28401c1ade8fa540c1e15c, sent 17:54) | YT iiBQqNv5AIQ via Buffer 17:52 (https://www.youtube.com/shorts/iiBQqNv5AIQ)
- 2026-12-20 19:53 virou_o_jogo_sogra_colar.mp4 (3D frutas, sogra Pêssego x nora Limão, colar sumido/câmera/Uva culpada, 83 s) | APAGADO YT 22/12 (1 view) | IG 17961034974288566 | FB 1465540023315570_122104277907585538 (vídeo 1210164281539770) | TT 7721523286949088533 (Buffer 6b285c92f2c012c1b788e6bb, sent 19:55) | YT 144wBr8P88w via Make 19:56 (https://www.youtube.com/shorts/144wBr8P88w; 1º envio real do Make, cópia _leve 15 MB; o Make subiu com embeddable=false e publicStatsViewable=false: corrigido 22:58 via Zapier PUT videos?part=status)
- 2026-12-20 22:52 virou_o_jogo_sogra_casamento.mp4 (3D frutas, sogra Dona Laranja x noiva Morango, motorista dono do salão, 84 s, COM capa própria) | IG 18395293075230289 (cover_url capa) | FB 1465540023315570_122104377843585538 (vídeo 2350775632371394) | TT 7721569460473171221 (Buffer 6b28868b544619e160522ba5, sent 22:54, thumbnailOffset 0) | YT dwK8f6SysVo via Metricool 22:56 (https://www.youtube.com/shorts/dwK8f6SysVo)
- 2026-12-21 12:53 virou_o_jogo_traicao_dentista.mp4 (3D frutas, enredo 1 traição, PARTE 1 'escolhe o final 1 ou 2', punch, 63,7 s, COM capa própria) | IG 18000109959099321 (cover_url capa) | FB 1465540023315570_122105011005585538 (vídeo 1146532874854100) | TT 7721785975881403669 (Buffer 6b294b6dbf68bf060f616061, sent 12:54, thumbnailOffset 0) | YT M1V0-7XDxxo via Windsor 12:53 (https://www.youtube.com/shorts/M1V0-7XDxxo) | DUPLICADO no IG e FB: a execução das 7:50 também postou (IG 18115841885624038, FB 1465540023315570_122104770411585538, 07:52) e foi cortada pelo limite de uso antes de anotar. Levi pediu 21/12 para NÃO apagar as cópias. Desde 21/12 17:47 as tarefas de postagem fazem conferência ANTI-DUPLICATA antes de postar.
- 2026-12-21 17:52 virou_o_jogo_traicao_dentista_p2.mp4 (3D frutas, enredo 1 traição/mesmo jantar, PARTE 2 final 2, flash-forward, 64,7 s, COM capa própria) | IG 18149624428590039 (cover_url capa) | FB 1465540023315570_122105268267585538 (vídeo 1724142665985978) | TT Buffer 6b2991b11730e5eff85aa90a (sent 17:54, thumbnailOffset 0; id TikTok a confirmar pela Windsor) | YT c6-rDnPqZn4 via Buffer 17:53 (https://www.youtube.com/shorts/c6-rDnPqZn4). Anti-duplicata conferida antes (nada saído). 18:10: ligada à P1 (YT descrições, IG comentários, FB texto).
- 2026-12-21 19:53 virou_o_jogo_reality_noiva.mp4 (3D frutas, enredo 3 reality na mansão + 1 noiva escondida, PARTE 1 votação 1/2, 66,0 s, COM capa própria) | IG 18033042917922282 (cover_url capa) | FB 1465540023315570_122105354547585538 (vídeo 1860877455123255) | TT 7721894465375390997 (Buffer 6b29ae1e0c4260396de09083, sent 19:56, thumbnailOffset 0) | YT D2M4Zvdzi_0 via Metricool 19:58 (https://www.youtube.com/shorts/D2M4Zvdzi_0). Anti-duplicata conferida antes (nada saído). | APAGADO YT 23/12 19:59 (2 views em 48 h; status público/stats visíveis conferido antes)

- 2026-12-22 12:54 virou_o_jogo_reality_noiva_p2.mp4 (3D frutas, enredo 3 reality + 4/5, PARTE 2 final 1, flash-forward + objeto (anel), SIM/NÃO, 67,1 s, COM capa própria) | motivo: Parte 2 cuja P1 saiu ontem 19:53 (regra: P2 primeiro, até ~1 dia) | IG 18109314521659700 (cover_url capa) | FB 1465540023315570_122106103989585538 (vídeo 3347987648743926) | TT Buffer 6b2a9d48c93c0e90e2725727 (shareNow 12:54, thumbnailOffset 0) | YT irzBf7G6OlE via Windsor 12:56 (Buffer deu limite diário; https://www.youtube.com/shorts/irzBf7G6OlE). Anti-duplicata conferida antes (nada saído). Ligada à P1: descrição do YT da P1 editada com link da P2; comentários IG nas duas; FB 1ª linha "PARTE 2".
- 2026-12-22 19:53 virou_o_jogo_vinganca_altar.mp4 (3D frutas, enredo 5 vingança + 1 traição, FECHADO SIM/NÃO, flash-forward confronto, Laranja protagonista, 67,5 s, COM capa própria) | motivo: traição/triângulo = nº 1 do ranking 22/12 (fofoca_foto = enredo 7, sem dado); último postado foi reality (Uva/Abacaxi), então enredo e elenco diferentes | IG 18122113774802939 (cover_url capa) | FB 1465540023315570_122106505077585538 (vídeo 1482367346744768) | TT 7722265446363221269 (Buffer 6b2aff8626d3a0dbe54721a3, sent 19:54, thumbnailOffset 0) | YT oTO2imXgqFA via Buffer 19:54 (https://www.youtube.com/shorts/oTO2imXgqFA; Windsor já usado hoje). Anti-duplicata conferida antes (nada saído).
- 2026-12-23 12:54 virou_o_jogo_outra_era_eu.mp4 (3D frutas, enredo 9 "a outra era eu" (família traição), FECHADO 1/2 "quem é a vítima?", abertura flagra em dupla na loja de noivas, Melancia protagonista, 69,2 s, COM capa própria) | motivo: família traição = nº 1 do ranking 23/12 12:55 (traicao_dentista YT 1216/IG 1342+1325/4 coment.; vinganca_altar YT 625 em 17 h) e abertura FLAGRA é a que menos pula no IG (28%); último postado (vinganca, Laranja, enredo 5+1) tem enredo e elenco diferentes | IG 18133040584917242 (cover_url capa) | FB 1465540023315570_122107170051585538 (vídeo 1837747547461560) | TT Buffer 6b2beec0b0bc44edf8c38832 (shareNow 12:54, thumbnailOffset 0) | YT Axr-U-QOpUQ via Windsor 12:55 (https://www.youtube.com/shorts/Axr-U-QOpUQ). Anti-duplicata conferida antes (Windsor + Buffer: nada saído).
- 2026-12-23 19:54 virou_o_jogo_troca_par.mp4 (3D frutas, enredo 2 TROCA DE PAR + triângulo, FECHADO 1/2 com nomes, abertura FLAGRA/confronto na piscina, Maçã protagonista, 67,8 s, COM capa própria) | motivo: família traição/triângulo segue nº 1 (outra_era_eu YT 1019 em 7 h = recorde, IG 252 em 7 h com 37% pulando, TT 12,5 s = melhor tempo médio) e o troca_par é triângulo + abertura FLAGRA + final 1/2 com nomes (tudo do topo do ranking); fofoca_foto (enredo 7, abertura objeto, SIM/NÃO) fica para depois; elenco diferente do último (Melancia/Pera/Limão) | IG 18036428582858583 (cover_url capa) | FB 1465540023315570_122107282995585538 (vídeo 1469352768614265) | TT Buffer 6b2c512b2880381f191c02ab (shareNow 19:54, thumbnailOffset 0) | YT via Buffer 19:54 (post 6b2c5135a67e7d5caa569e13; https://www.youtube.com/shorts/vx6eopoq-S4). Anti-duplicata conferida antes (Windsor + Buffer: nada saído).
- 2026-12-24 12:53 virou_o_jogo_fofoca_foto.mp4 (3D frutas, enredo 7 FOFOQUEIRA VILÃ + virada 'a fofoqueira era a ex', FECHADO SIM/NÃO, abertura OBJETO MISTERIOSO (Pera com celular na rua), Morango protagonista, 63,9 s, COM capa própria) | motivo: o 1º da fila pelo ranking seria o tres_namorados (enredo 9 = nº 1), mas ele tem o MESMO par Coco x Abacaxi do último postado (troca_par) e a capa com Abacaxi logo depois de uma capa de Abacaxi (regra do Levi: nada de vídeo/capa parecida); troca_par travou no YT (230 em 17 h). fofoca_foto tem elenco, capa (Morango, parede lilás) e enredo diferentes e testa o enredo 7; tres_namorados vai às 19:50 | IG 17993348246882203 (cover_url capa) | FB 1465540023315570_122107583565585538 (vídeo 1182815311237392) | TT Buffer 6b2d40bd780f48bf2a69d85d (shareNow 12:56, thumbnailOffset 0) | YT a6BtCXHzpMI via Windsor 12:57 (https://www.youtube.com/shorts/a6BtCXHzpMI). Anti-duplicata conferida antes (Windsor + Buffer: nada saído).
- 2026-12-24 19:54 virou_o_jogo_bebe_cha.mp4 (3D frutas, enredo 8 bebê "de quem é?" + 6 segredo de família, FECHADO 1/2 "quem errou mais?", abertura FLAGRA em dupla no chá revelação, Uva protagonista, 68,0 s, COM capa própria) | motivo: o tres_namorados (enredo 9 = nº 1) repete Coco e Pera do último vídeo (fofoca_foto), e os 2 vídeos que tinham Coco repetido travaram no YT (troca_par 262, fofoca_foto 242 em 7 h); maternidade_coco tem Morango protagonista igual ao último. bebe_cha tem elenco 100% diferente do último (Uva/Melancia/Maçã/Limão), parede salmão nova, abertura flagra (topo do ranking) e testa o enredo 8 | IG 18164065036518981 (cover_url capa) | FB 1465540023315570_122107685571585538 (vídeo 1518116594721429) | TT Buffer 6b2da29d7d6a8c0c229d18dc (shareNow 19:54, thumbnailOffset 0) | YT unYuAxx9r1E via Buffer 19:54 (post 6b2da2a7855b5306311615bd; https://www.youtube.com/shorts/unYuAxx9r1E) | TT 7723007655912066325. Anti-duplicata conferida antes (Windsor + Buffer: nada saído).
- 2026-12-25 12:54 virou_o_jogo_tres_namorados.mp4 (3D frutas, enredo 9 invertido + 1, FECHADO 1/2 com nomes "quem devia perdoar?", abertura OBJETO (Coco com celular no quarto à noite), Coco protagonista HOMEM, 68,2 s, COM capa própria) | motivo: enredo 9 = nº 1 do ranking 25/12 12:55 (outra_era_eu YT 1308/IG 435/TT 290); elenco (Coco/Abacaxi/Laranja/Pera) sem nenhuma fruta do último postado (bebe_cha: Uva/Melancia/Maçã/Limão); maternidade_coco seria 2º bebê seguido e noivado_bolo repete Melancia/Limão | IG 17974780787962850 (cover_url capa) | FB 1465540023315570_122107925583585538 (vídeo 4534751803446198) | TT Buffer 6b2e91ce73b72b98a4baefc9 (shareNow 12:54, thumbnailOffset 0) | YT FYKo32CTvd4 via Windsor 12:55 (https://www.youtube.com/shorts/FYKo32CTvd4; Buffer só libera ~19:55). Anti-duplicata conferida antes (Windsor + Buffer: nada saído).
- 2026-12-25 19:53 virou_o_jogo_gemea_noivo.mp4 (3D frutas, tendência F5 irmãs + enredo 1 traição + 6 segredo de família, FECHADO 1/2 com nomes "quem errou mais?", abertura GRITO/CONFRONTO EM CLOSE, gêmeas Maçã + Limão, parede mostarda, 69,0 s, COM capa própria) | motivo: único da fila SEM nenhuma fruta do último postado (tres_namorados: Coco/Abacaxi/Laranja/Pera); noivado_bolo repete Abacaxi e maternidade_coco repete Coco/Laranja/Pera; traição + família = topo do ranking 25/12 19:55 (bebe_cha 1281 YT/755 IG em 24 h; outra_era_eu 1311) | IG 18093535667538835 (cover_url capa) | FB 1465540023315570_122108013801585538 (vídeo 1231370172899787) | TT Buffer 6b2ef3ee6a8dfd2bf7f6fb39 (shareNow 19:53, thumbnailOffset 0) | YT _cxTH29c5to via Buffer 19:53 (post 6b2ef3f93b7750b7eabcb2ff; https://www.youtube.com/shorts/_cxTH29c5to). Anti-duplicata conferida antes (Windsor + Buffer: nada saído).
- 2026-12-26 12:54 virou_o_jogo_testamento_p1.mp4 (3D frutas, enredo 6 SEGREDO DE FAMÍLIA puro (testamento + filha secreta), PARTE 1 'comenta 1 ou 2', abertura OBJETO (advogado lendo o testamento), Pera protagonista, 69,0 s, COM capa própria) | motivo: família/segredo é o componente dos 2 primeiros do ranking 26/12 12:55 (gemea_noivo F5+1+6: IG 1149 em 17 h = melhor IG desde 21/12; bebe_cha 8+6: YT 1294); elenco (Pera/Uva/Morango/Laranja) sem nenhuma fruta do último (gemea_noivo: Maçã gêmeas/Limão) e SEM Coco (tres_namorados com Coco travou de novo: YT 259, IG 122); maternidade_coco tem Coco no título/elenco e noivado_bolo tem Limão do último | IG 17981966868170337 (cover_url capa) | FB 1465540023315570_122108244825585538 (vídeo 1460159636106734) | TT Buffer 6b2fe3532b0a87107452d42d (shareNow 12:55, thumbnailOffset 0) | YT t8WuPZMD5kc via Windsor 12:54 (https://www.youtube.com/shorts/t8WuPZMD5kc; Buffer só libera ~19:54). Anti-duplicata conferida antes (Windsor + Buffer: nada saído). PARTE 2 (testamento_p2) feita nesta execução para 19:50.
- 2026-12-26 19:53 virou_o_jogo_testamento_p2.mp4 (3D frutas, enredo 6 SEGREDO DE FAMÍLIA, PARTE 2 do testamento_p1 (final 2 = expulsa os netos), FECHADO SIM/NÃO, abertura GANCHO 'Agora quem decide sou EU!' + resumo, Pera/Uva, 69,9 s, COM capa própria) | motivo: Parte 2 cuja P1 saiu hoje 12:54 nas 4 redes (regra: P2 primeiro) | IG 17976516177197364 (cover_url capa; comentários ligando P1↔P2) | FB 1465540023315570_122108337951585538 (vídeo 1222654596867137; 1ª linha PARTE 2) | TT 7723749809479372053 (Buffer 6b30459508ffecf39eaabc6c, sent 19:55, thumbnailOffset 0) | YT idPXcsc6t_M via Buffer 19:54 (https://www.youtube.com/shorts/idPXcsc6t_M; descrição com link da P1 e P1 t8WuPZMD5kc editada com link da P2). Anti-duplicata conferida antes (Windsor + Buffer: nada saído).
- 2026-12-27 12:52 virou_o_jogo_irma_falida.mp4 (3D frutas, tendência F3 queda pra pobreza + F5 irmãs + 1 traição, FECHADO 1/2 com nomes "quem errou mais?", abertura CONFRONTO EM DUPLA NA PORTA, Melancia protagonista, 67,8 s, COM capa própria) | motivo: família/irmãs + 2 personagens se enfrentando na 1ª cena = topo do ranking 27/12 12:55 (gemea_noivo F5: YT 1036/IG 1172; bebe_cha 1298; outra_era_eu 1311); PARTE 1/2 e abertura objeto (testamento) caíram de novo; elenco (Melancia/Laranja/Abacaxi/Coco figurante) sem nenhuma fruta do último (testamento_p2: Pera/Uva) | IG 18109806794391133 (cover_url capa) | FB 1465540023315570_122108562291585538 (vídeo 1201122649541119) | TT Buffer 6b3134990bfafb393b90af39 (shareNow 12:54, thumbnailOffset 0) | YT CDOtuzGKFZM via Windsor 12:55 (https://www.youtube.com/shorts/CDOtuzGKFZM; título encurtado p/ 100 caracteres; Buffer só libera ~19:54). Anti-duplicata conferida antes (Windsor + Buffer: nada saído).
- 2026-12-27 19:52 virou_o_jogo_mae_altar.mp4 (3D frutas, enredo 6 SEGREDO DE FAMÍLIA + noiva abandonada no altar (filme) + rival na porta, FECHADO 1/2 com nomes "quem errou mais?", abertura CONFRONTO EM DUPLA NA PORTA, Uva protagonista, 68,6 s, COM capa própria) | motivo: único da fila SEM nenhuma fruta do último postado (irma_falida: Melancia/Laranja/Abacaxi/Coco); maternidade_coco repete Laranja e tem Coco (Coco em destaque travou 4x), noivado_bolo repete Melancia/Abacaxi; abertura confronto em dupla + família = topo do ranking 27/12 | IG 18108231602531449 (cover_url capa) | FB 1465540023315570_122108669031585538 (vídeo 2140549409910468) | TT 7724120992716475656 (Buffer 6b31972b65381f754b68bc85, sent 19:55, thumbnailOffset 0) | YT rylAjwBYBIA via Buffer 19:54 (post 6b31973631208f43e1bbbfcf; https://www.youtube.com/shorts/rylAjwBYBIA). Anti-duplicata conferida antes (Windsor + Buffer: nada saído).
- 2026-12-28 12:54 virou_o_jogo_maternidade_coco.mp4 (3D frutas, tendência F1 bebê de outra fruta + enredo 8 bebê "de quem é?" + 6 segredo de família, FECHADO 1/2 com nomes "quem errou mais?", abertura FLAGRA/CONFRONTO em dupla na sala, Morango/Laranja, bebê Coco, 64,6 s, COM capa própria) | motivo: bebê + segredo de família = nº 2 do ranking 28/12 12:55 (bebe_cha YT 1298/IG 777) e abertura em dupla = topo (mae_altar YT 945 em 17 h, TT 11,5 s = melhor do canal); único da fila SEM nenhuma fruta do último postado (mae_altar: Uva/Maçã/Limão/Pêssego); princesa_trocada repete Maçã e Limão | IG 18023672246960889 (cover_url capa) | FB 1465540023315570_122108899881585538 (vídeo 1180890348277123) | TT Buffer 6b32865bb3ada3398669876b (shareNow 12:55, thumbnailOffset 0) | YT Ehm8ml62GBE via Windsor 12:55 (https://www.youtube.com/shorts/Ehm8ml62GBE). Anti-duplicata conferida antes (Windsor + Buffer: nada saído).
- 2026-12-28 19:54 virou_o_jogo_princesa_trocada.mp4 (IG 21 views em 48 h: APAGAR IG pelo app (Windsor recusou 30/12 19:57) | 3D frutas, tendência F4 REALEZA (1º teste) + 6 segredo de família (bebês trocadas) + 1 triângulo, FECHADO 1/2 com nomes "quem errou mais?", abertura FLAGRA/CONFRONTO em dupla na sala do trono, Maçã camareira protagonista, parede azul-real, 66,9 s, COM capa própria) | motivo: era a sugestão da fila e é o único SEM nenhuma fruta do último postado (maternidade_coco: Morango/Laranja/Coco/Pera); segredo de família = componente do topo do ranking 28/12 19:55 (maternidade_coco YT 614 + IG 377 em 7 h; bebe_cha 1298); duas_noivas repete Pera | IG 18095489375696171 (cover_url capa) | FB 1465540023315570_122109013503585538 (vídeo 4560963994219565) | TT Buffer 6b32e8b41d477da4c74c9e5c (shareNow 19:54, sent 19:55, thumbnailOffset 0) | YT HDJxa02yYqE via METRICOOL 19:59 (https://www.youtube.com/shorts/HDJxa02yYqE; Buffer deu limite (o upload da Windsor 12:55 entrou na janela do Buffer como post 'via network'), Zapier deu 429). Anti-duplicata conferida antes (Windsor + Buffer: nada saído).
- 2026-12-29 12:54 virou_o_jogo_duas_noivas.mp4 (3D frutas, enredo 10 MESMO DIA + 9 + 1 traição, FECHADO 1/2 com nomes "quem errou mais?", abertura CONFRONTO EM DUPLA (2 noivas na porta do salão), Pera protagonista, 68,7 s, COM capa própria) | motivo: era a sugestão da fila e é o único SEM nenhuma fruta do último postado (princesa_trocada: Maçã/Limão/Abacaxi/Melancia); gemeo_secreto repete Limão/Melancia e noivado_bolo repete Melancia/Limão/Abacaxi; noiva/casamento + confronto em dupla = topo do ranking 29/12 12:55 (mae_altar 1050, princesa 906 em 17 h) | IG 18130643042513575 (cover_url capa) | FB 1465540023315570_122109261963585538 (vídeo 1536610291663557) | TT Buffer 6b33d7d2f825697b224e4368 (shareNow 12:54, thumbnailOffset 0) | YT lSNascLI5Ns via Windsor 12:55 (https://www.youtube.com/shorts/lSNascLI5Ns). Anti-duplicata conferida antes (Windsor + Buffer: nada saído).
- 2026-12-29 19:54 virou_o_jogo_gemeo_secreto.mp4 (3D frutas, tendência F5 GÊMEOS + 6 segredo de família + 1 mentira do noivo, FECHADO 1/2 com nomes "quem errou mais?", abertura FLAGRA/CONFRONTO em dupla no restaurante, Limão protagonista, parede azul-petróleo, 64,4 s, COM capa própria) | motivo: era a sugestão da fila e é o único SEM nenhuma fruta do último postado (duas_noivas: Pera/Uva/Pêssego); plantao_secreto repete Pera/Uva e noivado_bolo repete Pêssego; gêmeas/segredo = nº 2 do ranking (gemea_noivo IG 1172/YT 1040) | IG 18368401627223271 (cover_url capa) | FB 1465540023315570_122109362463585538 (vídeo 1752419496475502) | TT Buffer 6b343a19131484acae361b1c (shareNow 19:54, thumbnailOffset 0) | YT N5ZZ6w1ymvc via ZAPIER 20:05 (https://www.youtube.com/shorts/N5ZZ6w1ymvc; Buffer recusou: 'YouTube automático não disponível no plano Free'; Metricool deu ERRO de cota do Google 'Video Uploads per day' (post 493088537)). Anti-duplicata conferida antes (Windsor + Buffer: nada saído).
- 2026-12-30 12:54 virou_o_jogo_plantao_secreto.mp4 (3D frutas, tendência F2 PARTO COMO GANCHO (1º teste) + enredo 8 bebê/maternidade + 7 fofoqueira vilã + 1 traição suspeita, FECHADO 1/2 com nomes "quem errou mais?", abertura GRITO em close da grávida, Maçã protagonista, parede azul-hospital, 65,6 s, COM capa própria) | motivo: bebê + segredo/maternidade = nº 1 do ranking 30/12 12:55 (maternidade_coco YT 1223 em 48 h, IG 611 / 27,1 s / 27% = melhor IG do canal) e é o único da fila sem nenhuma fruta do último postado (gemeo_secreto: Limão/Laranja/Morango/Melancia); bebe_porta repete Laranja/Morango; noivado_bolo repete Melancia/Limão | IG 18140054756511522 (cover_url capa) | FB 1465540023315570_122109669573585538 (vídeo 1236913705328327) | TT Buffer 6b35293f1ce30ac4b7f93146 (shareNow 12:54, thumbnailOffset 0) | YT PWn3_wI4uws via Windsor 12:55 (https://www.youtube.com/shorts/PWn3_wI4uws). Anti-duplicata conferida antes (Windsor + Buffer: nada saído).
- 2026-12-30 19:56 virou_o_jogo_noivado_bolo.mp4 (3D frutas, enredo 4 BILIONÁRIO SECRETO (1º teste) + 1 traição, FECHADO 1/2 com nomes "quem errou mais?", abertura FLAGRA COM OBJETO (entregador com o bolo diante da noiva), Pêssego protagonista HOMEM, parede vinho, 67,9 s, COM capa própria) | motivo: único da fila SEM nenhuma fruta do último postado (plantao_secreto: Maçã/Pera/Uva/Coco); bebe_porta (bebê = nº 1) repete Uva/Pera e seria 2º bebê seguido; bilhete_irma repete Maçã/Coco; plantao_secreto destravou no YT (941 em 7 h) e o enredo 4 nunca foi testado | IG 18258558790309391 (cover_url capa) | FB 1465540023315570_122109765309585538 (vídeo 1762554342244082) | TT Buffer 6b358bfd897ea29066c20fa2 (shareNow 19:55, thumbnailOffset 0) | YT EPFPXk47ERI via ZAPIER 19:56 (https://www.youtube.com/shorts/EPFPXk47ERI). Anti-duplicata conferida antes (Windsor + Buffer: nada saído).
- 2026-12-31 12:55 virou_o_jogo_bebe_porta.mp4 (3D frutas, enredo 8 BEBÊ "de quem é?" + 1 traição do passado + 7 madrinha vilã, FECHADO 1/2 com nomes "quem errou mais?", abertura FLAGRA COM OBJETO EM DUPLA na porta (bebê + bilhete), Uva noiva protagonista, parede verde-oliva, 66,1 s, COM capa própria) | motivo: bebê/maternidade = nº 1 do ranking 31/12 12:55 (plantao_secreto YT 947 em 24 h, maternidade_coco 1226) e é o único da fila SEM nenhuma fruta do último postado (noivado_bolo: Pêssego/Melancia/Limão/Abacaxi); bilhete_irma repete Melancia/Abacaxi; noivado_bolo (bilionário) ficou no meio (YT 526 em 17 h) | IG 18027439418955791 (cover_url capa) | FB 1465540023315570_122109993861585538 (vídeo 1949828419343680) | TT Buffer 6b367af72d966fc1e343e526 (shareNow 12:55, thumbnailOffset 0) | YT sqNX_BOH2dY via Windsor 12:56 (https://www.youtube.com/shorts/sqNX_BOH2dY; título encurtado p/ 100 caracteres). Anti-duplicata conferida antes (Windsor + Buffer: nada saído).
- 2026-12-31 19:55 virou_o_jogo_bilhete_irma.mp4 (3D frutas, tendência F5 RIVALIDADE ENTRE IRMÃS + 6 segredo de família (bilhete premiado + dívida), FECHADO SIM/NÃO "você dividiria?", abertura FLASH-FORWARD na lotérica, Abacaxi protagonista MULHER, parede turquesa, 68,5 s, COM capa própria) | motivo: irmãs = nº 2 do ranking 31/12 19:55 (gemea_noivo IG 1056 alcance/YT 1042; irma_falida FB 706) e era o único da fila sem nenhuma fruta do último postado (bebe_porta: Uva/Laranja/Morango/Pera); baba_mae repete Uva/Laranja/Morango e seria 2º bebê seguido; testa SIM/NÃO e abertura flash-forward | IG 17925738132549930 (cover_url capa) | FB 1465540023315570_122110078029585538 (vídeo 1752737982882635) | TT Buffer 6b36dd671ce30ac4b7b9098d (shareNow 19:55, thumbnailOffset 0) | YT N3i-7JeHFFg via ZAPIER 19:56 (https://www.youtube.com/shorts/N3i-7JeHFFg). Anti-duplicata conferida antes (Windsor + Buffer: nada saído).
- 2027-01-01 12:54 virou_o_jogo_baba_mae.mp4 (3D frutas, enredo 8 BEBÊ "de quem é?" + 6 SEGREDO DE FAMÍLIA (babá = mãe biológica do bebê adotado), FECHADO 1/2 com nomes "quem errou mais?", abertura FLAGRA EM DUPLA + OBJETO (DNA no quarto à noite), Laranja protagonista, parede azul-bebê, 68,6 s, COM capa própria) | motivo: bebê/maternidade = nº 1 do ranking 01/01 12:55 (bebe_porta YT 1073 em 24 h; plantao_secreto 1074; maternidade_coco 1227) e é o único da fila sem nenhuma fruta do último postado (bilhete_irma: Abacaxi/Melancia/Maçã/Coco); chave_dupla repete Melancia/Maçã; bilhete_irma (irmãs, flash-forward) travou (YT 341 em 17 h, TT 5,7 s) | IG 18115420721220260 (cover_url capa) | FB 1465540023315570_122110292259585538 (vídeo 1224549680252310) | TT Buffer 6b37cc6d7dc5efb2734cc119 (shareNow 12:55, thumbnailOffset 0) | YT yU9Eeldlc3I via Windsor 12:55 (https://www.youtube.com/shorts/yU9Eeldlc3I). Anti-duplicata conferida antes (Windsor + Buffer: nada saído).
- 2027-01-01 19:53 virou_o_jogo_chave_dupla.mp4 (3D frutas, enredo 9 A OUTRA ERA EU + 6 segredo de família (mãe cúmplice) + 10, FECHADO 1/2 com nomes "quem errou mais?", abertura ACUSAÇÃO CARA A CARA NA PORTA DO PRÉDIO, Pera protagonista, parede terracota, 68,4 s, COM capa própria) | motivo: enredo 9 = nº 2 do ranking 01/01 19:55 (outra_era_eu YT 1314 = melhor do canal) e não repete o enredo do último (baba_mae = bebê, nº 1); barriga_falsa P1 seria 2º bebê seguido; nenhuma fruta do baba_mae (Laranja/Morango/Uva) | IG 18385200652241231 (cover_url capa) | FB 1465540023315570_122110370145585538 (vídeo 1199202979140818) | TT Buffer 6b382e8757624d7ef7015583 (shareNow 19:54, thumbnailOffset 0) | YT b-WBH40XWME via ZAPIER 19:55 (https://www.youtube.com/shorts/b-WBH40XWME). Anti-duplicata conferida antes (Windsor + Buffer: nada saído).
- 2027-01-02 12:55 virou_o_jogo_barriga_falsa.mp4 (3D frutas, enredo 8 GRAVIDEZ FALSA + 1 traição + 7 vilã, PARTE 1 'comenta 1 ou 2 pra Parte 2', abertura ACUSAÇÃO EM DUPLA COM OBJETO no chá de bebê, Limão protagonista, parede verde-lima, 69,0 s, COM capa própria) | motivo: bebê/maternidade = nº 1 do ranking 02/01 12:55 (bebe_porta subiu para YT 1340 em 48 h = melhor do canal; maternidade 1227; bebe_cha 1301) e é o único da fila sem nenhuma fruta do último postado (chave_dupla: Pera/Melancia/Maçã/Pêssego); chave_dupla (enredo 9) travou no YT (259 em 17 h) | IG 18144088684645326 (cover_url capa) | FB 1465540023315570_122110575969585538 (vídeo 30497638479923726) | TT Buffer 6b391dd96f411e80c72379cb (shareNow 12:55, thumbnailOffset 0) | YT j2yYUNzQi_E via Windsor 12:56 (https://www.youtube.com/shorts/j2yYUNzQi_E; título encurtado p/ 100 caracteres). Anti-duplicata conferida antes (Windsor + Buffer: nada saído). PARTE 2 (barriga_falsa_p2) vai às 19:50.
## CAPA (postagem, desde 20/12 21h)
Todo vídeo tem capa própria: videos/virou_o_jogo_NOME_capa.jpg (e a mesma capa nos 3 primeiros quadros do mp4). Na postagem:
- Instagram: instagram_create_video_post com cover_url = https://raw.githubusercontent.com/Levizokka/kartema12345-viroujogo-videos/videos/videos/virou_o_jogo_NOME_capa.jpg (confira 200 com curl antes).
- TikTok (Buffer): assets [{video: {id, metadata: {thumbnailOffset: 0}}}] (o quadro 0 é a capa).
- Facebook e YouTube: usam o 1º quadro / escolha automática (a capa já está no 1º quadro).
- Se o vídeo da vez NÃO tiver _capa.jpg: antes de postar, rode python3 gerador3d/capa.py videos/ARQUIVO.mp4 SEGUNDO "TEXTO" --tag "ETIQUETA" --zoom 1.0 (SEGUNDO = momento da revelação, ~55-65% do vídeo, rosto com choque ou 2 personagens; TEXTO = 3-6 palavras de curiosidade tiradas do título; olhe a capa com Read; personagem/cenário diferentes das 3 últimas capas), faça commit/push do mp4 + jpg + .capa, espere o link responder e poste. Anote "capa feita na postagem" para a produção.

## Pendentes YouTube
ROTA YOUTUBE (pedido do Levi 19/12: 5 serviços de 1/dia cada = 5 YouTube/dia). A cada postagem, use o PRIMEIRO serviço que ainda não postou no YouTube hoje, nesta ordem: 1) Buffer, 2) Windsor, 3) Metricool, 4) Zapier, 5) Make. Se um conector (Metricool/Zapier/Make) ainda não estiver conectado nesta sessão (procure com ToolSearch), pule e avise o Levi uma vez por dia. Make grátis = 512 MB/mês: mande para o Make uma cópia comprimida (ffmpeg -b:v 1400k, ~15 MB). Anote em cada vídeo postado qual serviço foi usado.
METRICOOL: FUNCIONANDO (testado 19/12 20:47). Brand/blogId 9076437, canal YT UCbjsHzPMf7TzGG-V5xelsiA. Use createScheduledPost com date ~3 min no futuro (horário BRT, timezone America/Sao_Paulo), info: autoPublish true, providers [{network: youtube}], media [link raw do mp4], text = legenda + "\n\nNarração e animação feitas com IA. Inscreva-se para mais novelinhas! #shorts", youtubeData {title, type short, privacy public, tags, category ENTERTAINMENT, madeForKids false, isAiGeneratedContent true}. Confira com getScheduledPosts (status PUBLISHED + publicUrl). Grátis: 10/24h no YouTube, mas só 20 posts publicados por mês.
Buffer 20/12 está LIVRE (agendamento do heranca foi apagado).
MAKE: FUNCIONANDO (envio real 20/12 19:56, YT 144wBr8P88w, retornou video_id na hora). Cenário on-demand 7521188 "Virou o Jogo - enviar Short pro YouTube" (ativo; conexão YouTube 12938312, canal viroujogo.historias). Use scenario_run(scenarioId 7521188, inputs {video_url, title, description}); retorna video_id. Make grátis = 512 MB/mês de transferência: mande o link de uma cópia comprimida (ffmpeg -b:v 1400k -maxrate 1600k -bufsize 3000k -c:a aac -b:a 96k, ~15 MB) salva em videos/ como virou_o_jogo_NOME_leve.mp4. Testado com envio real 20/12: OK.
ZAPIER: FUNCIONANDO (testado com envio real 19/12 22:53, YT wfFtH3npiU0). YouTube autorizado (connection 02a02b31-3ebe-8b0d-821c-ae94799c6ce1, padrão; canal viroujogo.historias conferido). Use execute_zapier_write_action(selected_api YouTubeV4CLIAPI, action upload_video, tool_name youtube_upload_video, params {title, description, video: link raw do mp4, privacy_status public, made_for_kids false, category_id "24", tags}). Funcionou de primeira.
ATENÇÃO 19/12 17:51: o Buffer TAMBÉM limita YouTube a 1 post por dia ("maximum number of posts YouTube allows in a day (1)"). Então hoje o máximo é 2 YouTube/dia (1 Buffer + 1 Windsor). Em cada execução, tente Buffer e depois Windsor para o mais antigo pendente; se os dois derem limite, deixe aqui. Levi avisado (verificar canal em youtube.com/verify ou plano pago).
Windsor grátis = só 1 upload no YouTube por dia (zera à meia-noite do Pacífico = 05:00 BRT). Quando o upload der esse erro, poste nas outras 3 redes e ponha o vídeo aqui. Canal YouTube conectado no Buffer em 19/12 (id 6b26bfcbb77058c040275b53): YouTube agora vai SEMPRE pelo Buffer, use-o (create_post com metadata.youtube {type short, title, categoryId "24", madeForKids false, isAiGenerated true}) para o vídeo atual e para estes pendentes.
Uso YouTube 19/12: Windsor (morango), Buffer (uva), Metricool (heranca, sogra_gerente), Zapier (chefe).
Uso YouTube 20/12: Windsor (natal_presente 07:54), Metricool (sogra_pudim 12:56), Zapier (LONGO sogra_ep1 16:14), Buffer (sogra_madrugada 17:52). Make (sogra_colar 19:56, FUNCIONOU: YT 144wBr8P88w). Metricool de novo (sogra_casamento 22:56, YT dwK8f6SysVo). Dia completo: 6 uploads YT (5 Shorts + 1 longo).
Uso YouTube 21/12: Windsor (traicao_dentista 12:53), Buffer (traicao_dentista_p2 17:53, YT c6-rDnPqZn4), Metricool (reality_noiva 19:58, YT D2M4Zvdzi_0). Próximos: Zapier (22:50), Make. Obs.: a postagem das 7:50 foi cortada pelo limite de uso, mas CHEGOU a postar o traicao_dentista no IG e no FB (07:52) sem anotar; a das 12:50 postou de novo (duplicado no IG/FB).
MAKE: o cenário 7521188 sobe com embeddable=false e publicStatsViewable=false (contagem de views fica escondida). Depois de cada envio pelo Make, corrija com Zapier execute_zapier_write_action(YouTubeV4CLIAPI, _zap_raw_request, tool_name youtube_make_api_mutating_request, method PUT, url https://www.googleapis.com/youtube/v3/videos?part=status, body {id, status:{privacyStatus public, embeddable true, publicStatsViewable true, license youtube, selfDeclaredMadeForKids false}}). Melhor ainda: ajustar o módulo do cenário (embeddable/publicStatsViewable true). Buffer: limite é janela de 24 h (próximo YT pelo Buffer só após ~17:53 de 21/12). Manter ≥1 h entre uploads no YouTube.
Uso YouTube 22/12: Buffer deu limite (24 h desde 21/12 17:53) → Windsor (reality_noiva_p2 12:56, irzBf7G6OlE). 19:54 Buffer (vinganca_altar, oTO2imXgqFA). 23/12: Buffer só depois de 19:54 → 12:50 usar Windsor (zera 05:00 BRT); 19:50 Buffer.
Uso YouTube 23/12: Windsor (outra_era_eu 12:55, Axr-U-QOpUQ). Buffer (troca_par 19:54, OK). 24/12: 12:50 Windsor (zera 05:00 BRT); 19:50 Buffer (24 h desde 23/12 19:54 → liberado ~19:55).
Uso YouTube 24/12: Windsor (fofoca_foto 12:57, a6BtCXHzpMI). Buffer (bebe_cha 19:54, OK). 25/12: 12:50 Windsor (zera 05:00 BRT); 19:50 Buffer (liberado ~19:55).
Uso YouTube 25/12: Windsor (tres_namorados 12:55, FYKo32CTvd4). Buffer (gemea_noivo 19:53, OK). 26/12: 12:50 Windsor (zera 05:00 BRT); 19:50 Buffer (liberado ~19:54).
Uso YouTube 26/12: Windsor (testamento_p1 12:54, t8WuPZMD5kc). Buffer (testamento_p2 19:54, idPXcsc6t_M). 27/12: 12:50 Windsor; 19:50 Buffer.
Uso YouTube 27/12: Windsor (irma_falida 12:55, CDOtuzGKFZM). Buffer (mae_altar 19:54, rylAjwBYBIA). 28/12: 12:50 Windsor; 19:50 Buffer.
Uso YouTube 28/12: Windsor (maternidade_coco 12:55, Ehm8ml62GBE). 19:54 Buffer RECUSOU ("maximum ... in a day (0)": o Buffer conta o upload da Windsor no canal como post 'via network'); Zapier 429; Metricool OK (princesa_trocada 19:59, HDJxa02yYqE). 29/12: 12:50 Windsor (zera 05:00 BRT); 19:50 tentar Buffer → se recusar, Metricool (grátis: 20 publicados/mês).
Uso YouTube 29/12: Windsor (duas_noivas 12:55, lSNascLI5Ns). 19:54 Buffer RECUSOU (novo erro: "Automatic publishing to YouTube is not available on the Free plan") → Metricool ERRO (cota diária de upload do projeto Google do Metricool) → Zapier OK 20:05 (gemeo_secreto, N5ZZ6w1ymvc). 30/12: 12:50 Windsor; 19:50 Zapier (Buffer não publica mais YT no plano grátis; Metricool como 3ª opção, Make 4ª).
Uso YouTube 30/12: Windsor (plantao_secreto 12:55, PWn3_wI4uws). 19:50: Zapier (Buffer não publica YT no plano grátis; Metricool 3ª opção, Make 4ª).
Uso YouTube 30/12 19:56: Zapier (noivado_bolo, EPFPXk47ERI). 31/12: 12:50 Windsor (zera 05:00 BRT); 19:50 Zapier (Metricool 3ª, Make 4ª).
Uso YouTube 31/12: Windsor (bebe_porta 12:56, sqNX_BOH2dY). Zapier (bilhete_irma 19:56, N3i-7JeHFFg). 01/01: 12:50 Windsor (zera 05:00 BRT); 19:50 Zapier (Metricool 3ª, Make 4ª).
Uso YouTube 01/01: Windsor (baba_mae 12:55, yU9Eeldlc3I). Zapier (chave_dupla 19:55, b-WBH40XWME). 02/01: 12:50 Windsor (zera 05:00 BRT); 19:50 Zapier (Metricool 3ª, Make 4ª).
Uso YouTube 02/01: Windsor (barriga_falsa 12:56, j2yYUNzQi_E). 19:50 Zapier (Metricool 3ª, Make 4ª).
(nenhum)

## O que o público gosta
### RANKING ATUAL DE ENREDOS (02/01 12:55; do que mais dá views para o que menos)
1. BEBÊ / MATERNIDADE + SEGREDO: bebe_porta (8+1+7) YT 1340 em 48 h (MELHOR do canal; voltou a subir depois de 24 h); bebe_cha (8+6) YT 1301, IG 777; maternidade_coco (F1+8+6) YT 1227, IG 611 / 27,1 s; plantao_secreto (F2+8+7) YT 1082; baba_mae (8+6) YT 803 em 24 h, IG 265. barriga_falsa P1 postado 02/01 12:55.
2. Enredo 1 TRAIÇÃO/triângulo (traicao_dentista P1): YT 1219, IG 1350 (+cópia), 5 coment. IG.
3. Enredo 9 "A OUTRA ERA EU": outra_era_eu YT 1314; mas chave_dupla (9+6) travou no YT (259 em 17 h) apesar do melhor IG dos últimos 11 (306 / 15,3 s).
4. F5 IRMÃS GÊMEAS + 1 + 6 (gemea_noivo): IG 1172, YT 1043.
5. F3 QUEDA PRA POBREZA + F5 IRMÃS (irma_falida): YT 1087, FB 706.
6. Enredo 6 + NOIVA LARGADA NO ALTAR (mae_altar): YT 1054, IG 274 / 23,9 s.
7. F4 REALEZA (princesa_trocada): YT 1036, TT 5,2 s, IG 21.
8. Enredo 10 MESMO JANTAR (traicao_dentista_p2): YT 1177; IG 173.
9. Enredo 4 BILIONÁRIO SECRETO (noivado_bolo): YT 847 em 65 h, IG 147, TT 7,0 s.
10. F5 GÊMEOS + 6 + 1 (gemeo_secreto): YT 680, IG 136.
11. Enredo 5+1 VINGANÇA (vinganca_altar): YT 848; IG 130.
12. F5 IRMÃS + 6 SIM/NÃO flash-forward (bilhete_irma): YT 404 em 41 h, IG 127, TT 5,5 s, FB 455.
13. Enredo 7 FOFOQUEIRA (fofoca_foto): IG 654; YT 313.
14. Enredo 6 PURO em PARTE 1/PARTE 2 (testamento): P1 YT 288; P2 YT 221, TT 3,5 s.
15. Enredo 10 MESMO DIA (duas_noivas): YT 207, IG 146.
16. Enredo 9 invertido com COCO (tres_namorados): YT 263. 17. Enredo 2 TROCA DE PAR: YT 340. 18. Enredo 3 REALITY: YT travou.
Em teste: barriga_falsa P1 (postado 02/01 12:55) e P2 (19:50); outra_familia (1+6+9, fila). Não testado: F6 (bebê ASMR).
### ANÁLISE 02/01 12:55 (Windsor: TT, IG views/pulou/tempo médio, FB alcance; YT pela API via Zapier)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT | IG views / pulou / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bebe_cha | 8+6 | flagra em dupla | Uva | 68,0 s | 209 h | 1301 | 777 / 34% / 18,7 s | - | 246 | 35/37/- | YT 2, IG 2 |
| gemea_noivo | F5+1+6 | confronto close | Maçã | 69,0 s | 185 h | 1043 | 1172 / 34% / 17,4 s | - | 291 | 22/51/- | 0 |
| irma_falida | F3+F5+1 | confronto porta | Melancia | 67,8 s | 144 h | 1087 | 142 / 37% / 13,5 s | 192 / 7,9 s / 2,8% | 706 | 21/5/10 | 0 |
| mae_altar | 6+altar | confronto porta | Uva | 68,6 s | 137 h | 1054 | 274 / 36% / 23,9 s | 113 / 10,6 s / 3,3% | 293 | 30/13/4 | 0 |
| maternidade_coco | F1+8+6 | flagra em dupla | Morango | 64,6 s | 120 h | 1227 | 611 / 27% / 27,1 s | 77 / 10,8 s / 2,4% | 315 | 28/28/5 | 0 |
| princesa_trocada | F4+6+1 | confronto trono | Maçã | 66,9 s | 113 h | 1036 | 21 / 47% / 23,9 s | 93 / 5,2 s / 1,5% | 209 | 18/1/2 | 0 |
| duas_noivas | 10+9+1 | confronto 2 noivas | Pera | 68,7 s | 96 h | 207 | 146 / 36% / 15,4 s | 72 / 9,8 s / 3,9% | 254 | 4/2/1 | 0 |
| gemeo_secreto | F5+6+1 | flagra restaurante | Limão | 64,4 s | 89 h | 680 | 136 / 40% / 18,9 s | 95 / 10,5 s / 1,4% | 228 | 16/3/7 | YT 1 |
| plantao_secreto | F2+8+7 | grito close grávida | Maçã | 65,6 s | 72 h | 1082 | 130 / 40% / 17,1 s | 85 / 7,9 s / 3,4% | 275 | 31/1/4 | 0 |
| noivado_bolo | 4+1 | flagra com objeto (bolo) | Pêssego (H) | 67,9 s | 65 h | 847 | 147 / 35% / 12,0 s | 88 / 7,0 s / 2,3% | 323 | 16/1/1 | 0 |
| bebe_porta | 8+1+7 | flagra objeto em dupla | Uva | 66,1 s | 48 h | 1340 (+267 desde 24 h) | 129 / 36% / 18,2 s | 84 / 7,6 s / 0% | 203 | 32/1/5 | 0 |
| bilhete_irma | F5+6 SIM/NÃO | flash-forward lotérica | Abacaxi | 68,5 s | 41 h | 404 (~10/h) | 127 / 35% / 12,9 s | 87 / 5,5 s / 1,6% | 455 | 10/0/1 | TT 1 |
| baba_mae | 8+6 | flagra DNA em dupla | Laranja | 68,6 s | 24 h | 803 (~33/h; 733 já em 7 h) | 265 / 40% / 12,2 s | 110 / 5,7 s / 1,4% | 324 | 10/3/5 | 0 |
| chave_dupla | 9+6+10 | acusação na porta do prédio | Pera | 68,4 s | 17 h (provisório) | 259 (~15/h, TRAVOU) | 306 / 33% / 15,3 s | 102 / 7,7 s / 2,2% | 242 | 10/7/3 | 0 |
| barriga_falsa P1 | 8+1+7 | acusação em dupla c/ objeto | Limão | 69,0 s | recém | - | - | - | - | - | - |
Views nas 1as 24 h (YT): baba_mae 803 (12:50); bilhete_irma 368 (19:50); bebe_porta 1073 (12:50); noivado_bolo 694 (19:50); plantao 947 (12:50); gemeo 551 (19:50).
Totais 02/01 12:55: YT canal 28.870 views, 76 inscritos (+5 desde 01/01 12:55) | IG 36 seguidores, últimos 2 Reels 265-306 (saiu do teto de ~130) | FB 10 seguidores, ~5.200 de alcance nos 18 Reels desde 24/12 | TT ~1.900 views nos 14 vídeos desde 26/12, 1 comentário.
CONCLUSÕES 02/01 12:55:
1. FAZER MAIS: BEBÊ firme no nº 1 (bebe_porta voltou a subir e virou o melhor YT do canal: 1340). Postado agora o barriga_falsa P1.
2. PARAR (por ora): enredo 9 de novo (chave_dupla 259 em 17 h no YT); o 9 só funcionou na 1ª vez (outra_era_eu).
3. HORÁRIO (provisório, 12 dias): nos últimos 8 dias o 12:50 (Windsor) ganhou todas no YT nas 1as 24 h (803-1073 x 368-694 do 19:50 Zapier), mas os 12:50 foram quase todos bebê. Decidir em 04/01 (2 semanas): se o 19:50 seguir pior com vídeo forte, testar 18:10 ou 11:10.
4. IG destravou nos 2 últimos (265 e 306 views). TT segue 5-8 s em tudo desde 30/12: a próxima produção volta a 1ª fala curtíssima (≤6 palavras) entre 2 personagens, sem objeto.
5. Comentários ~0 em tudo; PARTE 1 de hoje testa "o mais comentado vira a Parte 2".
LIMPEZA 02/01 12:55: com 48 h+: bebe_porta (48 h) YT 1340, IG 129, FB 203 → nada apagado; antigos ≥100 em YT/IG/FB. princesa_trocada IG 21 segue pendente (só pelo app, media 18095489375696171). bilhete_irma faz 48 h em 02/01 19:55 (YT 404, IG 127, FB 455).
### ANÁLISE 01/01 19:55 (Windsor: TT, IG views/pulou/tempo médio, FB alcance (cache 7 h); YT pela API via Zapier)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT | IG views / pulou / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bebe_cha | 8+6 | flagra em dupla | Uva | 68,0 s | 192 h | 1299 | 777 / 34% / 18,7 s | 202 / 9,2 s / 1,9% | - | 35/37/13 | YT 2, IG 2 |
| outra_era_eu | 9 | flagra loja noivas | Melancia | 69,2 s | 223 h | 1314 | - | - | - | 22/-/- | 0 |
| gemea_noivo | F5+1+6 | confronto close | Maçã | 69,0 s | 168 h | 1042 | 1172 / 34% / 17,4 s | 90 / 10,6 s / 1,7% | - | 22/51/3 | 0 |
| irma_falida | F3+F5+1 | confronto porta | Melancia | 67,8 s | 127 h | 1087 | 142 / 37% / 13,5 s | 192 / 7,9 s / 2,8% | 706 | 21/5/10 | 0 |
| mae_altar | 6+altar | confronto porta | Uva | 68,6 s | 120 h | 1054 | 274 / 36% / 23,9 s | 113 / 10,6 s / 3,3% | 293 | 30/13/4 | 0 |
| maternidade_coco | F1+8+6 | flagra em dupla | Morango | 64,6 s | 103 h | 1227 | 611 / 27% / 27,1 s | 77 / 10,8 s / 2,4% | 315 | 28/28/5 | 0 |
| princesa_trocada | F4+6+1 | confronto trono | Maçã | 66,9 s | 96 h | 1036 | 21 / 47% / 23,9 s | 93 / 5,2 s / 1,5% | 209 | 18/1/2 | 0 |
| duas_noivas | 10+9+1 | confronto 2 noivas | Pera | 68,7 s | 79 h | 207 | 146 / 36% / 15,4 s | 72 / 9,8 s / 3,9% | 254 | 4/2/1 | 0 |
| gemeo_secreto | F5+6+1 | flagra restaurante | Limão | 64,4 s | 72 h | 679 | 136 / 40% / 18,9 s | 95 / 10,5 s / 1,4% | 228 | 16/3/7 | YT 1 |
| plantao_secreto | F2+8+7 | grito close grávida | Maçã | 65,6 s | 55 h | 1077 | 130 / 40% / 17,1 s | 85 / 7,9 s / 3,4% | 275 | 31/1/4 | 0 |
| noivado_bolo | 4+1 | flagra com objeto (bolo) | Pêssego (H) | 67,9 s | 48 h | 839 (~17/h) | 147 / 35% / 12,0 s | 88 / 7,0 s / 2,3% | 323 | 16/1/1 | 0 |
| bebe_porta | 8+1+7 | flagra objeto em dupla | Uva | 66,1 s | 31 h | 1073 (parou desde 24 h) | 127 / 36% / 18,3 s | 84 / 7,6 s / 0% | 202 | 27/1/5 | 0 |
| bilhete_irma | F5+6 SIM/NÃO | flash-forward lotérica | Abacaxi | 68,5 s | 24 h | 368 (~15/h) | 127 / 35% / 12,9 s | 78 / 5,7 s / 1,7% | 455 | 9/0/1 | TT 1 |
| baba_mae | 8+6 | flagra DNA em dupla | Laranja | 68,6 s | 7 h (provisório) | 733 (~105/h) | 198 / 39% / 12,0 s | 69 / 5,0 s / 1,2% | 239 | 11/3/3 | 0 |
| chave_dupla | 9+6+10 | acusação na porta do prédio | Pera | 68,4 s | recém | - | - | - | - | - | - |
Views nas 1as 24 h (YT): bilhete_irma 368 (19:50, pior desde 29/12); bebe_porta 1073 (12:50). baba_mae 733 em 7 h = igual ao bebe_porta em 7 h (735) e abaixo do plantao (941 em 7 h).
CONCLUSÕES 01/01 19:55:
1. FAZER MAIS: BEBÊ segue nº 1: baba_mae 733 em 7 h no YT e melhor IG dos últimos 10 Reels (198). Próximos da fila = barriga_falsa P1/P2 (bebê).
2. TETO DO YT: quase todo vídeo bom para entre ~1.050 e ~1.300 views (bebe_porta parou em 1073 com 24 h). Mais views agora vêm de MAIS vídeos bons seguidos, não de um só.
3. PARAR: SIM/NÃO sem bebê e flash-forward (bilhete_irma 368 em 24 h, TT 5,7 s).
4. TT: baba_mae 5,0 s (abertura com objeto/DNA) contra 10-11 s de quem abre com 2 personagens se acusando em plano médio. Próxima produção: abrir com ACUSAÇÃO EM DUPLA sem objeto na mão.
5. FB: alcance do bilhete_irma subiu para 455 (FB não acompanha YT); não decide.
LIMPEZA 01/01 19:55: noivado_bolo (48 h) YT 839, IG 147, FB 323 → nada apagado; demais com 48 h+ ≥100 em YT/IG/FB. princesa_trocada IG 21 segue pendente (só pelo app).
### ANÁLISE 01/01 12:55 (Windsor: TT, IG views/pulou/tempo médio, FB alcance; YT pela API via Zapier)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT | IG views / pulou / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bebe_cha | 8+6 | flagra em dupla | Uva | 68,0 s | 185 h | 1299 | 777 / 34% / 18,7 s | 200 / 9,2 s / 1,9% | - | 35/37/13 | YT 2, IG 2 |
| gemea_noivo | F5+1+6 | confronto close | Maçã | 69,0 s | 161 h | 1042 | 1172 / 34% / 17,4 s | 90 / 10,6 s / 1,7% | - | 22/51/3 | 0 |
| irma_falida | F3+F5+1 | confronto porta | Melancia | 67,8 s | 120 h | 1087 | 142 / 37% / 13,5 s | 192 / 7,9 s / 2,8% | 706 | 21/5/10 | 0 |
| mae_altar | 6+altar | confronto porta | Uva | 68,6 s | 113 h | 1054 | 274 / 36% / 23,9 s | 113 / 10,6 s / 3,3% | 293 | 30/13/4 | 0 |
| maternidade_coco | F1+8+6 | flagra em dupla | Morango | 64,6 s | 96 h | 1227 | 611 / 27% / 27,1 s | 77 / 10,8 s / 2,4% | 315 | 28/28/5 | 0 |
| princesa_trocada | F4+6+1 | confronto trono | Maçã | 66,9 s | 89 h | 1036 | 21 / 47% / 23,9 s | 93 / 5,2 s / 1,5% | 209 | 18/1/2 | 0 |
| duas_noivas | 10+9+1 | confronto 2 noivas | Pera | 68,7 s | 72 h | 207 | 146 / 36% / 15,4 s | 72 / 9,8 s / 3,9% | 254 | 4/2/1 | 0 |
| gemeo_secreto | F5+6+1 | flagra restaurante | Limão | 64,4 s | 65 h | 679 | 136 / 40% / 18,9 s | 95 / 10,5 s / 1,4% | 228 | 16/3/7 | YT 1 |
| plantao_secreto | F2+8+7 | grito close grávida | Maçã | 65,6 s | 48 h | 1074 | 130 / 40% / 17,1 s | 85 / 7,9 s / 3,4% | 275 | 31/1/4 | 0 |
| noivado_bolo | 4+1 | flagra com objeto (bolo) | Pêssego (H) | 67,9 s | 41 h | 782 (~19/h) | 144 / 35% / 12,0 s | 88 / 7,0 s / 2,3% | 323 | 16/1/1 | 0 |
| bebe_porta | 8+1+7 | flagra objeto em dupla | Uva | 66,1 s | 24 h | 1073 (~45/h) | 127 / 36% / 18,3 s | 81 / 7,3 s / 0% | 202 | 27/1/4 | 0 |
| bilhete_irma | F5+6 SIM/NÃO | flash-forward lotérica | Abacaxi | 68,5 s | 17 h (provisório) | 341 (~20/h) | 123 / 33% / 13,2 s | 69 / 5,7 s / 2,0% | 229 | 9/0/0 | TT 1 |
| baba_mae | 8+6 | flagra DNA em dupla | Laranja | 68,6 s | recém | - | - | - | - | - | - |
Views nas 1as 24 h (YT): bebe_porta 1073 (12:50); noivado_bolo 694 (19:50); plantao_secreto 947 (12:50); gemeo_secreto 551 (19:50). bilhete_irma 341 em 17 h (19:50).
Totais 01/01 12:55: YT canal 27.409 views, 71 inscritos (+11 desde 31/12 12:55) | IG: 13 Reels desde 24/12 = ~4.560 views; os últimos 9 presos em 123-146 | FB 8 seguidores, ~3.490 de alcance nos 12 Reels desde 26/12 | TT 16 vídeos desde 24/12 = ~2.200 views, 1 comentário novo (bilhete_irma).
CONCLUSÕES 01/01 12:55:
1. FAZER MAIS: BEBÊ segue nº 1 no YT (bebe_porta 1073 em 24 h, plantao 1074 em 48 h). Postado agora o baba_mae (bebê). Produção de hoje = barriga_falsa PARTE 2 (bebê, pendente).
2. PARAR: abertura FLASH-FORWARD e SIM/NÃO sem bebê (bilhete_irma: YT 341 em 17 h, TT 5,7 s, IG 13,2 s). Irmãs sozinhas sem rival na cena não seguram mais.
3. TT: nada passa de 11 s; os melhores (10-11 s) abrem com 2 personagens se acusando. Flash-forward, objeto e grito em close ficam em 5-8 s.
4. IG: entrega presa em ~120-145 views há 9 Reels, qualquer enredo (tempo médio bom, 13-18 s). Não decide o enredo.
5. Comentários: 1º comentário no TT desde 26/12 veio de um SIM/NÃO (bilhete_irma). Manter pergunta curta com 2 opções claras.
LIMPEZA 01/01 12:55: com 48 h+: plantao_secreto (48 h) YT 1074, IG 130, FB 275 → nada apagado; antigos ≥100 em YT/IG/FB. princesa_trocada IG 21 continua pendente (só pelo app, media 18095489375696171). noivado_bolo faz 48 h em 01/01 19:56 (YT 782, IG 144, FB 323).
### ANÁLISE 31/12 19:55 (Windsor: TT, IG ALCANCE (views vieram vazias), FB alcance; YT pela API via Zapier)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT | IG alcance / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bebe_cha | 8+6 | flagra em dupla | Uva | 68,0 s | 168 h | 1299 | 664 / 18,7 s | 197 / 9,2 s / 1,9% | - | 35/37/13 | YT 2, IG 2 |
| gemea_noivo | F5+1+6 | confronto close | Maçã | 69,0 s | 144 h | 1042 | 1056 / 17,4 s | 90 / 10,6 s / 1,7% | - | 22/51/3 | 0 |
| irma_falida | F3+F5+1 | confronto porta | Melancia | 67,8 s | 103 h | 1088 | 123 / 13,5 s | 192 / 7,9 s / 2,8% | 706 | 21/5/10 | 0 |
| mae_altar | 6+altar | confronto porta | Uva | 68,6 s | 96 h | 1053 | 217 / 23,9 s | 113 / 10,6 s / 3,3% | 293 | 30/13/4 | 0 |
| maternidade_coco | F1+8+6 | flagra em dupla | Morango | 64,6 s | 79 h | 1226 | 532 / 27,1 s | 77 / 10,8 s / 2,4% | 314 | 28/28/5 | 0 |
| princesa_trocada | F4+6+1 | confronto trono | Maçã | 66,9 s | 72 h | 1035 | 17 / 23,9 s | 93 / 5,2 s / 1,5% | 209 | 18/1/2 | 0 |
| duas_noivas | 10+9+1 | confronto 2 noivas | Pera | 68,7 s | 55 h | 206 | 130 / 15,4 s | 72 / 9,8 s / 3,9% | 254 | 4/2/1 | 0 |
| gemeo_secreto | F5+6+1 | flagra restaurante | Limão | 64,4 s | 48 h | 640 (~13/h) | 119 / 19,1 s | 95 / 10,5 s / 1,4% | 228 | 15/3/7 | YT 1 |
| plantao_secreto | F2+8+7 | grito close grávida | Maçã | 65,6 s | 31 h | 953 (parado) | 114 / 17,3 s | 85 / 7,9 s / 3,4% | 275 | 22/1/4 | 0 |
| noivado_bolo | 4+1 | flagra com objeto (bolo) | Pêssego (H) | 67,9 s | 24 h | 694 (~29/h) | 124 / 12,2 s | 81 / 7,1 s / 2,5% | 323 | 12/1/1 | 0 |
| bebe_porta | 8+1+7 | flagra objeto em dupla | Uva | 66,1 s | 7 h (provisório) | 735 (~105/h) | 107 / 18,0 s | 64 / 7,7 s / 0% | 195 | 29/1/3 | 0 |
| bilhete_irma | F5+6 | flash-forward lotérica | Abacaxi | 68,5 s | recém | - | - | - | - | - | - |
Views nas 1as 24 h (YT): noivado_bolo 694 (19:50); plantao_secreto 947 (12:50); gemeo_secreto 551 (19:50). bebe_porta já tem 735 em 7 h (melhor começo desde maternidade_coco).
Totais 31/12 19:55: YT canal 25.489 views (contagem do canal atrasada), 67 inscritos (+7 desde 12:55) | IG: últimos 8 Reels presos em 107-130 de alcance | TT 17 vídeos desde 23/12 ~2.770 views, 0 comentários | FB 195-706 por Reel.
CONCLUSÕES 31/12 19:55:
1. FAZER MAIS: BEBÊ segue nº 1 no YT: bebe_porta 735 em 7 h (~105/h, o dobro do noivado_bolo). Produção de hoje = enredo 8 em variação nova (gravidez FALSA no chá de bebê), em PARTE 1 (teste de série: nenhum Parte 1 desde 26/12).
2. PARAR: bilionário (noivado_bolo 694 em 24 h, TT 7,1 s, IG 12,2 s = piores do canal); casamento duplo/noivas (duas_noivas 206).
3. TT: segue 7-11 s em tudo; os 10+ s são aberturas com 2 personagens se acusando cara a cara (gemeo, mae_altar, maternidade). Manter acusação em dupla na 1ª fala.
4. IG: travado em ~110-130 de alcance em 8 Reels seguidos, independente do enredo; o tempo médio é bom (17-27 s). Provável teto de conta pequena (IG 36 seguidores) → seguir pedindo "Segue pra Parte 2" e testar PARTE 1.
5. Comentários: 0 em tudo de novo (SIM/NÃO e 1/2 iguais). Teste desta produção: pergunta 1/2 de CONTINUAÇÃO (Parte 2 escolhida), que é o formato dos virais lá de fora.
LIMPEZA 31/12 19:55: com 48 h+: gemeo_secreto (48 h) YT 640, IG 119, FB 228 → nada apagado; duas_noivas YT 206, IG 130, FB 254 ok; antigos ≥100. princesa_trocada IG 17 continua pendente (só pelo app, media 18095489375696171). plantao_secreto faz 48 h em 01/01 12:54 (YT 953, IG 114, FB 275).
### ANÁLISE 31/12 12:55 (Windsor: TT, IG views/pulou/tempo médio, FB alcance; YT pela API via Zapier)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT | IG views / pulou / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bebe_cha | 8+6 | flagra em dupla | Uva | 68,0 s | 161 h | 1299 | 777 / 34% / 18,7 s | 196 / 9,2 s / 1,9% | 246 | 35/37/13 | YT 2, IG 2 |
| gemea_noivo | F5+1+6 | confronto close | Maçã | 69,0 s | 137 h | 1042 | 1172 / 34% / 17,4 s | 90 / 10,6 s / 1,7% | 291 | 22/51/3 | 0 |
| irma_falida | F3+F5+1 | confronto porta | Melancia | 67,8 s | 96 h | 1087 | 142 / 37% / 13,5 s | 192 / 7,9 s / 2,8% | 706 | 21/5/10 | 0 |
| mae_altar | 6+altar | confronto porta | Uva | 68,6 s | 89 h | 1053 | 274 / 36% / 23,9 s | 113 / 10,6 s / 3,3% | 293 | 30/13/4 | 0 |
| maternidade_coco | F1+8+6 | flagra em dupla | Morango | 64,6 s | 72 h | 1226 | 611 / 27% / 27,1 s | 77 / 10,8 s / 2,4% | 314 | 28/28/5 | 0 |
| princesa_trocada | F4+6+1 | confronto trono | Maçã | 66,9 s | 65 h | 1034 | 21 / 47% / 23,9 s | 93 / 5,2 s / 1,5% | 209 | 18/1/2 | 0 |
| duas_noivas | 10+9+1 | confronto 2 noivas | Pera | 68,7 s | 48 h | 201 | 146 / 36% / 15,4 s | 72 / 9,8 s / 3,9% | 254 | 4/2/1 | 0 |
| gemeo_secreto | F5+6+1 | flagra restaurante | Limão | 64,4 s | 41 h | 615 (~15/h) | 134 / 40% / 19,1 s | 95 / 10,5 s / 1,4% | 228 | 13/3/7 | YT 1 |
| plantao_secreto | F2+8+7 | grito close grávida | Maçã | 65,6 s | 24 h | 947 (~39/h; 941 já nas 1as 7 h) | 129 / 39% / 16,9 s | 82 / 7,0 s / 2,7% | 275 | 22/1/4 | 0 |
| noivado_bolo | 4+1 | flagra com objeto (bolo) | Pêssego (H) | 67,9 s | 17 h (provisório) | 526 (~31/h) | 142 / 34% / 12,2 s | 76 / 6,9 s / 1,9% | 321 | 12/1/0 | 0 |
| bebe_porta | 8+1+7 | flagra objeto em dupla | Uva | 66,1 s | recém | - | - | - | - | - | - |
Views nas 1as 24 h (YT/IG): plantao_secreto 947/129 (12:50); gemeo_secreto 551/134 (19:50); duas_noivas 172/146 (12:50); maternidade_coco 1088/610 (12:50).
Totais 31/12 12:55: YT canal 25.489 views, 60 inscritos (+5 desde 30/12 12:55) | IG 36 seguidores, ~4.830 views nos 15 Reels desde 23/12 | FB ~4.950 de alcance nos 16 Reels desde 23/12 | TT ~3.070 views nos 22 vídeos desde 21/12, 2 comentários no total.
CONCLUSÕES 31/12 12:55:
1. FAZER MAIS: bebê/maternidade segue nº 1 no YT (plantao_secreto 947 em 24 h); por isso o bebe_porta foi postado agora. baba_mae (bebê) fica para 01/01 12:50, intercalado com o bilhete_irma (irmãs) às 19:50 de hoje.
2. Enredo 4 BILIONÁRIO SECRETO (1º teste, noivado_bolo): médio no YT (526 em 17 h) e fraco no IG (12,2 s) e TT (6,9 s). PARAR de repetir bilionário por ora.
3. TT: só as aberturas com 2 personagens se acusando na 1ª fala seguram 10-11 s; grito em close (plantao) e flagra com objeto (noivado) ficaram em ~7 s. A produção de hoje abre com acusação cara a cara na porta do prédio.
4. IG: entrega travada nos últimos 6 Reels (129-146 views, 34-40% pulando); só bebê/gêmeas passaram de 600. Comentários seguem ~0 em tudo → hoje às 19:50 o bilhete_irma testa SIM/NÃO.
5. HORÁRIO: 12:50 (plantao 947) e 19:50 (gemeo 551, noivado 526 em 17 h) seguem parecidos; revisar em ~4/1.
LIMPEZA 31/12 12:55: com 48 h+: duas_noivas (48 h) YT 201, IG 146, FB 254 → nada apagado; antigos ≥100 em YT/IG/FB. princesa_trocada IG 21 continua pendente (só pelo app, media 18095489375696171). gemeo_secreto faz 48 h em 31/12 19:54 (YT 615, IG 134, FB 228).
### ANÁLISE 30/12 19:55 (Windsor: TT, IG, FB alcance; YT pela API via Zapier)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT | IG views / pulou / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bebe_cha | 8+6 | flagra em dupla | Uva | 68,0 s | 144 h | 1299 | 777 / 34% / 18,7 s | 195 / 9,3 s / 1,9% | 246 | 35/37/13 | YT 2, IG 2 |
| gemea_noivo | F5+1+6 | confronto close | Maçã | 69,0 s | 120 h | 1041 | 1172 / 34% / 17,4 s | 90 / 10,6 s / 1,7% | 291 | 22/51/3 | 0 |
| irma_falida | F3+F5+1 | confronto porta | Melancia | 67,8 s | 79 h | 1087 | 142 / 37% / 13,5 s | 192 / 7,9 s / 2,8% | 704 | 21/5/10 | 0 |
| mae_altar | 6+altar | confronto porta | Uva | 68,6 s | 72 h | 1053 | 274 / 36% / 23,9 s | 113 / 10,6 s / 3,3% | 293 | 30/13/4 | 0 |
| maternidade_coco | F1+8+6 | flagra em dupla | Morango | 64,6 s | 55 h | 1224 | 611 / 27% / 27,1 s | 77 / 10,8 s / 2,4% | 314 | 28/28/5 | 0 |
| princesa_trocada | F4+6+1 | confronto trono | Maçã | 66,9 s | 48 h | 1032 | 21 / 47% / 23,9 s | 93 / 5,2 s / 1,5% | 209 | 18/1/2 | 0 |
| duas_noivas | 10+9+1 | confronto 2 noivas | Pera | 68,7 s | 31 h | 182 (TRAVOU) | 146 / 36% / 15,4 s | 72 / 9,8 s / 3,9% | 254 | 3/2/1 | 0 |
| gemeo_secreto | F5+6+1 | flagra restaurante | Limão | 64,4 s | 24 h | 551 (~23/h) | 134 / 40% / 19,1 s | 91 / 10,5 s / 1,4% | 228 | 9/3/6 | YT 1 |
| plantao_secreto | F2+8+7 | grito close grávida | Maçã | 65,6 s | 7 h (provisório) | 941 (~134/h) | 122 / 38% / 17,0 s | 56 / 6,1 s / 2,5% | 270 | 23/0/1 | 0 |
| noivado_bolo | 4+1 | flagra com objeto (bolo) | Pêssego (H) | 67,9 s | recém | - | - | - | - | - | - |
Views nas 1as 24 h (YT/IG): gemeo_secreto 551/134 (19:50); duas_noivas 172/146 (12:50); maternidade_coco 1088/610 (12:50); princesa_trocada 912/20 (19:50).
CONCLUSÕES 30/12 19:55:
1. FAZER MAIS: bebê/maternidade segue nº 1 e destravou de novo o YT (plantao_secreto 941 em 7 h, ritmo de vídeo de 1.200+). Produção de hoje = babá que era a mãe do bebê adotado (8 + 6, tema de filme), com virada final "a patroa sempre soube".
2. TT: abertura GRITO EM CLOSE (plantao) deu 6,1 s no TT, contra 10-11 s das aberturas em dupla. No TT a 1ª cena precisa de 2 personagens se enfrentando. A produção de hoje volta a abrir com FLAGRA EM DUPLA + objeto (exame de DNA).
3. IG: só bebê/gêmeas passam de 600; os 3 últimos ficaram em 122-146 (entrega do IG fraca nesta semana); tempo médio 17-19 s, ok.
4. PARAR: casamento/noiva no centro (duas_noivas travou: 182 em 31 h). gemeo_secreto ficou no meio (551 em 24 h).
5. Comentários continuam ~0 (1 no YT do gemeo_secreto). Manter 1/2 com nomes curtos; HORÁRIO: 12:50 e 19:50 parecidos, revisar em ~4/1.
LIMPEZA 30/12 19:55: princesa_trocada fez 48 h com IG 21 views → APAGAR no IG, mas a Windsor recusou ("conta ligada pelo Instagram Login": só dá para apagar no app) → Levi apaga no app (media 18095489375696171). YT 1032 e FB 209 seguem. Demais com 48 h+ ≥100. duas_noivas faz 48 h em 31/12 12:54 (YT 182, IG 146, FB 254: acima de 100).
### ANÁLISE 30/12 12:55 (Windsor: TT (cache), IG, FB alcance; YT pela API via Zapier)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT | IG views / pulou / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| outra_era_eu | 9 | flagra em dupla | Melancia | 69,2 s | 168 h | 1313 | 436 / 36% / 22,3 s | 290 / 11,0 s / 2,0% | 193 | 22/13/12 | 0 |
| bebe_cha | 8+6 | flagra em dupla | Uva | 68,0 s | 137 h | 1299 | 777 / 34% / 18,7 s | 192 / 9,3 s / 1,9% | 246 | 35/37/13 | YT 2, IG 2 |
| gemea_noivo | F5+1+6 | confronto close | Maçã | 69,0 s | 113 h | 1040 | 1172 / 34% / 17,4 s | 90 / 10,6 s / 1,7% | 290 | 22/51/3 | 0 |
| irma_falida | F3+F5+1 | confronto porta | Melancia | 67,8 s | 72 h | 1084 | 142 / 37% / 13,5 s | 192 / 7,9 s / 2,8% | 704 | 21/5/10 | 0 |
| mae_altar | 6+altar | confronto porta | Uva | 68,6 s | 65 h | 1052 | 274 / 36% / 23,9 s | 112 / 10,6 s / 3,3% | 293 | 30/13/4 | 0 |
| maternidade_coco | F1+8+6 | flagra em dupla | Morango | 64,6 s | 48 h | 1223 (~25/h) | 611 / 27% / 27,1 s | 77 / 10,8 s / 2,4% | 313 | 28/28/5 | 0 |
| princesa_trocada | F4+6+1 | confronto trono | Maçã | 66,9 s | 41 h | 1028 (~25/h) | 21 / 41% / 25,2 s | 93 / 5,2 s / 1,5% | 209 | 18/1/2 | 0 |
| duas_noivas | 10+9+1 | confronto 2 noivas | Pera | 68,7 s | 24 h | 172 (~7/h, TRAVOU) | 146 / 36% / 15,4 s | 72 / 10,0 s / 3,9% | 254 | 3/2/1 | 0 |
| gemeo_secreto | F5+6+1 | flagra restaurante | Limão | 64,4 s | 17 h (provisório) | 438 (~26/h) | 129 / 39% / 19,7 s | 82 / 8,8 s / 1,7% | 226 | 6/3/4 | 0 |
| plantao_secreto | F2+8+7 | grito close grávida | Maçã | 65,6 s | recém | - | - | - | - | - | - |
Views nas 1as 24 h (YT/IG): duas_noivas 172/146 (12:50, pior desde 26/12); maternidade_coco 1088/610 (12:50); princesa_trocada 912/20 (19:50); mae_altar 950/274 (19:50).
Totais 30/12 12:55: YT canal 23.166 views (contagem do canal atrasa), 55 inscritos (+2 desde 29/12 12:55) | IG 36 seguidores, ~4.970 views nos 14 Reels desde 23/12 | FB ~4.620 de alcance nos 14 Reels desde 23/12 | TT 6 seguidores, ~2.820 views nos 20 vídeos desde 21/12, 2 comentários.
CONCLUSÕES 30/12 12:55:
1. FAZER MAIS: bebê/maternidade + segredo de família continua nº 1 (maternidade_coco 1223 YT em 48 h e o melhor IG). Postado hoje: plantao_secreto (parto). A produção de hoje NÃO é bebê de novo (já há 2 bebês na fila): é irmãos/família (nº 2) com tema de filme.
2. PARAR: casamento/noiva no centro (duas_noivas travou: 172 YT em 24 h, depois de mae_altar e princesa). bebe_porta tem casamento só de fundo; noivado_bolo é noivado → postar separados.
3. YT: o padrão segue binário (ou ~1000+, ou trava em 150-450). Os que travam repetem estrutura recente (casamento seguido, Coco, Parte 1/2). Variar o LUGAR e o tema a cada vídeo.
4. IG: só bebê e gêmeas/irmãs passam de 600; os 2 últimos ficaram em 129-146. TT continua 70-290 views e 8-11 s; comentários ~0 em tudo → reforçar pergunta com nome curto e polêmica clara.
5. HORÁRIO: 12:50 e 19:50 seguem parecidos (o resultado depende do vídeo); revisar em ~4/1.
LIMPEZA 30/12 12:55: com 48 h+: maternidade_coco (48 h) YT 1223, IG 611, FB 313; todos os antigos ≥100 em YT/IG/FB → nada apagado. princesa_trocada faz 48 h em 30/12 19:54 (IG 21 → deve ser APAGADO no IG às 19:50 se continuar <100); duas_noivas faz 48 h em 31/12 12:54 (YT 172, IG 146, FB 254).
### ANÁLISE 29/12 19:55 (Windsor: TT, IG, FB alcance (cache); YT pela API via Zapier)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT | IG views / pulou / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| outra_era_eu | 9 | flagra em dupla | Melancia | 69,2 s | 148 h | 1313 | 436 / 36% / 22,3 s | 290 / 11,0 s / 2,0% | 193 | 22/13/12 | 0 |
| bebe_cha | 8+6 | flagra em dupla | Uva | 68,0 s | 120 h | 1298 | 777 / 34% / 18,7 s | 190 / 9,4 s / 1,9% | 245 | 35/37/13 | YT 2, IG 2 |
| gemea_noivo | F5+1+6 | confronto close | Maçã | 69,0 s | 96 h | 1040 | 1172 / 34% / 17,4 s | 90 / 10,6 s / 1,7% | 290 | 22/51/3 | 0 |
| irma_falida | F3+F5+1 | confronto porta | Melancia | 67,8 s | 55 h | 1083 (~20/h) | 142 / 37% / 13,5 s | 192 / 7,9 s / 2,8% | 704 | 21/5/10 | 0 |
| mae_altar | 6+altar | confronto porta | Uva | 68,6 s | 48 h | 1052 (~22/h) | 274 / 36% / 23,9 s | 112 / 10,6 s / 3,3% | 293 | 30/13/4 | 0 |
| maternidade_coco | F1+8+6 | flagra em dupla | Morango | 64,6 s | 31 h | 1093 (~35/h) | 611 / 27% / 27,1 s | 74 / 10,8 s / 2,5% | 312 | 24/28/5 | 0 |
| princesa_trocada | F4+6+1 | confronto trono | Maçã | 66,9 s | 24 h | 912 (~38/h) | 20 / 44% / 25,2 s | 93 / 5,2 s / 1,6% | 208 | 14/1/2 | 0 |
| duas_noivas | 10+9+1 | confronto 2 noivas | Pera | 68,7 s | 7 h (provisório) | 135 (~19/h, TRAVOU) | 139 / 36% / 15,3 s | 58 / 10,0 s / 2,5% | 254 | 3/2/0 | 0 |
| gemeo_secreto | F5+6+1 | flagra restaurante | Limão | 64,4 s | recém | - | - | - | - | - | - |
Views nas 1as 24 h (YT/IG): princesa_trocada 912/20 (19:50); maternidade_coco 1088/610 (12:50); mae_altar 950/274 (19:50); irma_falida 622/141 (12:50).
CONCLUSÕES 29/12 19:55:
1. YT: duas_noivas TRAVOU (135 em 7 h), depois de 3 vídeos seguidos de noiva/casamento (mae_altar, princesa, duas_noivas). PARAR: casamento/noiva como tema principal em vídeos seguidos; alternar com bebê/gêmeos/irmãs.
2. FAZER MAIS: bebê + segredo de família (maternidade_coco segue o melhor IG; bebe_cha 1298). Produção 29/12 19:50 = bebê deixado na porta com bilhete pro noivo (enredo 8 + 1 + madrinha vilã), centrado no BEBÊ, não no casamento.
3. TT: realeza segue a pior retenção recente (5,2 s); bebê/flagra seguem 10-11 s. Comentários continuam ~0 em tudo.
4. IG: princesa_trocada recebeu só 20 views em 24 h (entrega travada no IG); maternidade 611. Não repetir realeza.
5. YOUTUBE: Buffer não publica mais YouTube automático no plano grátis; Metricool bateu cota; Zapier funcionou. Ordem nova: 12:50 Windsor, 19:50 Zapier.
LIMPEZA 29/12 19:55: com 48 h+: mae_altar (48 h) YT 1052, IG 274, FB 293; antigos ≥100 → nada apagado. maternidade_coco faz 48 h em 30/12 12:54 (YT 1093, IG 611, FB 312).
### ANÁLISE 29/12 12:55 (Windsor: TT (cache), IG, FB alcance (cache ~24 h); YT pela API via Zapier)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT | IG views / pulou / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| traicao_dentista (P1 1/2) | 1 | flagra celular | Maçã | 63,7 s | 189 h | 1219 | 1350 / 28% / 24,3 s | 120 / 8,9 s / 3,7% | 213 | 22/51/9 | IG 5 |
| outra_era_eu (1/2 nomes) | 9 | flagra em dupla | Melancia | 69,2 s | 141 h | 1313 | 436 / 36% / 22,3 s | 290 / 11,0 s / 2,0% | 193 | 22/13/12 | 0 |
| bebe_cha (1/2) | 8+6 | flagra em dupla | Uva | 68,0 s | 113 h | 1298 | 777 / 34% / 18,7 s | 190 / 9,4 s / 1,9% | 245 | 35/37/13 | YT 2, IG 2 |
| gemea_noivo (1/2) | F5+1+6 | confronto close | Maçã gêmeas | 69,0 s | 89 h | 1040 | 1172 / 34% / 17,4 s | 90 / 10,6 s / 1,7% | 290 | 22/51/3 | 0 |
| testamento_p1 (P1) | 6 | OBJETO | Pera | 69,0 s | 72 h | 286 | 195 / 41% / 15,7 s | 81 / 5,8 s / 1,7% | 518 | 2/6/0 | IG 1 |
| testamento_p2 (SIM/NÃO) | 6 | gancho + resumo | Pera | 69,9 s | 65 h | 220 | 157 / 47% / 9,7 s | 591 / 3,6 s / 0,5% | 207 | 4/4/4 | IG 1 |
| irma_falida (1/2 nomes) | F3+F5+1 | confronto em dupla na porta | Melancia | 67,8 s | 48 h | 999 (~21/h) | 142 / 37% / 13,5 s | 192 / 7,9 s / 2,8% | 704 | 21/5/10 | 0 |
| mae_altar (1/2 nomes) | 6 + altar | confronto em dupla na porta | Uva | 68,6 s | 41 h | 1050 (~26/h) | 274 / 36% / 23,9 s | 112 / 10,6 s / 3,3% | 293 | 30/13/4 | 0 |
| maternidade_coco (1/2 nomes) | F1+8+6 | flagra/confronto em dupla | Morango | 64,6 s | 24 h | 1088 (~45/h) | 610 / 27% / 27,1 s | 69 / 10,8 s / 2,6% | 309 | 24/28/4 | 0 |
| princesa_trocada (1/2 nomes) | F4+6+1 | confronto em dupla no trono | Maçã | 66,9 s | 17 h (provisório) | 906 (~53/h) | 16 / 50% / 23,2 s (cache) | 82 / 4,9 s / 0,9% | 208 | 14/1/2 | 0 |
| duas_noivas (1/2 nomes) | 10+9+1 | confronto em dupla (2 noivas) | Pera | 68,7 s | recém | - | - | - | - | - | - |
Views nas 1as 24 h (YT/IG): maternidade_coco 1088/610 (12:50, melhor 24 h desde 25/12); mae_altar 950/274 (19:50); irma_falida 622/141 (12:50); princesa_trocada ≥906 em 17 h (19:50); bebe_cha 1281/755.
Totais 29/12 12:55: YT 22.734 views no canal, 53 inscritos (+6 desde 28/12 19:55) | IG 36 seguidores, ~8.080 views nos 19 Reels desde 21/12 | FB ~5.590 de alcance nos 19 Reels desde 21/12 | TT ~2.620 views nos 18 vídeos desde 21/12, 2 comentários.
CONCLUSÕES 29/12 12:55:
1. FAZER MAIS: BEBÊ/maternidade + segredo + confronto em dupla (maternidade_coco: YT 1088 em 24 h e o MELHOR IG do canal, 27,1 s e só 27% pulando). Produção de hoje = F2 PARTO como gancho (único da lista ainda não testado) + bebê + fofoqueira vilã, com virada nova (o "traidor" era enfermeiro escondido).
2. Confronto em dupla segue o padrão mais seguro no YT: 5 dos 6 últimos passaram de 900 (irma_falida 999, mae_altar 1050, maternidade 1088, princesa 906 em 17 h).
3. TT: realeza/trono (princesa_trocada) teve 4,9 s de tempo médio, quase o pior do canal: no TT o que segura é 1ª fala que se entende sem contexto (bebê, noiva, traição); evitar abrir com mundo de fantasia que precisa explicar.
4. PARAR: PARTE 1/PARTE 2 (testamento_p2 segue o pior tempo do TT, 3,6 s).
5. HORÁRIO: 12:50 (maternidade 1088) e 19:50 (mae_altar 950, princesa 906 em 17 h) parecidos; manter até ~4/1 (2 semanas).
LIMPEZA 29/12 12:55: com 48 h+: irma_falida (48 h) YT 999, IG 142, FB 704; todos os antigos ≥100 em YT/IG/FB → nada apagado. mae_altar faz 48 h em 29/12 19:52 (YT 1050, IG 274, FB 293).
### ANÁLISE 28/12 19:55 (Windsor: TT, IG, FB alcance; YT pela API via Zapier)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT | IG views / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| traicao_dentista (P1 1/2) | 1 | flagra celular | Maçã | 63,7 s | 172 h | 1219 | 1350 / 24,3 s | 120 / 8,9 s / 3,7% | 213 | 22/51/9 | IG 5 |
| outra_era_eu (1/2 nomes) | 9 | flagra em dupla | Melancia | 69,2 s | 124 h | 1313 | 436 / 22,3 s | 290 / 11,0 s / 2,0% | 193 | 22/13/12 | 0 |
| bebe_cha (1/2) | 8+6 | flagra em dupla | Uva | 68,0 s | 96 h | 1298 | 777 / 18,7 s | 187 / 9,5 s / 2,0% | 245 | 35/37/13 | YT 2, IG 2 |
| gemea_noivo (1/2) | F5+1+6 | confronto close | Maçã gêmeas | 69,0 s | 72 h | 1040 | 1172 / 17,4 s | 90 / 10,6 s / 1,7% | 290 | 22/51/3 | 0 |
| testamento_p1 (P1) | 6 | OBJETO | Pera | 69,0 s | 55 h | 286 | 195 / 15,7 s | 81 / 5,8 s / 1,7% | 518 | 2/6/0 | IG 1 |
| testamento_p2 (SIM/NÃO) | 6 | gancho + resumo | Pera | 69,9 s | 48 h | 211 | 157 / 9,7 s | 572 / 3,6 s / 0,5% | 207 | 3/4/4 | IG 1 |
| irma_falida (1/2 nomes) | F3+F5+1 | confronto em dupla na porta | Melancia | 67,8 s | 31 h | 797 (~26/h) | 142 / 13,5 s | 192 / 7,9 s / 2,8% | 703 | 20/5/10 | 0 |
| mae_altar (1/2 nomes) | 6 + altar | confronto em dupla na porta | Uva | 68,6 s | 24 h | 950 | 274 / 23,9 s | 103 / 11,3 s / 3,6% | 293 | 28/13/4 | 0 |
| maternidade_coco (1/2 nomes) | F1+8+6 | flagra/confronto em dupla | Morango | 64,6 s | 7 h (provisório) | 614 (~88/h) | 377 / 26,0 s | 57 / 10,9 s / 3,4% | 282 | 18/11/1 | 0 |
| princesa_trocada (1/2 nomes) | F4+6+1 | confronto em dupla no trono | Maçã | 66,9 s | recém | - | - | - | - | - | - |
Views nas 1as 24 h (YT/IG): mae_altar 950/274 (19:50); irma_falida 622/141 (12:50); maternidade_coco ≥614/≥377 em 7 h (12:50); testamento_p2 204/157; gemea_noivo ~900/~1150; bebe_cha 1281/755.
Totais 28/12 19:55: YT 20.349 views no canal (contagem do canal atrasada), 47 inscritos | IG ~7.800 views nos 18 Reels desde 21/12 | FB ~5.200 de alcance nos 18 Reels desde 21/12 | TT ~2.600 views nos 17 vídeos desde 21/12, 2 comentários.
CONCLUSÕES 28/12 19:55:
1. FAZER MAIS: bebê/segredo de família com 2 personagens se enfrentando na 1ª fala (maternidade_coco: melhor ritmo do YT e melhor tempo médio do IG do canal em 7 h). Próximas produções: alternar bebê/segredo com gêmeos/irmãos (os 2 primeiros do ranking), sempre com virada nova.
2. HORÁRIO: o 12:50 pela Windsor destravou desta vez (maternidade_coco 614 em 7 h) → a diferença 19:50 x 12:50 de antes era do vídeo, não do horário/serviço. Manter 12:50 e 19:50 até fechar 2 semanas (~4/1).
3. FAZER MAIS: abertura confronto em dupla (4 dos 5 últimos acima de 600 no YT); mudar o LUGAR a cada vídeo (porta, trono, salão, restaurante).
4. PARAR: PARTE 1/PARTE 2 (testamento_p2: TT 572 views e 3,6 s, pior tempo do canal).
5. YouTube: o Buffer passou a contar o upload da Windsor na janela de 24 h; reserva = Metricool.
LIMPEZA 28/12 19:55: com 48 h+: testamento_p2 (48 h) YT 211, IG 157, FB 207; todos os antigos ≥100 em YT/IG/FB → nada apagado. irma_falida faz 48 h em 29/12 12:52 (YT 797, IG 142, FB 703).
### ANÁLISE 28/12 12:55 (Windsor: TT, IG, FB alcance; YT pela API via Zapier)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT | IG views / pulou / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| traicao_dentista (P1 1/2) | 1 | flagra celular | Maçã | 63,7 s | 165 h | 1219 | 1350 / 28% / 24,3 s | 120 / 8,9 s / 3,7% | 213 | 22/51/9 | IG 5 |
| outra_era_eu (1/2 nomes) | 9 | flagra em dupla | Melancia | 69,2 s | 117 h | 1311 | 436 / 36% / 22,3 s | 290 / 11,0 s / 2,0% | 193 | 22/13/12 | 0 |
| bebe_cha (1/2) | 8+6 | flagra em dupla | Uva | 68,0 s | 89 h | 1298 | 777 / 34% / 18,7 s | 187 / 9,5 s / 2,0% | 245 | 35/37/13 | YT 2, IG 2 |
| gemea_noivo (1/2) | F5+1+6 | confronto close | Maçã gêmeas | 69,0 s | 65 h | 1037 | 1172 / 34% / 17,4 s | 90 / 10,6 s / 1,7% | 290 | 22/51/3 | 0 |
| testamento_p1 (P1 1/2) | 6 | OBJETO | Pera | 69,0 s | 48 h | 286 | 195 / 41% / 15,7 s | 81 / 5,8 s / 1,7% | 518 | 2/6/0 | IG 1 |
| testamento_p2 (SIM/NÃO) | 6 | gancho + resumo | Pera | 69,9 s | 41 h | 204 | 157 / 47% / 9,7 s | 528 / 3,5 s / 0,5% | 207 | 2/4/3 | IG 1 |
| irma_falida (1/2 nomes) | F3+F5+1 | confronto em dupla na porta | Melancia | 67,8 s | 24 h | 622 (~26/h) | 141 / 37% / 13,6 s | 187 / 8,3 s / 3,0% | 700 | 18/5/10 | 0 |
| mae_altar (1/2 nomes) | 6 + altar | confronto em dupla na porta | Uva | 68,6 s | 17 h (provisório) | 945 (~56/h) | 248 / 36% / 23,2 s | 79 / 11,5 s / 3,5% | 288 | 28/11/2 | 0 |
| maternidade_coco (1/2 nomes) | F1+8+6 | flagra/confronto em dupla | Morango | 64,6 s | recém | - | - | - | - | - | - |
Views nas 1as 24 h (YT/IG): irma_falida 622/141 (12:50); mae_altar ≥945/≥248 em 17 h (19:50); testamento_p2 204/157; testamento_p1 284/194; gemea_noivo ~900/~1150; bebe_cha 1281/755.
Totais 28/12 12:55: YT 20.349 views no canal, 46 inscritos (+5 em 1 dia) | IG 35 seguidores, ~7.400 views nos 17 Reels desde 21/12 | FB 7 seguidores, ~4.900 de alcance nos 17 Reels desde 21/12 | TT ~2.500 views nos 16 vídeos desde 21/12, 2 comentários.
CONCLUSÕES 28/12 12:55:
1. FAZER MAIS: abertura CONFRONTO EM DUPLA NA PORTA (a 1ª fala é uma acusação cara a cara: "VOCÊ?! ..."). mae_altar = melhor tempo médio do TT (11,5 s) e 2º melhor do IG (23,2 s); irma_falida destravou no YT (311 → 622). Manter em todos os próximos, variando lugar (porta, igreja, salão).
2. FAZER MAIS: trama de FILME com noiva/casamento + segredo de família (mae_altar 945 em 17 h no YT). Produção 28/12 = 2 noivas no mesmo dia com o mesmo noivo (enredo 10 + 9), elenco sem nenhuma fruta da princesa_trocada.
3. HORÁRIO (provisório, 8 dias): 19:50 pelo Buffer destravou no YT 5 de 7 (vinganca, bebe_cha, gemea, traicao_p2, mae_altar); 12:50 pela Windsor 2 de 8. Pode ser horário ou serviço: em ~6 dias (regra das 2 semanas) testar 1 upload 12:50 pelo Buffer se a janela de 24 h deixar.
4. PARAR: PARTE 1/PARTE 2 (testamento_p2: o TT mostrou para 528 pessoas e o tempo médio foi 3,5 s, o pior do canal).
5. FB: queda pra pobreza/irmãs deu o maior alcance do FB (700), mas o FB não decide.
LIMPEZA 28/12 12:55: com 48 h+: testamento_p1 (48 h) YT 286, IG 195, FB 518; todos os antigos ≥100 em YT/IG/FB → nada apagado. testamento_p2 faz 48 h em 28/12 19:53 (YT 204, IG 157, FB 207).
### ANÁLISE 27/12 19:55 (Windsor: TT, IG, FB alcance; YT pela API via Zapier)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT | IG views / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| traicao_dentista (P1 1/2) | 1 | flagra celular | Maçã | 63,7 s | 148 h | 1219 | 1346 / 24,3 s | 120 / 8,9 s / 3,7% | 212 | 22/51/9 | IG 5 |
| outra_era_eu (1/2 nomes) | 9 | flagra em dupla | Melancia | 69,2 s | 100 h | 1311 | 436 / 22,3 s | 290 / 11,0 s / 2,0% | 192 | 22/13/12 | 0 |
| bebe_cha (1/2) | 8+6 | flagra em dupla | Uva | 68,0 s | 72 h | 1298 | 777 / 18,7 s | 186 / 9,6 s / 2,0% | 243 | 35/37/13 | YT 2, IG 2 |
| tres_namorados (1/2) | 9 inv. | OBJETO | Coco | 68,2 s | 55 h | 263 | 122 / 14,7 s | 146 / 6,4 s / 1,1% | 608 | 5/2/4 | 0 |
| gemea_noivo (1/2) | F5+1+6 | confronto close | Maçã gêmeas | 69,0 s | 48 h | 1037 | 1172 / 17,4 s | 90 / 10,6 s / 1,7% | 286 | 22/51/3 | 0 |
| testamento_p1 (P1 1/2) | 6 | OBJETO | Pera | 69,0 s | 31 h | 284 | 195 / 15,7 s | 81 / 5,8 s / 1,7% | 517 | 2/6/0 | IG 1 |
| testamento_p2 (SIM/NÃO) | 6 | gancho + resumo | Pera | 69,9 s | 24 h | 197 | 157 / 9,7 s | 220 / 3,1 s / 0,8% | 206 | 2/4/3 | IG 1 |
| irma_falida (1/2 nomes) | F3+F5+1 | confronto em dupla na porta | Melancia | 67,8 s | 7 h (provisório) | 311 (~44/h, travando) | 133 / 13,3 s | 98 / 11,4 s / 4,7% (MELHOR do canal) | 411 | 12/4/7 | 0 |
| mae_altar (1/2 nomes) | 6 + altar | confronto em dupla na porta | Uva | 68,6 s | recém | 0 | 0 | - | 0 | - | - |
Views nas 1as 24 h (YT/IG): testamento_p2 197/157; testamento_p1 284/194; gemea_noivo ~900/~1150; bebe_cha 1281/755.
Totais 27/12 19:55: YT 18.610 views no canal (contagem do canal atrasada), 41 inscritos | IG ~7.140 views nos 16 Reels desde 21/12 | FB ~4.270 de alcance nos 16 Reels desde 21/12 | TT ~1.900 views nos 15 vídeos desde 21/12, 2 comentários.
CONCLUSÕES 27/12 19:55:
1. TT: abertura confronto em dupla na porta (irma_falida) deu o MELHOR tempo médio (11,4 s) e a melhor % até o fim (4,7%) do canal. FAZER MAIS: 1ª fala = acusação cara a cara entre 2 personagens.
2. YT: irma_falida travou (311 em 7 h) mesmo sem fruta repetida. Padrão por horário/serviço (provisório, 1 semana): uploads das 19:50 pelo Buffer destravaram 4 de 6 (vinganca, bebe_cha, gemea, traicao_p2); uploads das 12:50 pela Windsor só 2 de 7 (traicao, outra_era_eu). Conferir em ~1 semana se o 19:50 é mesmo melhor (regra das 2 semanas para mudar horário).
3. PARAR: PARTE 1/PARTE 2 (testamento_p2 TT 3,1 s, pior tempo do canal) — confirmado.
4. FB: alcance subiu nos 2 últimos dias (irma_falida 411 em 7 h, testamento_p1 517), mas não decide.
5. Teste novo (produção 27/12 19:50): enredo F4 REALEZA (nunca usado) + 6 herdeira trocada + 1 triângulo, abertura flagra/confronto em dupla na sala do trono.
LIMPEZA 27/12 19:55: com 48 h+: gemea_noivo (48 h) YT 1037, IG 1172, FB 286; todos os antigos ≥100 em YT/IG/FB → nada apagado. testamento_p1 faz 48 h em 28/12 12:54 (YT 284, IG 195, FB 517).
### ANÁLISE 27/12 12:55 (Windsor: TT e IG cache ~1 dia, FB alcance; YT pela API via Zapier)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT | IG views / pulou / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| traicao_dentista (P1 1/2) | 1 | flagra celular | Maçã | 63,7 s | 141 h | 1219 | 1346 / 28% / 24,3 s | 120 / 9,0 s / 3,7% | 212 | 22/51/9 | IG 5 |
| outra_era_eu (1/2 nomes) | 9 | flagra em dupla | Melancia | 69,2 s | 93 h | 1311 | 436 / 36% / 22,3 s | 290 / 11,0 s / 2,0% | 192 | 22/13/12 | 0 |
| bebe_cha (1/2) | 8+6 | flagra em dupla | Uva | 68,0 s | 65 h | 1298 | 776 / 34% / 18,7 s | 186 / 9,7 s / 2,0% | 243 | 35/37/13 | YT 2, IG 2 |
| tres_namorados (1/2) | 9 inv. | OBJETO | Coco | 68,2 s | 48 h | 263 | 122 / 38% / 14,7 s | 146 / 6,4 s / 1,1% | 608 | 5/2/4 | 0 |
| gemea_noivo (1/2) | F5+1+6 | confronto close | Maçã gêmeas | 69,0 s | 41 h | 1036 | 1172 / 34% / 17,4 s | 90 / 10,6 s / 1,7% | 286 | 22/51/3 | 0 |
| testamento_p1 (P1 1/2) | 6 | OBJETO (testamento) | Pera | 69,0 s | 24 h | 284 (~12/h) | 194 / 40% / 15,9 s | 79 / 5,9 s / 1,8% | 515 | 2/6/0 | IG 1 |
| testamento_p2 (SIM/NÃO) | 6 | gancho grito + resumo | Pera | 69,9 s | 17 h (provisório) | 192 | 153 / 47% / 9,5 s | 56 / 3,4 s / 0% | 206 | 2/4/2 | IG 1 |
| irma_falida (1/2) | F3+F5+1 | confronto em dupla na porta | Melancia | 67,8 s | recém | - | - | - | - | - | - |
Views nas 1as 24 h (YT/IG): testamento_p1 284/194 (fraco); gemea_noivo ~900/~1150; bebe_cha 1281/755.
Totais 27/12 12:55: YT 18.610 views no canal, 40 inscritos | IG 34 seguidores, ~7.000 views nos 15 Reels desde 21/12 | FB 6 seguidores, ~3.860 de alcance nos 15 Reels desde 21/12 | TT ~1.630 views nos 14 vídeos desde 21/12 (cache), 2 comentários.
CONCLUSÕES 27/12 12:55:
1. PARAR: PARTE 1/PARTE 2. Pela 3ª série seguida a P2 rendeu menos que a P1 e a P1 rendeu menos que os vídeos fechados (testamento_p1 284 YT em 24 h; P2 192 e TT 3,4 s, pior tempo do canal). Comentários: só 1 no IG em cada. Vídeos FECHADOS com "1 (nome) ou 2 (nome)" daqui pra frente.
2. PARAR: abertura OBJETO (4ª vez fraca no YT/TT). Só o FB gosta (testamento_p1 515, tres_namorados 608), e o FB não decide.
3. FAZER MAIS: 1ª cena = 2 parentes/rivais se enfrentando cara a cara (gemea 1036/1172, bebe_cha 1298, outra_era_eu 1311). Por isso a irma_falida foi postada agora e a produção de hoje (mae_altar) abre com confronto em dupla na porta.
4. Segredo de família funciona COMBINADO com traição/rival na cena (gemea, bebe_cha), não sozinho (testamento).
LIMPEZA 27/12 12:55: com 48 h+: tres_namorados (48 h) YT 263, IG 122, FB 608 → nada apagado; demais antigos ≥100. gemea_noivo faz 48 h em 27/12 19:53 (YT 1036, IG 1172, FB 286).
### ANÁLISE 26/12 19:55 (Windsor: TT cache, IG, FB alcance (cache 7 h); YT pela API via Zapier)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT | IG views / pulou / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| outra_era_eu (1/2 nomes) | 9 | flagra em dupla | Melancia | 69,2 s | 79 h | 1311 | 436 / 36% / 22,3 s | 290 / 11,0 s / 2,0% | 192 | 22/13/12 | 0 |
| troca_par | 2 | flagra piscina | Maçã (Coco) | 67,8 s | 72 h | 338 | 135 / 43% / 18,6 s | 173 / 9,9 s / 3,6% | 215 | 4/2/10 | 0 |
| fofoca_foto (SIM/NÃO) | 7 | OBJETO | Morango (Coco) | 63,9 s | 55 h | 310 | 651 / 37% / 17,0 s | 91 / 9,7 s / 3,0% | 348 | 1/28/3 | 0 |
| bebe_cha (1/2) | 8+6 | flagra em dupla | Uva | 68,0 s | 48 h | 1294 | 773 / 33% / 18,7 s | 184 / 9,8 s / 2,0% | 243 | 35/37/13 | 4 |
| tres_namorados (1/2) | 9 inv. | OBJETO | Coco | 68,2 s | 31 h | 260 | 122 / 38% / 14,7 s | 146 / 6,4 s / 1,1% | 608 | 5/2/4 | 0 |
| gemea_noivo (1/2) | F5+1+6 | confronto close | Maçã gêmeas | 69,0 s | 24 h | 901 | 1169 / 34% / 17,3 s | 87 / 10,7 s / 1,8% | 286 | 21/51/3 | 0 |
| testamento_p1 (P1 1/2) | 6 | OBJETO (testamento) | Pera | 69,0 s | 7 h (provisório) | 86 (~12/h) | 169 / 42% / 14,6 s | 66 / 6,8 s / 2,1% | 483 | 1/4/0 | 0 |
| testamento_p2 (SIM/NÃO) | 6 | gancho grito + resumo | Pera | 69,9 s | recém | 0 | 0 | 0 | 0 | - | - |
Views nas 1as 24 h (YT/IG): gemea_noivo ~900/~1150; bebe_cha 1281/755; tres_namorados 259/122.
CONCLUSÕES 26/12 19:55:
1. PARAR: abertura OBJETO sozinho (carta/celular/testamento). Os 3 vídeos que abriram com objeto travaram no YT: fofoca_foto 310, tres_namorados 260, testamento_p1 86 em 7 h; e têm os piores tempos no TT (6,4-6,8 s). Só o FB gosta (348-608).
2. FAZER MAIS: 1ª cena = 2 personagens da MESMA FAMÍLIA se enfrentando (flagra em dupla ou confronto): outra_era_eu 1311, bebe_cha 1294, traicao 1217, gemea 901/IG 1169. Próximo: irma_falida (irmãs, confronto na porta).
3. PARTE 1 não trouxe comentários (testamento_p1: 0 até agora) e caiu: preferir vídeo FECHADO com "quem errou mais? 1 (nome) ou 2 (nome)" até a P2 provar o contrário.
4. Sem Coco em destaque (mantido).
LIMPEZA 26/12 19:55: com 48 h+: bebe_cha (48 h) YT 1294, IG 773, FB 243; demais antigos ≥100 → nada apagado. tres_namorados faz 48 h em 27/12 12:54 (YT 260, IG 122, FB 608).
### ANÁLISE 26/12 12:55 (Windsor: TT, IG, FB alcance; YT pela API via Zapier)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT | IG views / pulou / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. | 1as 24 h (YT/IG) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| traicao_dentista (P1 1/2) | 1 | flagra celular | Maçã | 63,7 s | 120 h | 1217 | 1346 / 28% / 24,3 s | 120 / 9,0 s / 3,7% | 212 | 22/51/9 | IG 5 | ~1100/~1300 |
| outra_era_eu (1/2 nomes) | 9 | flagra em dupla | Melancia | 69,2 s | 72 h | 1311 | 436 / 36% / 22,3 s | 290 / 11,0 s / 2,0% | 192 | 22/13/12 | 0 | 1053/434 |
| troca_par (1/2 nomes) | 2 | flagra piscina | Maçã (Coco) | 67,8 s | 65 h | 338 | 135 / 42% / 18,8 s | 173 / 9,9 s / 3,6% | 215 | 4/2/10 | 0 | 262/130 |
| fofoca_foto (SIM/NÃO) | 7 | objeto | Morango (Coco) | 63,9 s | 48 h | 311 | 651 / 37% / 17,0 s | 91 / 9,7 s / 3,0% | 348 | 1/28/3 | 0 | 269/639 |
| bebe_cha (1/2 "quem errou mais?") | 8+6 | flagra em dupla | Uva | 68,0 s | 41 h | 1294 | 773 / 33% / 18,7 s | 183 / 9,8 s / 2,0% | 243 | 35/37/13 | YT 2, IG 2 | 1281/755 |
| tres_namorados (1/2 nomes) | 9 inv. | objeto (celular) | Coco | 68,2 s | 24 h | 259 (travou) | 122 / 38% / 14,7 s | 144 / 6,5 s / 1,1% | 608 | 5/2/4 | 0 | 259/122 |
| gemea_noivo (1/2 nomes) | F5+1+6 | grito/confronto close | Maçã gêmeas | 69,0 s | 17 h (provisório) | 895 (~53/h) | 1149 / 32% / 17,7 s | 75 / 11,4 s / 2,1% | 280 | 21/49/2 | 0 | - |
| testamento_p1 (P1 1/2) | 6 | objeto (testamento) | Pera | 69,0 s | recém | - | - | - | - | - | - | - |
Totais 26/12 12:55: YT 17.265 views no canal, 40 inscritos | IG ~6.650 views só nos 13 Reels desde 21/12 (~11.900 no total) | FB 3.341 de alcance nos 13 Reels desde 21/12 | TT 1.470 views nos 12 vídeos desde 21/12, 2 comentários.
CONCLUSÕES 26/12 12:55:
1. FAZER MAIS: família/irmãs/segredo + traição com 2 personagens se enfrentando logo na 1ª fala (gemea_noivo: IG 1149 em 17 h, TT 11,4 s = melhor tempo médio). Próximo vídeo novo depois da P2 = F5 rivalidade entre irmãs de novo (outra virada) ou F3 queda para a pobreza (não testado).
2. PARAR: COCO em destaque (confirmado pela 4ª vez: tres_namorados YT 259 / IG 122 com Coco protagonista; todos os sem Coco passam de 800 no YT). Coco só como figurante ou bebê.
3. Abertura GRITO/CONFRONTO em close voltou a funcionar no IG e no TT quando é entre 2 parentes (gemea); objeto sozinho (tres_namorados) é o pior no TT (6,5 s). Flagra em dupla continua a mais segura.
4. FB: alcance subiu (tres_namorados 608, fofoca 348): abertura objeto/celular puxa no FB, mas o FB não decide.
5. Comentários seguem baixos (bebe_cha 4 no total): testando PARTE 1 "comenta 1 ou 2" com o testamento.
### ANÁLISE 25/12 19:55 (Windsor: TT cache, IG, FB alcance; YT pela API via Zapier)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT | IG views / pulou / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. | 1as 24 h (YT/IG) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| traicao_dentista (P1 1/2) | 1 | flagra celular | Maçã | 63,7 s | 103 h | 1216 | 1344 / 28% / 24,3 s | 120 / 9,0 s / 3,7% | 211 | 22/51/9 | IG 4 | ~1100/~1300 |
| vinganca_altar (SIM/NÃO) | 5+1 | flash-forward | Laranja | 67,5 s | 72 h | 847 | 128 / 50% / 14,5 s | 72 / 9,2 s / 3,9% | 203 | 12/1/2 | 0 | 736/~125 |
| outra_era_eu (1/2 nomes) | 9 | flagra em dupla | Melancia | 69,2 s | 55 h | 1311 | 435 / 36% / 22,4 s | 290 / 11,0 s / 2,0% | 192 | 22/13/12 | 0 | 1053/434 |
| troca_par (1/2 nomes) | 2 | flagra piscina | Maçã (Coco) | 67,8 s | 48 h | 325 | 130 / 42% / 19,1 s | 173 / 9,9 s / 3,6% | 215 | 6/2/10 | 0 | 262/130 |
| fofoca_foto (SIM/NÃO) | 7 | objeto (celular na rua) | Morango (Coco) | 63,9 s | 31 h | 278 | 650 / 37% / 17,0 s | 91 / 9,7 s / 3,0% | 348 | 1/28/3 | 0 | 269/639 |
| bebe_cha (1/2 "quem errou mais?") | 8+6 | flagra em dupla | Uva | 68,0 s | 24 h | 1281 | 755 / 32% / 19,0 s | 176 / 10,1 s / 1,8% | 243 | 35/38/13 | YT 1, IG 1 | 1281/755 |
| tres_namorados (1/2 nomes) | 9 inv. | objeto (celular no quarto) | Coco | 68,2 s | 7 h (provisório) | 227 (~32/h) | 118 / 36% / 15,3 s | 82 / 7,7 s / 2,0% | 415 | 5/2/3 | 0 | - |
| gemea_noivo (1/2 nomes) | F5+1+6 | grito/confronto close | Maçã gêmeas | 69,0 s | recém | - | - | - | - | - | - | - |
Totais 25/12 19:55: YT ~17.000 views no canal | IG ~10.900 views | FB ~2.880 de alcance nos 12 Reels desde 21/12 | TT ~2.200 views (cache), 1 comentário.
CONCLUSÕES 25/12 19:55:
1. FAZER MAIS: segredo de família / bebê / quem é parente de quem (enredo 8+6) é o novo nº 1: bebe_cha fez 1281 no YT e 755 no IG em 24 h, as melhores 24 h desde 21/12. Próximo vídeo novo = enredo 6 puro (testamento + filha secreta), elenco sem Coco.
2. PARAR: COCO em destaque. Os 3 vídeos com Coco protagonista/galã logo depois de outro com Coco travaram no YT (troca_par 325, fofoca_foto 278, tres_namorados 227 em 7 h); os sem Coco passaram de 800-1300. Provisório, mas evitar Coco nos próximos 2-3 vídeos.
3. ABERTURA OBJETO: boa no FB (fofoca_foto 348, tres_namorados 415 = os 2 maiores alcances do FB) e no IG, fraca no TT (7,7-9,7 s). Flagra em dupla continua a melhor nas 4 redes.
4. TT: tempo médio ainda 8-11 s; nenhum passou de 11 s. Seguir testando revelação na 1ª fala + cenas de 2 s.
5. Comentários: "quem errou mais? 1 (nome) ou 2 (nome)" trouxe 1 coment. no YT e 1 no IG (bebe_cha); testar de novo PARTE 1 com "escolhe o final 1 ou 2" (última P1 foi 21/12; traicao_dentista P1 teve 4 coment. no IG = recorde).
### ANÁLISE 25/12 12:55 (Windsor: TT cache, IG, FB alcance; YT pela API via Zapier)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT | IG views / pulou / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| traicao_dentista (P1 1/2) | 1 | flagra celular | Maçã | 63,7 s | 96 h | 1216 (parado) | 1344 / 28% / 24,3 s | 119 / 9,0 s / 3,8% | 211 | 22/51/9 | IG 4 |
| vinganca_altar (SIM/NÃO) | 5+1 | flash-forward | Laranja | 67,5 s | 65 h | 847 (736 nas 1as 24 h) | 128 / 50% / 14,5 s | 72 / 9,2 s / 3,9% | 203 | 12/1/2 | 0 |
| outra_era_eu (1/2 nomes) | 9 | flagra em dupla | Melancia | 69,2 s | 48 h | 1308 (1053 nas 1as 24 h) | 435 / 36% / 22,4 s | 290 / 11,0 s / 2,0% | 191 | 22/13/12 | 0 |
| troca_par (1/2 nomes) | 2 | flagra piscina | Maçã | 67,8 s | 41 h | 310 (262 nas 1as 24 h) | 130 / 42% / 19,1 s | 173 / 9,9 s / 3,6% | 215 | 6/2/10 | 0 |
| fofoca_foto (SIM/NÃO) | 7 | objeto (celular na rua) | Morango | 63,9 s | 24 h | 269 (1as 24 h; travou) | 639 / 36% / 17,1 s | 90 / 9,5 s / 3,2% | 348 | 1/28/3 | 0 |
| bebe_cha (1/2 "quem errou mais?") | 8+6 | flagra em dupla (chá revelação) | Uva | 68,0 s | 17 h (provisório) | 1262 (~74/h) | 279 / 31% / 17,9 s | 124 / 10,2 s / 1,9% | 243 | 35/8/9 | YT 1 |
| tres_namorados (1/2 nomes) | 9 inv. | objeto (celular no quarto) | Coco | 68,2 s | recém | - | - | - | - | - | - |
Totais 25/12 12:55: YT 16.882 views no canal, 38 inscritos (+12 desde 24/12 19:55) | IG ~10.670 views | FB ~2.450 de alcance nos 11 Reels desde 21/12 | TT ~1.940 views (cache), 1 comentário.
CONCLUSÕES 25/12 12:55:
1. FAZER MAIS: elenco 100% novo em relação ao vídeo anterior + flagra em dupla + família (bebê/DNA/noiva). bebe_cha (nenhuma fruta repetida) destravou o YT: 1262 em 17 h depois de 2 travados (troca_par 310, fofoca_foto 269), e deu 12 inscritos novos.
2. FAZER MAIS: segredo de família/bebê (enredo 8+6) entra no topo; pergunta "quem errou mais? 1 (nome) ou 2 (nome)" trouxe o 1º comentário no YT desde 20/12.
3. IG: abertura com objeto/fofoca (fofoca_foto 639) e flagra em dupla (bebe_cha 31% pulando) seguram; flash-forward segue o pior (50%). PARAR flash-forward.
4. TT: todos os recentes ficam em 9-11 s de tempo médio e 2-4% até o fim; nenhum passa de 11 s. Testar 1ª revelação ainda mais cedo (≤5 s) e cenas de 2 s no miolo.
5. PARAR: repetir qualquer fruta do vídeo postado imediatamente antes (os 2 travados no YT tinham Coco/Abacaxi repetidos).
### ANÁLISE 24/12 19:55 (Windsor: TT cache, IG, FB alcance; YT pela API via Zapier)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT | IG views / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| traicao_dentista (P1 1/2) | 1 | flagra celular | Maçã | 63,7 s | 79 h | 1216 (parado) | 1344 / 24,3 s | 119 / 9,0 s / 3,8% | 211 | 22/51/9 | IG 4 |
| traicao_dentista_p2 | 10 | flash-forward + resumo | Melancia | 64,7 s | 74 h | 1170 (parado) | 169 / 14,5 s | 95 / 5,3 s / 1,5% | 204 | 16/7/5 | IG 1 |
| reality_noiva_p2 | 3 | flash-forward + anel | Uva | 67,1 s | 55 h | 243 | 133 / 8,9 s | 97 / 10,7 s / 4,1% | 204 | 4/0/2 | TT 1, IG 1 |
| vinganca_altar (SIM/NÃO) | 5+1 | flash-forward confronto | Laranja | 67,5 s | 48 h | 846 (736 nas 1as 24 h) | 128 / 14,5 s | 72 / 9,2 s / 3,9% | 203 | 12/1/2 | 0 |
| outra_era_eu (1/2 nomes) | 9 | flagra em dupla | Melancia | 69,2 s | 31 h | 1053 (1053 nas 1as 24 h) | 434 / 22,2 s | 290 / 11,0 s / 2,0% | 191 | 18/13/12 | 0 |
| troca_par (1/2 nomes) | 2 | flagra piscina | Maçã | 67,8 s | 24 h | 262 (1as 24 h; travou) | 130 / 19,1 s | 167 / 10,6 s / 4,0% | 214 | 3/2/10 | 0 |
| fofoca_foto (SIM/NÃO) | 7 | objeto (celular na rua) | Morango | 63,9 s | 7 h (provisório) | 242 (travando) | 185 / 23,4 s | 64 / 7,2 s / 1,2% | 328 | 1/7/2 | 0 |
| bebe_cha (1/2 nomes) | 8+6 | flagra em dupla | Uva | 68,0 s | recém | - | - | - | - | - | - |
Totais 24/12 19:55: YT 14.947 views no canal, 26 inscritos | IG ~9.950 views | FB ~200-330 por Reel | TT ~1.810 views (cache), 1 comentário.
CONCLUSÕES 24/12 19:55:
1. FAZER MAIS: enredo 9 / traição com flagra em dupla na 1ª fala e final "1 (nome) ou 2 (nome)": segue o único formato bom nas 3 redes ao mesmo tempo.
2. YT: 3 dos últimos 4 travaram em ~250 (reality_p2, troca_par, fofoca_foto). Os 2 últimos travados tinham o COCO no elenco logo depois de outro vídeo com Coco (vinganca → troca_par → fofoca_foto). PARAR: repetir qualquer fruta do vídeo anterior; por isso hoje foi postado o bebe_cha (elenco 100% novo) no lugar do tres_namorados (Coco/Pera de novo).
3. IG/FB: abertura OBJETO (fofoca_foto) segurou bem no IG (23,4 s) e deu o maior alcance do FB (328); no TT abertura objeto é fraca (7,2 s). FLAGRA continua a melhor no TT.
4. TT: flagra + confronto em grupo = 10,6-11,0 s; % até o fim 2-4%: manter 62-68 s e cortar falas do miolo.
5. Comentários ainda ~0: testando "quem errou mais? 1 (nome) ou 2 (nome)" (bebe_cha, noivado_bolo).
### ANÁLISE 24/12 12:58 (Windsor por vídeo: TT cache, IG, FB alcance; YT pela API via Zapier)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT (views/h) | IG views / pulou 3 s / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| traicao_dentista (P1 1/2) | 1 | flagra celular | Maçã | 63,7 s | 72 h | 1216 (parado) | 1343 / 28% / 24,4 s | 119 / 9,0 s / 3,8% | 211 | 22/51/9 | IG 4 |
| traicao_dentista_p2 | 10 | flash-forward + resumo | Melancia | 64,7 s | 67 h | 1170 (parado) | 169 / 47% / 14,5 s | 95 / 5,3 s / 1,5% | 204 | 16/7/5 | IG 1 |
| reality_noiva_p2 (SIM/NÃO) | 3 | flash-forward + anel | Uva | 67,1 s | 48 h | 240 | 133 / 55% / 8,9 s | 97 / 10,7 s / 4,1% | 204 | 4/0/2 | TT 1, IG 1 |
| vinganca_altar (SIM/NÃO) | 5+1 | flash-forward confronto | Laranja | 67,5 s | 41 h | 802 (~20/h; 736 nas 1as 24 h) | 128 / 50% / 14,5 s | 72 / 9,2 s / 3,9% | 203 | 12/1/2 | 0 |
| outra_era_eu (1/2 nomes) | 9 | flagra em dupla (loja de noivas) | Melancia | 69,2 s | 24 h | 1053 (1019 nas 1as 7 h = 1as 24 h 1053) | 429 / 35% / 22,6 s | 280 / 11,7 s / 2,2% | 191 | 18/12/12 | 0 |
| troca_par (1/2 nomes) | 2 | flagra/confronto piscina | Maçã | 67,8 s | 17 h (provisório) | 230 (~14/h, travou) | 130 / 42% / 19,1 s | 128 / 10,0 s / 3,1% | 212 | 2/2/9 | 0 |
| fofoca_foto (SIM/NÃO) | 7 | objeto (celular na rua) | Morango | 63,9 s | recém | - | - | - | - | - | - |
Totais 24/12 12:58: YT 14.663 views no canal, 26 inscritos | IG ~9.750 views (20 Reels) | FB ~200 de alcance por Reel | TT 1.671 views (19 vídeos, cache), 1 comentário no total.
CONCLUSÕES 24/12 12:58:
1. FAZER MAIS: enredo 9 (traídos descobrem juntos, noiva/casamento, abertura FLAGRA com 2 personagens, final 1/2 com nomes) = melhor vídeo do canal nas 3 redes em 24 h; TT 280 (2x o 2º).
2. YT é tudo ou nada nas primeiras horas: ou ~1.000 nas 7 primeiras horas, ou trava em ~230 (reality_p2, troca_par). Os 2 que travaram repetiam elenco/par recente (troca_par = Maçã/Coco/Abacaxi já vistos; reality_p2 = mesma Uva/Abacaxi da P1). PARAR: repetir par/protagonista de vídeos dos últimos 3 dias; elenco novo de verdade a cada vídeo.
3. PARAR: flash-forward (IG 47-55% pulando) e Parte 2 (P2 sempre pior que a P1 em todas as redes). Vídeo fechado com pergunta 1/2.
4. TT: abertura flagra dá 10-12 s; % até o fim segue 2-4% → cortar miolo, manter 62-67 s.
5. Comentários ~0 em tudo: testar pergunta "quem errou mais? 1 (nome) ou 2 (nome)" (culpa dividida entre vilão e mocinho).
### ANÁLISE 23/12 19:55 (Windsor por vídeo: TT cache, IG, YT, FB alcance)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT (views/h) | IG views / pulou 3 s / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| traicao_dentista (P1 1/2) | 1 | flagra celular | Maçã | 63,7 s | 52 h | 1216 (parou; 1155 nas 1as 24 h) | 1342 / 28% / 24,4 s | 119 / 9,0 s / 3,8% | 211 | 22/51/9 | IG 4 |
| traicao_dentista_p2 | 10 | flash-forward + resumo | Melancia | 64,7 s | 47 h | 1170 | 168 / 47% / 14,5 s | 95 / 5,3 s / 1,5% | 204 | 16/7/5 | IG 1 |
| reality_noiva (P1 1/2) | 3 | grito/confronto | Uva | 66,0 s | 48 h | 2 → APAGADO | 144 / 40% / 14,7 s | 130 / 10,7 s / 4,5% | 218 | 0/1/9 | IG 1, FB 1 |
| reality_noiva_p2 (SIM/NÃO) | 3 | flash-forward + anel | Uva | 67,1 s | 31 h | 233 (parou) | 132 / 55% / 9,0 s | 97 / 10,7 s / 4,1% | 202 | 3/0/2 | TT 1, IG 1 |
| vinganca_altar (SIM/NÃO) | 5+1 | flash-forward confronto | Laranja | 67,5 s | 24 h | 736 (~31/h; 736 nas 1as 24 h) | 127 / 49% / 14,6 s | 70 / 8,5 s / 3,0% | 202 | 12/1/1 | 0 |
| outra_era_eu (1/2 nomes) | 9 | flagra em dupla (loja de noivas) | Melancia | 69,2 s | 7 h (provisório) | 1019 (~145/h) | 252 / 37% / 22,7 s | 105 / 12,5 s / 2,5% | 188 | 18/8/7 | 0 |
| troca_par (1/2 nomes) | 2 | flagra/confronto piscina | Maçã | 67,8 s | recém | - | - | - | - | - | - |
Totais 23/12 19:55: YT ~14.600 views nos Shorts no ar, 25 inscritos | IG ~9.500 views | FB ~200 por Reel | TT 1.365 views (18 vídeos, cache), 1 comentário.
CONCLUSÕES 23/12 19:55:
1. FAZER MAIS: enredo 9 "a outra era eu" e variações (traídos se unem contra o traidor, casamento/noiva, abertura FLAGRA, final "1 (nome) ou 2 (nome)"): o melhor começo do canal em YT, IG e TT ao mesmo tempo.
2. PARAR: flash-forward (todas as aberturas flash-forward ficaram em 47-55% pulando no IG e ≤8,5 s no TT) e Parte 2 (reality_p2 parou em 233 no YT).
3. TT: 12,5 s de tempo médio com abertura flagra; mas só 2,5% até o fim em 69 s → manter 62-68 s e cortar falas do miolo.
4. Comentários continuam quase 0: manter pergunta com NOMES e pista 👀; testar pergunta mais polêmica ("quem devia perdoar?").
5. YT: um vídeo travado (reality_noiva) não volta: apagado na LIMPEZA de 48 h.
### ANÁLISE 23/12 12:55 (Windsor por vídeo: TT (cache de ~1 dia), IG, YT, FB alcance)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT (views/h) | IG views / pulou 3 s / tempo médio | TT views / tempo médio / até o fim | FB alcance | curt. (YT/IG/TT) | coment. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| traicao_dentista (P1 1/2) | 1 | flagra celular | Maçã | 63,7 s | 48 h | 1216 (~25/h; 1155 nas 1as 24 h) | 1342 / 28% / 24,4 s | 118 / 9,1 s / 3,8% | 211 | 22/51/9 | IG 4 |
| traicao_dentista_p2 | 10 | flash-forward + resumo | Melancia | 64,7 s | 43 h | 1121 (~26/h) | 168 / 47% / 14,5 s | 95 / 5,3 s / 1,5% | 204 | 14/7/5 | IG 1 |
| reality_noiva (P1 1/2) | 3 | grito/confronto | Uva | 66,0 s | 41 h | 2 (travado) | 144 / 40% / 14,7 s | 130 / 10,7 s / 4,5% | 217 | 0/1/9 | IG 1, FB 1 |
| reality_noiva_p2 (SIM/NÃO) | 3 | flash-forward + anel | Uva | 67,1 s | 24 h | 215 (parou: 205 em 7 h) | 132 / 55% / 9,0 s | 88 / 10,9 s / 4,5% | 202 | 3/0/2 | TT 1, IG 1 |
| vinganca_altar (SIM/NÃO) | 5+1 | flash-forward confronto | Laranja | 67,5 s | 17 h (provisório) | 625 (~37/h) | 124 / 49,5% / 14,1 s | 67 / 8,2 s / 3,1% | 202 | 12/1/1 | 0 |
| outra_era_eu (1/2) | 9 | flagra em dupla | Melancia | 69,2 s | recém | - | - | - | - | - | - |
| antigos 19-20/12 (sogra etc., proibidos) | - | - | - | 66-88 s | 48 h+ | 1173-1559 | 137-1368 (sogra_madrugada subiu p/ 1299 e sogra_colar p/ 1006 no IG depois de 48 h) | 61-107 / 3-9 s | ~200 | - | YT morango 1 |
Totais 23/12 12:55: YT ~13.400 views nos Shorts no ar, 25 inscritos | IG ~9.180 views, 4 seguidores | FB ~200 de alcance por Reel, 5 seguidores | TT 1.245 views (17 vídeos, cache), 1 comentário.
CONCLUSÕES 23/12 12:55:
1. FAZER MAIS: família traição (1, 5, 9, 10) com noiva/casamento: é o que o YT distribui (vinganca 625 em 17 h, mesmo ritmo da traição P1).
2. PARAR: abertura FLASH-FORWARD. Todas as aberturas flash-forward tiveram 47-55% pulando nos 3 s no IG (traicao_p2 47%, vinganca 49,5%, reality_p2 55%) contra 28% da abertura FLAGRA (traicao_dentista). Abrir com FLAGRA/objeto/confronto acontecendo agora, não com cena do futuro.
3. COMENTÁRIOS: a pergunta "1 ou 2" com os NOMES (traicao_dentista: 4 no IG) comenta mais que SIM/NÃO (vinganca 0, reality_p2 1). Manter fim "Comenta 1 (nome) ou 2 (nome)".
4. TikTok: melhores tempos (10,7-10,9 s, 4,5% até o fim) são do reality, com confronto em grupo e várias vozes; 62-68 s.
5. IG entrega tarde: vídeos antigos passaram de 1.000 depois de 48 h; não julgar IG antes de 48 h.
### ANÁLISE 22/12 19:58 (Windsor por vídeo: TT, IG, YT; YT conferido na API via Zapier; FB não consultado: alcance fixo ~200 por Reel, não decide)
| Vídeo | enredo | abertura | protag. | dur. | idade | YT (views/h) | IG views / pulou 3 s / tempo médio | TT views / tempo médio / até o fim | curt. (YT/IG/TT) | coment. |
|---|---|---|---|---|---|---|---|---|---|---|
| traicao_dentista (P1 1/2) | 1 | flagra celular | Maçã | 63,7 s | 31 h | 1147 (~37/h; 1155 em 24 h) | 1341 / 28% / 24,4 s | 118 / 9,1 s / 3,8% | 19/51/9 | IG 4 |
| traicao_dentista_p2 | 10 | flash-forward + resumo | Melancia | 64,7 s | 26 h | 1109 (~43/h) | 168 / 47% / 14,5 s | 95 / 5,3 s / 1,5% | 14/7/5 | IG 1 |
| reality_noiva (P1 votação) | 3 | grito/confronto | Uva | 66,0 s | 24 h | 2 (travado) | 144 / 40% / 14,7 s | 126 / 10,3 s / 4,7% | 0/1/9 | IG 1, FB 1 |
| reality_noiva_p2 (SIM/NÃO) | 3 | flash-forward + anel | Uva | 67,1 s | 7 h (provisório) | 205 (~29/h) | 127 / 55% / 8,2 s | 62 / 10,0 s / 3,3% | 3/0/1 | TT 1 (1º do TT), IG 1 |
| vinganca_altar (SIM/NÃO) | 5+1 | flash-forward confronto | Laranja | 67,5 s | recém | 0 | 0 | - | - | - |
| antigos 19-20/12 | sogra etc. | - | - | 66-88 s | 48 h+ | 1172-1559 | 137-1368 | 61-107 / 3-9 s | - | YT morango 1 |
Totais TT: 16 vídeos, 1.348 views, 1 comentário. IG: traição (as 2 cópias) = 2.666 de ~6.500 views do IG.
CONCLUSÕES 22/12 19:58:
1. FAZER MAIS: traição/triângulo e variações (9 "a outra era eu", 10 mesmo jantar, 5 vingança) com abertura FLAGRA de 2 personagens: é o que mais segura no IG (28% pulam) e mais comenta.
2. PARAR: Parte 2. As duas P2 renderam 1/8 a 1/10 da P1 no IG e a P2 do reality teve o pior "pulou nos 3 s" (55%). Histórias FECHADAS com pergunta de 2 opções no fim ("quem é a vítima? 1 ou 2" / SIM ou NÃO).
3. TikTok: melhores tempos médios (9-10 s, 3,3-4,7% até o fim) são os de 63-67 s com punch e confronto logo no início; manter 62-68 s. 1º comentário veio com pergunta SIM/NÃO direta: manter pergunta curta no fim e na legenda.
4. YOUTUBE: mínimo 3 h entre uploads (todos os travados foram enviados ≤2 h depois de outro). Com 12:50/19:50 isso fica resolvido; P2 do reality (7 h depois do anterior) já está distribuindo.
5. FB entrega ~200 de alcance fixo para qualquer Reel: não decide nada; YT e IG decidem.
### Métricas TT 21/12 21:00 (produção 20:50; Windsor por vídeo)
traicao_dentista 75 views / 8,5 s / 4,1% até o fim (segue o melhor); traicao_dentista_p2 = TT 7721863206213406004: 60 views / 4,7 s / 1,3% (P2 segura menos: o resumo inicial pode estar fazendo sair; na reality_noiva_p2 o resumo veio DEPOIS do gancho do anel); reality_noiva 20 views / 1,0 s em ~1 h (cedo); sogra_casamento 0 no TT. Comentários no TT: 0 em todos.
### Métricas 21/12 19:55 (YT API via Zapier)
YT: traicao_dentista P1 641 views/19 curt. em ~7 h (acelerou: 219→641), P2 c6-rDnPqZn4 296/9 em 2 h (bom ritmo); sogra_casamento 1082; morango 1554, marmita 1315, heranca 1252, uva 1228, natal 1183, chefe 1170, pudim 1125; gerente 4, madrugada 1, colar 1, LONGO 0. Comentários: 1 no total no YT. Status todos públicos/stats visíveis. LIMPEZA: sogra_gerente faz 48 h no YT às 20:55 (Metricool) → julgar às 22:50 junto com IG/FB.
### Métricas TT 21/12 18:00 (produção 17:50; Windsor por vídeo)
traicao_dentista (63,7 s, 1º com punch + 62-70 s): 69 views, tempo médio 9,1 s, 4,6% até o fim = MELHOR taxa de conclusão do canal no TT (antes 0-3,4%), mas 0 comentários e 1 curtida. Vídeos de 83-88 s: 0-1% até o fim. Conclusão: manter 62-66 s; o desafio agora é COMENTÁRIO. Obs.: a produção das 17:50 fez primeiro um reality (reality_mansao) e descartou porque a execução extra das 17:33 já tinha posto o reality_noiva (mesmo tema e elenco); trocou pelo enredo 7 (fofoca_foto). Antes de renderizar, faça git pull e confira "Próximos" de novo.
### Métricas 21/12 17:55 (YT API via Zapier)
YT: traicao_dentista (Parte 1, REGRA MÁXIMA) 219 views/4 curt. em 5 h (bem abaixo do ritmo de sogra_pudim 817 em 5 h e sogra_casamento 658 em 7 h); sogra_casamento 1009 (passou de mil); morango 1554, marmita 1314, heranca 1253, uva 1228, natal 1183, chefe 1170, pudim 1125; gerente 4, madrugada 1, colar 1, LONGO 0. Comentários seguem 1 no total (nenhum no 'final 1 ou 2'). Cedo (<24 h) para concluir; P2 (c6-rDnPqZn4) subiu 17:53.
### Métricas 21/12 14:10 (execução extra fora do horário; YT API via Zapier)
YT: traicao_dentista 54 views em 1h15 (0 curt.); sogra_casamento 927 (voltou a crescer: 697→927); heranca 1249; demais estáveis; sogra_gerente 4, sogra_madrugada 1, sogra_colar 1, LONGO sogra_ep1 0. Todos com status público/embeddable/stats OK. TT traicao confirmado (id 7721785975881403669), métricas ainda 0 no Buffer (atualiza em ~24 h).
Obs. 14:10: esta tarefa disparou às 14:08 fora do horário; o slot das 12:50 já estava postado, então NÃO postou nada (Reserva guardada para 17:50 se a produção das 15:50 falhar). A 'longo produção' das 6:10 FALHOU por limite de uso do Claude (10:52): sem longo na fila para as 16:10.
### Métricas 21/12 12:55 (YT API via Zapier)
YT: morango 1549/21 (1 coment.), marmita 1313/26, heranca 1239/22, uva 1229/30, natal 1181/20, chefe 1172/18, sogra_pudim 1133/20, sogra_casamento 697/19 (parou de crescer: 658→697 em 6 h), sogra_gerente 4, sogra_madrugada 1, sogra_colar 1, LONGO sogra_ep1 0 (confirmado travado). traicao_dentista recém-subido (Windsor 12:53). Medir na próxima se o 1º vídeo da REGRA MÁXIMA destrava o YT.
### ANÁLISE 21/12 05:55 (produção; YT API via Zapier, TT Windsor por vídeo)
| Vídeo | YT views/curt. | TT views / tempo médio / até o fim |
|---|---|---|
| morango_sogra (33 s) | 1550 / 21 | 0 |
| marmita (2D) | 1311 / 26 | 5 / 6,1 s / 0% |
| heranca_horta (71 s) | 1239 / 22 | 102 / 9,2 s / 3,4% |
| uva_garconete (66 s) | 1224 / 30 | 107 / 6,5 s / 2,1% |
| natal_presente (82 s) | 1178 / 20 | 71 / 3,4 s / 1,2% |
| sogra_pudim (88 s) | 1131 / 21 | 32 / 10,3 s / 0% |
| chefe_estagiario (82 s) | 1051 / 17 | 66 / 9,2 s / 1,2% |
| sogra_casamento (84 s, elenco/capa nova) | 658 / 14 em 7 h | 0 (recém) |
| sogra_madrugada / sogra_colar / sogra_gerente | 1 / 1 / 4 | 68 / 19 / 72 |
| LONGO sogra_ep1 | 0 | 17 / 18,1 s |
CONCLUSÕES 21/12:
1. O YouTube VOLTOU a distribuir assim que mudou elenco e capa (sogra_casamento 658 em 7 h, depois de 3 uploads seguidos da mesma sogra Pêssego com ~0). Confirma: repetição de personagem/layout trava a distribuição. Elenco e capa novos em TODO vídeo.
2. TikTok continua 3-10 s de tempo médio e 0 comentários. Os vídeos de hoje são os primeiros com punch + 62-70 s: medir.
3. Ainda 1 comentário no total (YT morango). Teste de hoje: PARTE 1 com "escolhe o final 1 ou 2".
4. Pesquisa 21/12: novelas de frutas seguem no padrão barraco + romance + traição (Moranguete/Abacatudo; matérias CNN Brasil, O Povo); microdramas verticais seguem crescendo (Meio & Mensagem, Exame). Enredo nº 1 (traição/triângulo) ainda não tinha sido usado pelo canal.
### ANÁLISE TIKTOK 21/12 00:30 (pedido do Levi: "por que o TikTok não está dando certo, aplique uma melhoria")
Dados Windsor por vídeo: 12 vídeos, 0 seguidores, 21 curtidas no total, 0 comentários, 0 compartilhamentos. Views: 0-107 (heranca 102, uva 107, gerente 72, natal 71, madrugada 67, chefe 66, pudim 32, colar 19, longo 17).
- NÃO é shadowban: 94-100% das views vêm do "Para Você". O TikTok mostra cada vídeo para um teste de ~20-100 pessoas e PARA de distribuir porque elas saem na hora.
- O problema é RETENÇÃO NOS PRIMEIROS SEGUNDOS: tempo médio assistido 3,4-10 s em vídeos de 70-88 s (5-12%); 0-3,5% assistem até o fim. natal_presente: 3,4 s (pior). Quanto mais longo o vídeo (83-88 s), pior a conclusão (0%).
- Causas prováveis: (1) abertura quase PARADA: personagem 3D em pé falando com câmera fixa (zoom de só 7%), enquanto as novelinhas virais têm movimento e corte rápido; (2) vídeos longos demais para conta nova (83-88 s); (3) nada que faça comentar (0 comentários em tudo); (4) perfil vazio (sem bio, 0 seguidores, conta pessoal, não comercial).
MELHORIAS APLICADAS:
1. engine.js (21/12): "PUNCH" de câmera: na cena 0 e em toda cena com tremer:true (ou "punch": true no json) a câmera entra 22% mais perto em 0,35 s com tremida e continua empurrando. Testado: o 1º segundo agora tem movimento forte. Use "punch": true também nas revelações; "punch": false desliga.
2. Duração alvo nova: 62-70 s (acima de 1 min pelo Creator Rewards, mas sem passar de 70 s). Cenas de 2-3 s, primeira revelação até 8 s.
3. 1ª fala = a frase mais chocante da história, já com legenda grande, sem selo "PARTE"/apresentação antes.
4. Legenda no TikTok (postagem): curta, ≤150 caracteres = pergunta que divide + "Parte 2? 👇" + 4 hashtags (#novelinha #novelinhadefrutas #frutasfalantes #fyp). O título do TikTok (metadata.tiktok.title) = a frase do gancho.
5. Enredos copiados dos que viralizam (seção abaixo) e PARTE 1 / PARTE 2 em sequência para dar motivo de seguir.
O QUE SÓ O LEVI PODE FAZER (avisado 21/12): no app do TikTok, pôr foto de perfil e bio ("Novelinhas de frutas 🍓 Parte 2 todo dia"), e responder/fixar comentários quando aparecerem.
Medir: tempo médio assistido no TT dos vídeos com punch (a partir da produção de 21/12) contra 3,4-10 s de antes. Meta: >15 s e >5% até o fim.
### TENDÊNCIAS DE FORA (pedido do Levi 24/12: "analise conteúdos lá de fora que bombaram, e seja o primeiro a postar aqui, no sentido do que já fazemos")
REGRA: a cada ~3 vídeos, pelo menos 1 adapta uma tendência de FORA (EUA, Tailândia, França, Espanha, China) que ainda não virou moda no Brasil. Antes de criar, rode 1-2 buscas (WebSearch "AI fruit drama viral", "fruit drama TikTok trend", "microdrama trending plot") para atualizar esta lista. Recontar com nossas frutas, sem copiar falas, personagens ou nomes de conta. Anotar "tendência de fora nº X" na linha do vídeo.
Pesquisa 24/12 (fontes: slice.video/research/ai-fruit-drama-trend; virlo.ai/agents/ai-fruit-video-3cfgp2; nationthailand.com 40068802; tinselmag.com fruit infidelity; Wikipedia Fruit Love Island; koreatimes 20260911 microdramas):
- Lá fora (568 roteiros analisados pela Slice, out-nov/2026): traição 35%, comédia 20%, triângulo 16%, traição da melhor amiga 15%, rico x pobre 7%, mansão/villa 6%, gravidez/bebê secreto 5%; 28% em episódios numerados; 71% em 3D de desenho (o nosso estilo). Espanhol e francês são os que mais fazem; inglês pouco.
- Casos que bombaram: morango traidor Parte 2 com 24 mi de views (12 partes); "L'île de la Skibidi Tentafruit" (França) até 9 mi por episódio; Fruit Love Island 300 mi de views e 3 mi de seguidores em 9 dias (TikTok removeu os episódios em 28/03); @strawbella.ai 3,9 mi no IG (05/12); gancho "Socorro, eu vou estourar!" (fruta em trabalho de parto) com 17,6 mi.
- Tendências de fora para trazer primeiro (em ordem):
  F1. BEBÊ QUE NASCE DE OUTRA FRUTA (Tailândia: "morango dá à luz um bebê berinjela"; o público discute se o pai sabia): parto/maternidade + "de quem é?" + revelação. → maternidade_coco (24/12).
  F2. PARTO COMO GANCHO ("Socorro, vou estourar!"): abrir com a fruta grávida em pânico/chegando na maternidade.
  F3. QUEDA PARA A POBREZA DE UM DIA PRO OUTRO (rica esnobe perde tudo, cartão recusado, vai morar com quem humilhava) — gancho com acusação ou pobreza.
  F4. DRAMA DA REALEZA (rei/rainha/princesa fruta, herdeiro trocado, casamento arranjado no palácio).
  F5. RIVALIDADE ENTRE IRMÃS (a irmã rouba o noivo/a herança/a festa).
  F6. BEBÊ-FRUTA ASMR/cuidando do bebê (fofo, cresce em 2026; usar como cena final ou série leve).
  Evitar: o que derrubou a Fruit Love Island (assédio, violência contra mulher, conteúdo sexual).
### TEMAS QUE MAIS DÃO VIEWS NA INTERNET (pesquisa 21/12; pedido do Levi: "pegue temas da internet que mais dão views e copie as ideias, não faça invenções, só mude a lógica") — VALE PARA CURTOS E LONGOS
NÃO INVENTAR tema novo: pegue um destes enredos que já viralizaram e só mude personagens, cenário e a lógica da virada. Não copiar roteiro/falas de ninguém palavra por palavra.
Base: novelinhas de frutas virais (Fruit Love Island do @ai.cinema021: 300 mi de views, ~10 mi por episódio, 3 mi de seguidores em 9 dias; Moranguete x Abacatudo; contas ia.frutas, historiasdivinhas.ofc, frutinhas.ia12, noveladasfrutass1) e microdramas verticais que bombam no Brasil ("A Vida Secreta do Meu Marido Bilionário": 300 mi de views em menos de 1 mês; TeleKwai, Globo).
Enredos campeões, em ordem de uso:
1. TRAIÇÃO / triângulo amoroso: casal de frutas, um trai com o(a) melhor amigo(a) ou com a irmã; flagra no celular/festa; barraco; vingança. (o nº 1 das novelinhas de frutas)
2. TROCA DE PAR: a mocinha larga o namorado pelo galã problemático (estilo Moranguete deixa o namorado pelo Abacatudo) → fofoca → barraco → arrependimento.
3. REALITY NA MANSÃO (formato de reality de namoro, SEM usar nome de programa real): frutas solteiras numa casa, desafios, casais se formando, "a casa da tentação", nova participante que chega pra separar casal, e o PÚBLICO VOTA nos comentários quem entra/sai. Série de episódios.
4. MARIDO/NAMORADO BILIONÁRIO SECRETO: humilhado por ser pobre pela família da noiva, ele era o dono de tudo.
5. VINGANÇA depois da traição: a traída volta rica/linda/poderosa e dá a volta por cima.
6. SEGREDO DE FAMÍLIA: filho que não é do marido, irmãs trocadas, herança/testamento surpresa.
7. FOFOQUEIRA VILÃ (banana fofoqueira): espalha mentira, separa casal, é desmascarada no fim.
8. GRÁVIDA/BEBÊ-FRUTA: "o bebê é de quem?" (sem nada sexual explícito).
9. (21/12) "A OUTRA ERA EU": a traída descobre que ela é que era a amante; as duas se unem contra o traidor (variação do nº 1 que divide o público: "quem é a vítima?").
11. (24/12, tendências de FORA, ver seção acima) F1 bebê que nasce de outra fruta, F2 parto como gancho, F3 queda para a pobreza, F4 realeza, F5 rivalidade entre irmãs.
10. (21/12) MESMO JANTAR/MESMO DIA: o traidor marca as duas no mesmo lugar e hora sem saber que elas se conhecem (variação do nº 1/5, ótimo para "escolhe o final").
Formato que viraliza: gancho nos 3 primeiros segundos (entendível sem som, com legenda); apresentação do casal → conflito/traição → barraco → reviravolta → GANCHO "parte 2"; uma virada forte no meio e final rápido; papéis mudam (a banana pode ser galã num vídeo e vilã no outro); legenda "Segue para a parte 2" e "De que casal você é? Comenta 🍓 ou 🍌"; enquete de votação; lição de moral curta no fim (TeleKwai).
EVITAR (fez a Fruit Love Island ser removida do TikTok): violência contra mulher, assédio, cenas sexuais, racismo. Brigar, gritar, jogar água/bolo, flagrar e humilhar com palavras pode.
Produção: a cada vídeo, escreva em "Próximos" de qual enredo nº veio ("enredo 1 traição") para a postagem medir qual dá mais views.
### DIREÇÃO DO LEVI 21/12 PARA OS CURTOS TAMBÉM ("faça tudo isso, e nos vídeos curtos sempre. Melhore cada dia mais")
- Todo curto (61-90 s) segue a mesma direção dos longos (ver "Longos - DIREÇÃO DO LEVI 21/12"): trama com cara de FILME recontada com frutas (gêmeas trocadas, milionário disfarçado, noiva abandonada que volta rica, Cinderela moderna, vingança, testamento surpresa, contrato que vira amor, filho perdido, julgamento que vira etc.), sem copiar filme específico.
- Ritmo de filme comprimido: flash-forward do clímax nos 3 primeiros segundos → 2 viradas (~25 s e ~50 s) → reviravolta final.
- FEITO PARA COMENTAR: pergunta que divide opinião ("Ela devia perdoar? Comenta SIM ou NÃO"), "escolhe o final: 1 ou 2" com PARTE 2 seguindo o mais votado, vilão que dá raiva, pista escondida ("quem percebeu o detalhe? 👀"), título e legenda com pergunta.
- MELHORAR TODO DIA: a cada produção, leia as métricas mais recentes desta seção e mude pelo menos 1 coisa em relação ao último vídeo com base no que foi melhor/pior (abertura, tema, capa, duração, pergunta final). Anote na linha do vídeo em "Próximos" o que foi testado ("teste: ...") para a postagem medir.
### (HISTÓRICO, substituído pela REGRA MÁXIMA de 21/12) REGRAS 20/12 21h
Ver gerador3d/FORMATO.md "REGRAS DE VARIEDADE E CAPA". Resumo: capa própria em todo vídeo (momento da revelação + 3-6 palavras grandes); abertura nunca igual às 3 anteriores (flagra, flash-forward, objeto misterioso; close gritando no máx. 1 a cada 3); cenário/cor de fundo e protagonista diferentes a cada vídeo; temas em rodízio (máx. 2 sogras seguidas; traição/flagra, segredo de família/DNA, dinheiro/vizinha); ~2 em cada 5 em PARTE 1/PARTE 2 com cliffhanger; título no topo sem fade (corrigido no engine.js).
Diagnóstico: natal_presente, sogra_pudim, sogra_madrugada, sogra_colar e sogra_casamento abriram com close da sogra de óculos brava em fundo rosa e o mesmo layout; no perfil pareciam o mesmo vídeo. A regra "cena 1 = fala de conflito em close" (19/12) virou fórmula repetida: agora é só 1 das 4 aberturas.
### Métricas 20/12 22:58 (YT API via Zapier)
YT: morango 1544/21, marmita 1305/26, natal_presente 1175/20, uva 1146/25, sogra_pudim 1116/21, heranca 1083/16, chefe 1043/17, sogra_gerente 4. ALERTA CONFIRMADO: sogra_madrugada (Buffer 17:52) 0 views em 5 h e LONGO sogra_ep1 (Zapier 16:14) 0 views em 6,5 h, ambos públicos, processados, stats visíveis, embeddable true. sogra_colar (Make) estava com stats escondidas: corrigido. Os 5 últimos uploads de 'sogra' pararam de receber distribuição no YT depois do sogra_pudim (12:56): provável que o YouTube esteja segurando conteúdo repetitivo (mesma sogra/mesmo layout) e/ou uploads muito próximos. Produção: variar tema/elenco (sogra_casamento já é elenco novo). Conferir dwK8f6SysVo (capa nova, elenco novo) na próxima.
### Métricas 20/12 19:55 (YT API via Zapier)
YT: morango 1543/21, marmita 1305/26, natal_presente 1170/20, uva 1146/25, sogra_pudim 1113/21 (7 h), heranca 1055/16, chefe 1027/17, sogra_gerente 4. ALERTA: sogra_madrugada (Buffer 17:52) 0 views em 2 h e LONGO sogra_ep1 0 views em 3,5 h (ambos públicos e processados): mesmo padrão do sogra_gerente. Pode ser atraso da contagem; se seguirem ~0 na próxima, suspeitar de distribuição travada (2 uploads em <2 h: Zapier 16:14 longo + Buffer 17:52). sogra_colar recém-subido (Make).
### Métricas 20/12 17:55 (YT API via Zapier)
YT: morango 1534/21, marmita 1305/26, natal_presente 1170/20 (10 h), uva 1146/25, heranca 1055/16, chefe 1027/17, sogra_pudim 817/19 em 5 h (melhor começo do canal: tema sogra Pêssego x Limão confirma), sogra_gerente 3, LONGO sogra_ep1 0 em 1,5 h (pode ser atraso da contagem; conferir 19:50). Total YT Shorts ~9.050.
### Métricas 20/12 12:55 (YT API via Zapier)
YT: morango 1516/21 (1 coment.), marmita 1295/26, uva 1148/25, heranca 1035/15, natal_presente 671/21 em 5 h (bom começo: melhor que o chefe em 9 h), chefe 647/17, sogra_gerente 3. Sem mudança nas conclusões; IG/FB/TT não consultados nesta rodada.
### Métricas 20/12 07:55 (acumulado; YT API via Zapier, IG/FB/TT Windsor cache)
| # | Vídeo | YT views/curt. | IG views/curt./tempo médio | FB alcance | TT views/curt. | Total |
|---|---|---|---|---|---|---|
| 1 | morango_sogra (33 s) | 1513 / 20 | 1360 / 32 / 12,6 s | 258 | 0 | 3131 |
| 2 | uva_garconete (66 s) | 1146 / 25 | 139 / 4 / 18,2 s | 195 | 107 / 7 | 1587 |
| 3 | heranca_horta (71 s) | 1033 / 15 | 212 / 3 / 17,7 s | 196 | 72 / 0 | 1513 |
| 4 | marmita (2D, 40 s) | 984 / 26 | 220 / 4 / 27,4 s | 203 | 5 / 1 | 1412 |
| 5 | chefe_estagiario (82 s) | 610 / 13 | 130 / 2 / 5,4 s | 213 | 30 / 1 | 983 |
| 6 | sogra_gerente (71 s) | 2 / 0 | 231 / 2 / 18,3 s | 200 | 67 / 3 | 500 |
Totais: YT 5288 views (canal 8 inscritos), IG 2292 views (3 seguidores), FB 1267 de alcance (1 seguidor; Windsor dá post_video_views 0, usar alcance), TT 281 views (0-1 seguidor). Comentários: 1 (YT morango). Compartilhamentos 0, salvamentos 0 (TT 1 favorito no uva).
Leitura: sem mudança nas conclusões de 20/12 05:55. Sogra/família lidera; YT é o motor; abertura com narração (chefe) é a pior no IG.
### ANÁLISE 20/12 05:55 (YT API via Zapier; TT e IG pela Windsor, por vídeo)
| Vídeo | YT views/curt. | IG views / pulou nos 3 s / tempo médio | TT views / tempo médio / até o fim |
|---|---|---|---|
| morango_sogra (33 s) | 1509 / 20 | 1358 / 28% / 12,6 s | 0 (curto, TT não entrega) |
| uva_garconete (66 s) | 1147 / 25 | 138 / 32% / 18,2 s | 107 / 6,5 s / 2,1% |
| heranca_horta (71 s) | 1031 / 15 | 170 / 47% / 16,6 s | 71 / 8,3 s / 3,1% |
| marmita (2D, 40 s) | 979 / 17 | 220 / 35% / 27,4 s | 5 |
| chefe_estagiario (82 s) | 558 / 12 (em 7 h) | 130 / 61% / 5,4 s | 26 / 8,6 s / 0% |
| sogra_gerente (71 s) | 2 (!) | 212 / 46% / 14,7 s | 66 / 6,1 s / 2,2% |
CONCLUSÕES 20/12:
1. YouTube é o motor: todo vídeo 3D passa de 1000 views no YT em ~1 dia. sogra_gerente está com só 2 views no YT (postado pelo Metricool): conferido 20/12 06:40 pela API: está público e processado (não é defeito). Provável causa: subiu só 8 min depois do heranca_horta e o YouTube não distribuiu. Evitar 2 uploads no YouTube com menos de ~1 h de intervalo.
2. chefe_estagiario abriu com NARRAÇÃO em plano geral (fora da regra) e teve o pior "pulou nos 3 s" do IG (61%) e o menor tempo médio (5,4 s). Prova de que a regra do gancho vale: cena 1 = FALA de briga em close, nunca narração.
3. Sogra/família continua sendo o tema mais forte (morango_sogra lidera YT e IG). Trabalho/chefe foi o mais fraco. Manter ~70% sogra/nora/cunhada com os personagens fixos Dona Pêssego (sogra) e Limão (nora).
4. TikTok: 26-107 views, tempo médio 6-8 s, 0-3% até o fim. Melhorou um pouco em relação a 19/12 (3,5-5 s), mas ainda perde quase todos antes de 10 s. Precisa de mais uma revelação/mistério logo aos 5-8 s ("o que ninguém sabia...") para segurar.
5. Comentários = 0 em tudo, compartilhamentos = 0. Continuar com pergunta "você perdoava ou expulsava?" e "Comenta 🍓" no fim; testar o botão final "COMENTA 🍓 PRA PARTE 2!" (sogra_pudim, 20/12).
### ANÁLISE 19/12 21:30 (pedido do Levi: aprofundar no que sai mais e melhorar o TikTok)
Números reais (YT pela API via Zapier; TT pela Windsor, por vídeo):
| Vídeo | YT views/curtidas | TT views | TT tempo médio | TT viu até o fim |
|---|---|---|---|---|
| morango_sogra (33 s) | 1405 / 20 (1 coment.) | 0 | - | - |
| marmita (2D, 40 s) | 970 / 13 | 5 | 6,1 s | 0% |
| uva_garconete (66 s) | 655 / 26 | 102 | 5,0 s | 1,5% |
| heranca_horta (71 s) | recém | 51 | 3,5 s | 1,9% |
| sogra_gerente (71 s) | recém | 29 | 17,2 s | 11% |
CONCLUSÕES:
1. O tema que mais vende é SOGRA x NORA (morango_sogra é o 1º no YT e IG; sogra_gerente tem de longe a melhor retenção no TikTok). Fazer ~50% dos vídeos com sogra/família (sogra, cunhada, irmã invejosa, madrasta), com personagens fixos que voltam (série "A Sogra Pêssego", "Limão a nora") para criar fã e "parte 2".
2. TikTok: as pessoas saem nos 3-5 PRIMEIROS SEGUNDOS (tempo médio 3,5-5 s em heranca e uva). O sogra_gerente segurou mais porque já abre com briga. REGRA NOVA DO GANCHO: a cena 1 NÃO pode ser narração calma. Ela tem que ser uma FALA de conflito, em close, com o vilão gritando/humilhando (ex.: "Você vende salgado no ônibus!"), com tremer:true e efeito (raiva/exclamacao), no máximo 3 s. A narração explicativa vem depois.
3. titulo_topo agora é uma faixa vermelha GRANDE (engine.js 19/12). Escreva frase curta, polêmica, com número ou pergunta (ex.: "ELA FOI HUMILHADA NO CASAMENTO 😱", "A SOGRA NÃO SABIA QUEM ELA ERA").
4. Cortes mais rápidos: falas curtas (máx. ~12 palavras por cena), 18-22 cenas de 3-4 s em vez de 15 cenas longas. Uma reviravolta ou revelação a cada ~15 s ("mas ninguém sabia que...", "até que...").
5. Final com pergunta que divide opinião + gancho de série ("Comenta 🍓 se quer a parte 2!"). Comentário = 0 em tudo até agora.
6. YouTube e Instagram vão bem com o formato atual; continuar >61 s pelo TikTok.
Atualizado 19/12 19:55 (YT do Windsor veio vazio do cache; IG heranca 118 views em 2 h, tempo médio 14,8 s/71 s = 21%; IG seguidores 3) (ainda <24 h para quase tudo; não tirar conclusão forte)
| # | Vídeo | YT views | IG views/alcance | FB views | TT views | Curtidas (YT/IG) |
|---|---|---|---|---|---|---|
| 1 | morango_sogra (3D, sogra/bolo, 33 s) | 1255 | 1345 / 1107 | 222 | ? (Buffer) | 20 / 31 (1 coment. YT) |
| 2 | marmita (2D, demitida/marmitaria) | 968 | 213 / 164 | 209 | 4 | 13 / 4 |
| 3 | uva_garconete (3D, ex/café, 66 s) | 637 (em ~3 h, YT via Buffer 14:34) | 134 / 110 | 196 | ? | 23 / 4 |
| 4 | heranca_horta (3D, 71 s) | agendado | 118 / 108 (2 h) | ? | ? | - / 3 |
| 5 | sogra_gerente (3D, 71 s) | pendente | recém | recém | recém | - |
- uva_garconete: YT forte (637 em 3 h, 23 curtidas = melhor taxa de curtida), IG fraco (134 em 2 h, tempo médio 17,5 s de 66 s = 27%).
- IG tempo médio: morango 12,6 s/33 s (38%), uva 17,5 s/66 s (27%), marmita 27,8 s.
- 3D de frutas já bate o 2D: morango_sogra igualou o YT do marmita em 5 h e fez 6x mais views no IG. Continuar no 3D de frutas.
- Retenção baixa no meio do vídeo (FB ~3-7% veem até o fim): gancho segura o início, mas precisa de virada/suspense a cada ~15 s.
- YouTube Shorts e agora Instagram Reels são as redes que mais entregam. TikTok quase nada (4 views): conta nova, precisa de vídeos >1 min e constância.
- Comentários e compartilhamentos = 0 em tudo: reforçar pergunta polêmica no final ("você daria...?") e CTA de comentar.
- Seguidores 19/12 17:55: IG 3, YT 2 inscritos, FB 0. Ganho de seguidor ainda quase zero: reforçar "Segue pra parte 2" / séries com personagens fixos.
- REGRA: todo vídeo novo com 61 s ou mais (TikTok Creator Rewards só conta >1 min; morango_sogra de 33 s não conta).

### Métricas 19/12 22:55 (Windsor, cache)
- TT: sogra_gerente 59 views/3 curtidas (tempo médio 7,2 s, 3% até o fim) em 2 h = melhor início no TT; uva 106/7; heranca 54/0; marmita 5; morango 0 (33 s, TT não entrega).
- IG: morango 1347 views/31 curtidas; marmita 220; sogra_gerente 191 em 2 h (melhor começo depois do morango); uva 137; heranca 130. IG seguidores 3.
- Comentários/compartilhamentos/salvamentos ainda 0 em tudo.

## Horários
Views nas primeiras 24 h, por horário de postagem (BRT):
| Data/hora | Vídeo | YT | IG | FB | TT |
|---|---|---|---|---|---|
| 18/12 20:47 | marmita | 959 | 205 | 209 | 4 (TT postado 19/12 ~03:36) |
| 19/12 07:53 | morango_sogra | 1255 (parcial, 10 h) | 1345 (parcial) | 222 (parcial) | ? |
| 19/12 12:52 | uva_garconete | 637 (YT postado 14:34; 3 h) | 134 (5 h) | 196 (5 h) | ? |
| 19/12 17:51 | heranca_horta | agendado 20/12 06:30 | 118 (2 h) | ? | ? |
| 19/12 19:53 | sogra_gerente | Metricool 20:55 | 191 (2 h) | ? | 59 (2 h) |
| 19/12 22:52 | chefe_estagiario | 610 (Zapier 22:53; 9 h) | 130 | 213 (alcance) | 30 |
| 20/12 07:52 | natal_presente | 1170 (10 h) | recém | recém | recém |
| 20/12 12:52 | sogra_pudim | 817 (5 h) | recém | recém | recém |
| 20/12 17:52 | sogra_madrugada | 0 (2 h, Buffer) | recém | recém | recém |
| 20/12 19:53 | sogra_colar | Make 19:56 (stats estavam escondidas) | recém | recém | recém |
| 20/12 22:52 | sogra_casamento (capa nova) | Metricool 22:56 | recém | recém | recém |
Atualização 20/12 07:55 (~24 h): 07:53 morango = melhor em YT/IG/FB (mas é o único de 33 s; TT 0). 12:52 uva = melhor no TT (107). 17:51 heranca e 19:53 sogra_gerente no meio. 22:52 chefe mais fraco (9 h no ar e abertura ruim). Ainda pouco dado para mudar horário (regra: ~2 semanas).

## Próximos (em ordem)
NOTA 02/01 12:55: barriga_falsa P1 postado 12:55 nas 4 redes (YT Windsor j2yYUNzQi_E). 19:50 = barriga_falsa_p2 (OBRIGATÓRIA: ligar P1↔P2 no YT, comentários no IG, 1ª linha FB 'PARTE 2'). 03/01 12:50 = outra_familia (nenhuma fruta da barriga_falsa) → 03/01 19:50 barriga_aluguel (produção 02/01 12:50; nenhuma fruta do outra_familia).
NOTA 01/01 19:55: chave_dupla postado 19:53 (YT Zapier). Sugestão: 02/01 12:50 = barriga_falsa P1 (Limão/Abacaxi/Morango/Coco: nenhuma fruta do chave_dupla; bebê = nº 1) → 02/01 19:50 barriga_falsa P2 (obrigatória, P2 até ~1 dia depois) → 03/01 12:50 outra_familia (Uva/Laranja/Maçã/Pêssego: nenhuma fruta da barriga_falsa P2).
NOTA 01/01 12:55: baba_mae postado 12:54 (YT Windsor). Sugestão: 01/01 19:50 = chave_dupla (Pera/Melancia/Maçã/Pêssego: nenhuma fruta do baba_mae) → 02/01 12:50 barriga_falsa P1 (Limão/Abacaxi/Morango/Coco: nenhuma do chave_dupla) → 02/01 19:50 barriga_falsa P2 (feita na produção de 01/01 12:50).
NOTA 31/12 19:55: bilhete_irma postado 19:55 (YT Zapier). Sugestão: 01/01 12:50 = baba_mae (Laranja/Morango/Uva: nenhuma fruta do bilhete_irma) → 01/01 19:50 chave_dupla (Pera/Melancia/Maçã/Pêssego: nenhuma do baba_mae) → 02/01 12:50 barriga_falsa P1 (Limão/Abacaxi/Morango/Coco: nenhuma do chave_dupla) → 02/01 19:50 barriga_falsa P2 (a fazer na produção de 01/01 12:50).
NOTA 31/12 12:55: bebe_porta postado 12:55 (YT Windsor). Sugestão: 19:50 = bilhete_irma (Abacaxi/Melancia/Maçã/Coco: nenhuma fruta do bebe_porta) → 01/01 12:50 baba_mae (Laranja/Morango/Uva: nenhuma do bilhete_irma) → 01/01 19:50 chave_dupla (Pera/Melancia/Maçã/Pêssego: nenhuma do baba_mae).
NOTA 30/12 19:55: noivado_bolo postado 19:56 (YT Zapier). Sugestão: 31/12 12:50 = bebe_porta (Uva/Laranja/Morango/Pera: nenhuma fruta do noivado_bolo) → 31/12 19:50 bilhete_irma (Abacaxi/Melancia/Maçã/Coco: nenhuma do bebe_porta) → 01/01 12:50 baba_mae (Laranja/Morango/Uva: nenhuma do bilhete_irma).
NOTA 30/12 12:55: plantao_secreto postado 12:54 (YT Windsor). Sugestão: 19:50 = noivado_bolo (Pêssego/Melancia/Limão/Abacaxi: nenhuma fruta do plantao) → 31/12 12:50 bebe_porta (Uva/Laranja/Morango/Pera: nenhuma fruta do noivado_bolo) → 31/12 19:50 bilhete_irma (Abacaxi/Melancia/Maçã/Coco: nenhuma fruta do bebe_porta).
NOTA 29/12 19:55: gemeo_secreto postado 19:54 (YT pelo Zapier). Sugestão: 30/12 12:50 = plantao_secreto (Maçã/Pera/Uva/Coco: nenhuma fruta do gemeo_secreto) → 19:50 noivado_bolo (Pêssego/Melancia/Limão/Abacaxi: nenhuma fruta do plantao) → 31/12 12:50 bebe_porta (Uva/Laranja/Morango/Pera: nenhuma fruta do noivado_bolo).
NOTA 29/12 12:55: duas_noivas postado 12:54 (YT Windsor). Sugestão: 19:50 = gemeo_secreto (Limão/Laranja/Morango/Melancia: nenhuma fruta do duas_noivas) → 30/12 12:50 plantao_secreto (Maçã/Pera/Uva/Coco: nenhuma fruta do gemeo_secreto) → noivado_bolo depois (repete Limão/Melancia do gemeo: deixar 1 vídeo entre).
NOTA 28/12 19:55: princesa_trocada postado 19:54 (YT pelo Metricool). Sugestão: 29/12 12:50 = duas_noivas (Pera/Uva/Pêssego: nenhuma fruta da princesa) → 19:50 gemeo_secreto (Limão/Laranja/Morango/Melancia: nenhuma fruta do duas_noivas) → noivado_bolo depois (NÃO logo após duas_noivas: Pêssego; nem após gemeo_secreto: Limão/Melancia → deixar 1 vídeo entre).
NOTA 28/12 12:55: maternidade_coco postado 12:54. Sugestão: 19:50 = princesa_trocada (Maçã/Limão/Abacaxi/Melancia: nenhuma fruta do maternidade_coco) → 29/12 12:50 = vídeo novo da produção 28/12 (elenco sem nenhuma fruta da princesa) → noivado_bolo depois (repete Melancia/Limão/Abacaxi da princesa: deixar 1 vídeo entre eles).
NOTA 27/12 19:55: mae_altar postado 19:52 (elenco sem nenhuma fruta do irma_falida). Sugestão: 28/12 12:50 = maternidade_coco (Morango/Laranja/Coco bebê/Pera: nenhuma fruta do mae_altar) → 19:50 princesa_trocada (F4 realeza; nada em comum com maternidade_coco) → noivado_bolo depois. (antigo: NOTA 27/12 12:55: irma_falida postado 12:52. Sugestão: 19:50 = maternidade_coco (repete só o Laranja, em outro papel; Coco é bebê) → 28/12 12:50 novo da produção 27/12 (mae_altar) → depois noivado_bolo. (antigo: NOTA 26/12 19:55: testamento_p2 postado 19:53.) Sugestão pelo ranking 26/12 19:55 (confronto em família na 1ª cena = topo; abertura OBJETO travou 3x): 27/12 12:50 = irma_falida → 19:50 maternidade_coco (só o Laranja se repete, em outro papel) → 28/12 12:50 noivado_bolo (NÃO logo depois do irma_falida: repete Melancia e Abacaxi).
1. virou_o_jogo_barriga_falsa_p2.mp4 (produção 01/01 12:50; PARTE 2 do barriga_falsa, FECHADO SIM/NÃO) — SÓ POSTAR DEPOIS DA P1 (barriga_falsa), de preferência na execução seguinte, e só nas redes onde a P1 saiu; seguir a seção PARTE 1 / PARTE 2 (links P1↔P2 no YT, comentários no IG, 1ª linha no FB)
   - Título YT: Ele voltou 1 ano depois pra conhecer o filho... e a ex apareceu com OUTRA mentira 😱 Ela deixa? (Parte 2) #shorts
   - Duração: 69,2 s (render de 73,3 s acelerado 6%)
   - enredo nº 8 BEBÊ "de quem é?" (continuação: exame de paternidade FALSO) + 7 vilã que volta ("Esse bebê nem é dele!") + reconciliação; por quê: análise 01/01 12:55 = bebê é o nº 1 do YT (bebe_porta 1073 em 24 h, plantao 1074, maternidade 1227) e a P2 estava pendente; final 2 (padrão anotado, a P1 ainda não saiu); teste: PARTE 2 que abre com ACUSAÇÃO CARA A CARA NA PORTA (Abacaxi x Limão: "Um ANO escondendo o MEU filho de mim?!"; as P2 antigas abriam com grito + resumo e deram 3,5 s no TT) + resumo "Na parte 1" em 2 cenas, selo "1 ANO DEPOIS" (festa de 1 aninho), vilã volta com exame falso aos ~27 s, Doutor Coco desmente aos ~35 s, virada final aos ~47 s (as fraldas anônimas todo mês eram dele), pista 👀 ("a fita do presente"), pergunta SIM/NÃO; elenco igual à P1 (Limão, Morango, Abacaxi, Doutor Coco) + bebê Limãozinho; fachada "FESTA DO LIMÃOZINHO" + sala parede AMARELO-MANTEIGA #fff1a8 (nova); 20 cenas.
   - Capa: virou_o_jogo_barriga_falsa_p2_capa.jpg (Abacaxi chorando x Limão brava na sala amarela, "O BEBÊ NÃO ERA DELE?!", tag "PARTE 2"; no 1º quadro do mp4; diferente da capa da P1, que tem Doutor Coco x Morango)
   - Legenda: PARTE 2 👉 a Parte 1 está no perfil. "Um ANO escondendo o MEU filho de mim?!" 😱👶 Na parte 1, a Morango fingiu a gravidez pra roubar o Abacaxi... e a grávida de verdade era a Limão. Um ano depois, na festa de 1 aninho do Limãozinho, o Abacaxi bateu na porta com um presente 🎁 E a Morango apareceu com um exame dizendo que o bebê nem era dele 🧾 Quem percebeu a fita do presente? 👀 A Limão devia deixar o Abacaxi ver o filho? Comenta SIM ou NÃO 👇 Segue pra mais novelinhas 🍓 #novelinha #novelinhadefrutas #frutasfalantes #historias #virouojogo #bebe #parte2
   - Legenda TikTok: Parte 2 👉 Parte 1 no perfil. Ele voltou 1 ano depois pra ver o filho 😱 Ela deixa? SIM ou NÃO? 👇 #novelinha #novelinhadefrutas #frutasfalantes #fyp
   - Título TikTok: Um ANO escondendo o MEU filho de mim?!
2. virou_o_jogo_outra_familia.mp4 (produção 01/01 19:50; vídeo FECHADO, final 1/2 com nomes "quem errou mais?")
   - Título YT: O menino chamou o marido dela de PAPAI na festa de 10 anos 😱 Quem errou mais? #shorts
   - Duração: 68,4 s
   - enredo nº 1 TRAIÇÃO (marido com FAMÍLIA SECRETA, clássico de filme/novela) + 6 SEGREDO DE FAMÍLIA (filho de 8 anos) + 9 (as duas se unem contra ele) + 5 (a traída já sabia e armou a exposição); por quê: análise 01/01 19:55 = bebê é o nº 1, mas a fila já tem 2 bebês seguidos (barriga_falsa P1/P2), então uso o que vem logo depois: "a outra era eu"/traição (nº 2 e 3) com criança (parente do bebê) sem repetir o tema gravidez; teste: abertura ACUSAÇÃO EM DUPLA SEM OBJETO NA MÃO (Uva x Laranja: "Por que esse menino chamou você de PAPAI?!"; conclusão 4: quem abre com 2 personagens se acusando segura 10-11 s no TT, objeto/DNA só 5 s), virada aos ~40 s (ela já sabia: a mala pronta), pista 👀 ("a mala já estava na sala antes do menino chegar"), pergunta 1/2 com nomes; elenco: Uva esposa protagonista (vestido laranja-claro, colar, laço), Laranja marido HOMEM (camisa verde-petróleo, gravata), Maçã a outra (vestido roxo, óculos), Pesseguinho menino (boné vermelho, tamanho 0,6); sala parede VERDE-MENTA #bdf0dc (nova) + fachada "CASA DA UVA"; 20 cenas. Ordem: depois da barriga_falsa P2 (nenhuma fruta em comum com Limão/Abacaxi/Morango/Coco).
   - Capa: virou_o_jogo_outra_familia_capa.jpg (Maçã brava x Uva em choque na sala verde-menta, "ELE TINHA OUTRA FAMÍLIA?!", tag "FESTA DE 10 ANOS"; no 1º quadro do mp4; diferente das capas de chave_dupla (Melancia x Pera, terracota), barriga_falsa (Coco x Morango, verde-lima) e barriga_falsa_p2 (Abacaxi x Limão, amarelo))
   - Legenda: "Por que esse menino chamou você de PAPAI?!" 😱🎁 Na festa de 10 anos de casamento da Uva, um menino tocou a campainha com um presente "pro papai"... e atrás dele veio a Maçã, que jurava que o Laranja era SOLTEIRO 💔 Ele tinha duas casas no mesmo bairro e dizia que fazia plantão toda terça e quinta. Mas a Uva não gritou: ela apontou pra porta 👀 Quem percebeu que a mala já estava na sala antes do menino chegar? Quem errou mais? Comenta 1 (Laranja, com duas famílias) ou 2 (Uva, que expôs tudo na festa) 👇 Segue pra mais novelinhas 🍓 #novelinha #novelinhadefrutas #frutasfalantes #historias #virouojogo #traicao #familiasecreta
   - Legenda TikTok: Um menino chamou o marido dela de PAPAI na festa 😱 Quem errou mais? 1 Laranja ou 2 Uva? 👇 #novelinha #novelinhadefrutas #frutasfalantes #fyp
   - Título TikTok: Por que esse menino chamou você de PAPAI?!
3. virou_o_jogo_barriga_aluguel.mp4 (produção 02/01 12:50; vídeo FECHADO, final 1/2 com nomes "quem errou mais?")
   - Título YT: A irmã era a barriga de aluguel... e FUGIU da maternidade com o bebê 😱 Quem errou mais? #shorts
   - Duração: 66,0 s
   - enredo nº 8 BEBÊ (variação nova: BARRIGA DE ALUGUEL, clássico de novela/microdrama) + F5 irmãs + 1 traição com a MELHOR AMIGA (15% dos virais de fora) + 6 (contrato trocado); por quê: análise 02/01 12:55 = bebê é o nº 1 firme (bebe_porta 1340 = recorde do YT) e irmãs é o nº 4; enredo 9 caiu (chave_dupla 259); teste: 1ª FALA CURTÍSSIMA (5 palavras) entre 2 personagens SEM objeto na rua ("Pera?! Cadê o MEU bebê?!"; TT está em 5-8 s desde 30/12 com 1ª falas longas/objeto), 1ª revelação aos ~6 s, flashback "9 MESES ANTES", virada 1 aos ~26 s (áudio: o marido com a melhor amiga), virada 2 aos ~44 s (a irmã trocou a última página do contrato), pista 👀 ("a Pera leu o contrato DUAS vezes"); elenco: Melancia protagonista (vestido mostarda, colar), Pera irmã (vestido azul, laço branco), Abacaxi marido vilão HOMEM (terno cinza), Morango melhor amiga vilã (vestido preto, óculos), bebê melancia; rua + quarto à noite + sala parede LAVANDA #e0d4ff (nova) + fachada "MATERNIDADE"; 20 cenas. Ordem: depois do outra_familia (nenhuma fruta em comum com Uva/Laranja/Maçã/Pêssego).
   - Capa: virou_o_jogo_barriga_aluguel_capa.jpg (Melancia brava x Pera em choque na rua, "A IRMÃ FUGIU COM O BEBÊ?!", tag "BARRIGA DE ALUGUEL"; no 1º quadro do mp4; diferente das capas de barriga_falsa (Coco x Morango), barriga_falsa_p2 (Abacaxi x Limão) e outra_familia (Maçã x Uva))
   - Legenda: "Pera?! Cadê o MEU bebê?!" 😱👶 A Pera aceitou ser barriga de aluguel da irmã mais velha... e no dia do parto sumiu da maternidade com o bebê 🏥 Mas ela tinha um áudio do marido da Melancia às 3 da manhã... falando com a MELHOR AMIGA dela 💔 Quem percebeu que a Pera leu o contrato DUAS vezes? 👀 Quem errou mais? Comenta 1 (Pera, que fugiu com o bebê) ou 2 (Melancia, que confiou no Abacaxi) 👇 Segue pra mais novelinhas 🍓 #novelinha #novelinhadefrutas #frutasfalantes #historias #virouojogo #barrigadealuguel #irmas
   - Legenda TikTok: A irmã fugiu da maternidade com o bebê 😱 Quem errou mais? 1 Pera ou 2 Melancia? 👇 #novelinha #novelinhadefrutas #frutasfalantes #fyp
   - Título TikTok: Pera?! Cadê o MEU bebê?!
## VÍDEOS LONGOS (pedido do Levi 20/12: 1 por dia, 3-6 min, separado dos 5 Reels)
Feitos pela tarefa "Virou o Jogo - longo produção" (6:10, 10 h antes) e postados pela "Virou o Jogo - longo postagem" (16:10: melhor horário do Metricool = pico do YouTube 15-17 h; Facebook 10-13 h e 17-18 h). A tarefa dos Reels/Shorts NÃO mexe nesta seção.
Formato: vertical 1080x1920 (mesmo gerador3d), 3-6 min, arquivo < 90 MB (limite do GitHub e do Buffer = 100 MB). Histórias longas em série/episódios ("Ep. 1", "Ep. 2"...), com personagens fixos, cada episódio fechando com gancho pro próximo.
Redes: YouTube (vídeo normal, não Short), Facebook (vídeo normal: facebook_organic_create_video_post), Instagram (vira Reel longo, até 15 min) e TikTok pelo Buffer se aceitar (até 10 min).
### Longos - Referências do Levi
- 21/12 18:00: Levi mandou https://www.facebook.com/share/r/1JZkQ4DnpB/ com "analise isso". O Facebook bloqueia leitura automática (robots) e esta sessão não tem navegador: conteúdo NÃO visto. Pedido ao Levi: print/legenda/descrição. Quando vier, anotar aqui tema, gancho, ritmo, duração, views/comentários e aplicar nos curtos e longos.
- 21/12 (madrugada): Levi mandou https://www.instagram.com/reel/DhMDyhZSmkW/ e disse: "vídeos assim são bons também, use essas ideias de histórias longas". O Instagram bloqueia leitura automática (não deu para ver o conteúdo). Pedido ao Levi: colar a legenda ou descrever a história/print. Quando ele descrever, anotar aqui o formato (tema, ritmo, ganchos) e usar nos próximos episódios/séries longas.
### Longos - DIREÇÃO DO LEVI 21/12 (vale mais que o plano antigo)
"Histórias longas, baseadas em coisas de filmes, vídeos que façam as pessoas comentarem."
- Enredo no estilo de FILME/NOVELA de cinema, usando tramas clássicas recontadas com as frutas, SEM copiar filme específico (sem nomes, falas ou cenas reconhecíveis): ex. gêmeas trocadas na maternidade; milionário disfarçado de pobre; noiva abandonada no altar que volta rica; Cinderela moderna (madrasta e irmãs); vingança planejada por anos; herança com testamento surpresa; identidade secreta/amnésia; troca de corpos/de vida por um dia; casamento por contrato que vira amor; filho perdido que reencontra a mãe; julgamento com prova virando no fim; viagem/sequestro com reviravolta.
- Estrutura de filme: abertura impactante (flash-forward do clímax, 5-10 s) → apresentação rápida → 3 viradas fortes (a cada ~60 s) → clímax → final com reviravolta + gancho do próximo episódio.
- FEITO PARA COMENTAR (meta principal): 1) pergunta que divide opinião no meio e no fim ("Ela devia perdoar? Comenta SIM ou NÃO"); 2) "Você escolhe o final: comenta 1 ou 2" e o episódio seguinte segue o mais comentado; 3) vilão que dá raiva e mocinha que o público defende; 4) pistas escondidas ("quem percebeu o detalhe no início? comenta 👀"); 5) cliffhanger no fim de todo episódio; 6) legenda e título com pergunta.
- A série "A Sogra Pêssego" pode fechar no Ep. 2-3; as próximas séries longas devem seguir esta direção (temas de filme, variando elenco e cenários, sem repetir sogra).
### Longos - Próximos
- virou_o_jogo_longo_mansao_ep1.mp4 | série "Mansão Tropical" Ep. 1 "O casal perfeito" | enredo 3 (reality na mansão com votação) + 10 (combinado com a ex) | duração 218 s = 3:38 (64,8 MB) | capa virou_o_jogo_longo_mansao_ep1_capa.jpg (Morango em choque com o "ME ESPERA LÁ DENTRO", texto "ELE COMBINOU TUDO COM A EX?", tag "REALITY EP. 1"; já no 1º quadro do mp4)
   - teste: 1º longo fora de sogra (sogra_ep1 teve 0 no YT, 17 views/18 s no TT): tema reality + flash-forward com punch + pergunta SIM/NÃO no meio (~2:20) + pista 👀 (ele fala o nome dela antes dela se apresentar) + votação 1/2 no fim; 74 cenas curtas (~3 s), 5 cenários; feito 21/12 (a 1ª tentativa teve as cenas 40-73 quebradas, tela branca; regeradas com o render.py reiniciando o Chrome a cada 10 cenas); pronto para a postagem de 22/12 16:10 (fachada, sala verde-água, cozinha amarela, quarto noite, piscina)
   - Título YT: Ele combinou TUDO com a ex antes do reality? 😱 Mansão Tropical Ep. 1 | Novelinha de frutas
   - Legenda: "Me espera lá dentro. Do jeito que a gente combinou." 😱 O Laranjo entrou no reality da Mansão Tropical com a Morango pra ganhar 1 milhão... mas a participante surpresa era alguém que ele já conhecia 👀 Quem percebeu o detalhe quando ela chegou? A Morango devia acreditar nele? Comenta SIM ou NÃO! E VOCÊ escolhe o final: comenta 1 (fica com o Laranjo) ou 2 (troca pelo Abacaxi e perde o milhão) 👇 O mais comentado vira o Ep. 2! Segue pra não perder o próximo episódio 🍓 #novelinha #novelinhadefrutas #frutasfalantes #historias #virouojogo #reality #traicao
### Longos - Postados
- 2026-12-20 16:14 virou_o_jogo_longo_sogra_ep1.mp4 (série "A Sogra Pêssego", Ep. 1 "A sogra se mudou", 230 s = 3:50) | APAGADO YT 22/12 (0 views); IG 3 views: apagar no app | IG 18122579159080169 (Reel) | FB vídeo 1878052583506667 (post 1465540023315570_122104111671585538) | YT 65Rdu1O3cHU via Zapier 16:14 (https://www.youtube.com/watch?v=65Rdu1O3cHU, vídeo normal, cat. 24) | TT Buffer 6b282942544619e160308bc9 (sent 16:16) TT 7721466903817997569 — TikTok ACEITA longo de 3:50
### Longos - Métricas
- 21/12 (produção longa): sogra_ep1 YT 0 views (travado), TT 17 views / 18,1 s médio. Por isso o Ep. 1 da Mansão Tropical muda tema, elenco, abertura e põe pergunta no meio.
### Longos - Séries em andamento
- SÉRIE "Mansão Tropical" (enredo 3 reality na mansão com votação + 10; começou 21/12; prevista 3-4 episódios). json base: gerador3d/historias/longo_mansao_ep1.json (copie o bloco "elenco" inteiro).
  - Elenco: Morango (protagonista, vestido vermelho, laço branco, pf_dora 1.05), Laranjo (namorado de 2 anos, camisa azul manga curta, calça branca, pm_alex 1.05), Uvinha (vilã, participante surpresa, ex/cúmplice do Laranjo, vestido pink, óculos, colar, pf_dora 1.15), Abacaxi (solteiro honesto, camisa branca, calça petróleo, pm_alex 0.95), Seu Coco (apresentador, terno escuro, gravata dourada, bigode, microfone, pm_santa 1.0). Narrador pf_dora 1.1.
  - Ep. 1 (21/12, 74 cenas): flash-forward na piscina "Você combinou TUDO com ela?!" → casal entra no reality (R$ 1 milhão pro casal que sobreviver; se separar sai sem nada) → Abacaxi flerta → Laranjo no celular à noite → VIRADA 1: participante surpresa Uvinha; Laranjo fala o nome dela antes dela se apresentar (pista 👀) → bolo "que você ama" → VIRADA 2: desafio do Celular da Verdade, mensagem de 1 semana antes "me espera lá dentro, do jeito que a gente combinou" → pergunta SIM/NÃO → VIRADA 3: Abacaxi conta que viu os dois na piscina combinando dividir o prêmio ("ela é só a minha passagem pra final") → clímax: Troca de Par, Morango tem que escolher → "Eu escolho..." (corta). Votação: 1 = fica com o Laranjo; 2 = troca pelo Abacaxi e perde o milhão.
  - Plano Ep. 2: ler os comentários (YT/IG/FB/TT pela Windsor); sem comentários, usar o 2. Abrir com o "Eu escolho..." + "Antes..." (10-15 s). Se 1: ela fica com o Laranjo mas arma uma prova (grava a Uvinha) e descobre que a Uvinha planeja trair o Laranjo também. Se 2: troca pelo Abacaxi, perde o milhão... mas o Seu Coco revela uma regra secreta (casal formado por verdade ganha prêmio duplo). Em ambos: nova participante (eliminação votada pelo público: "quem sai, Uvinha ou Laranjo? comenta"). Gancho Ep. 3: o Abacaxi também tem um segredo (é filho do dono da mansão?).
- SÉRIE "A Sogra Pêssego" — ENCERRADA em 21/12 (pedido do Levi: só ideias novas; não fazer Ep. 2). Próxima série longa: enredo de filme/tema viral (ver DIREÇÃO 21/12), elenco novo. (json base: gerador3d/historias/longo_sogra_ep1.json; copie o bloco "elenco" inteiro para manter roupas/vozes)
  - Elenco: Dona Pêssego (sogra, vestido roxo, óculos, pf_dora 0.93), Limão (nora, vestido amarelo + avental, laço verde, pf_dora 1.08), Abacaxi (marido, camisa azul + gravata, pm_alex 1.0), Uva (cunhada, filha favorita, vestido rosa, pf_dora 1.12), Tio Coco (bigode, camisa laranja, pm_santa 1.05), Seu Melancia (homem de terno, óculos, bigode, pm_santa 0.9). Narrador pf_dora 1.0.
  - Ep. 1 (feito 20/12, 230 s): a sogra chega com 5 malas dizendo que a casa está em reforma; toma a cozinha, some com a foto do casamento, a Uva a apoia; no aniversário do Abacaxi ela troca sal por açúcar e põe pimenta na feijoada da Limão; Limão é humilhada, mas o celular que gravava a receita na pia flagrou tudo; ela mostra o vídeo no café da manhã, a família fica do lado dela, vídeo dá 100 mil views. Gancho: Seu Melancia aparece: "A casa dela não está em reforma... aquela casa agora é minha." Sogra: "Melancia?! Você não devia ter vindo aqui!"
  - Plano Ep. 2: abrir com "Antes..." (10-15 s: malas, feijoada sabotada, vídeo, Melancia na porta). Revelar que Melancia é o ex-noivo da sogra de 30 anos atrás; ela perdeu a casa porque apostou tudo numa loja de doces falsa/empréstimo e tem vergonha; ela ainda tenta sabotar a Limão (ex.: esconde a carta). Virada: Limão descobre que pode ajudar (receitas do canal viram negócio) e Melancia propõe um acordo. Gancho p/ Ep. 3: Melancia revela que a Uva sabia de tudo. Série prevista: 3-4 episódios.

## Reserva (2D antigo - postar só se não houver vídeo 3D pronto)
0. virou_o_jogo_cunhada_vassoura.mp4 (IDEIA ANTIGA: postar SÓ em emergência, se não houver vídeo novo; preferir a ele antes dos 2D) (3D frutas, cunhada Uva x Limão, amigo secreto de Natal armado: vassoura x caderno de receitas da mãe da sogra; sogra Pêssego vira aliada; abertura FLAGRA em dupla, parede verde; 83 s. A PRÓXIMA produção NÃO deve ser sogra/cunhada: traição/flagra, DNA/segredo ou trabalho/vizinha)
   - Título YT: A cunhada deu uma VASSOURA pra ela no amigo secreto... mas o sorteio era armado 😱🎄 #shorts
   - Duração: 83 s
   - Capa: virou_o_jogo_cunhada_vassoura_capa.jpg (Uva em choque, "O SORTEIO ERA ARMADO?"; já está no 1º quadro do mp4)
   - Legenda: "Toma! Presente perfeito pra empregada da família!" 😱 A cunhada Uva humilhou a Limão no amigo secreto de Natal... mas o presente da Limão fez a sogra chorar 🎁 E o pote do sorteio escondia um segredo 👀 Você perdoava essa cunhada ou deixava ela na louça até o Ano Novo? 👇 Comenta 🍓 se quer a parte 2! Segue pra mais novelinhas 🍓 #novelinha #novelinhadefrutas #frutasfalantes #historias #virouojogo #cunhada #natal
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
