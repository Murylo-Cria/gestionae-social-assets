#!/usr/bin/env python3
"""Confere a fila antes de publicar: nenhuma história de Reels pode aparecer duas vezes (episódio completo e corte contam como a mesma)."""
import collections, json, re, sys
q = json.load(open('queue/queue.json'))
def story(name): return re.sub(r'-corte-(\d+)[ab]', r'-ep\1', name.split('/')[-1])
seen = collections.Counter(story(i['midia'][0]) for i in q['itens'] if i['tipo'] == 'reel' and i['status'] != 'cancelado')
dups = [k for k, v in seen.items() if v > 1]
print('historias repetidas:', dups or 'nenhuma')
sys.exit(1 if dups else 0)
