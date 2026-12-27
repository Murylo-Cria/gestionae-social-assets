# gestionae-social-assets
Midia publica de divulgacao do Gestionae (videos e imagens para o Instagram @gestionae) e a fila de publicacao.

- `media/semana-NN/` arquivos prontos para postar.
- `queue/queue.json` fila: cada item tem quando (horario de Brasilia), tipo (reel, imagem, carrossel, story), midia (caminhos), legenda, manual (quando precisa de sticker colocado a mao) e status.
- `autorizado` no topo da fila: so `true` depois do "sim" do Murylo. Com `false` o Publicador nao posta nada.
- O link publico de cada arquivo e `base_cdn` + caminho (CDN jsDelivr, fixo no commit).
Nao colocar aqui codigo, chaves nem dados de clientes.
