"""VARCO 플로의 노드 상태와 결과 그림 주소를 뽑습니다.

플로가 크면 get_flow_graph 결과가 파일로 저장됩니다. 그 파일과, 확인할 노드 id 목록을 주면
노드마다 상태를 세고 끝난 노드의 결과 주소를 JSON으로 씁니다.

  python3 varco_status.py <get_flow_graph 결과 파일> ids.json urls.json

ids.json 예: {"yard_hands": "8bb60e2c-...", "kitchen": "6207b5e6-..."}
urls.json 결과: {"yard_hands": "/api/objects/<hash>.png", ...}
"""
import json
import sys
import collections

graph_file, ids_file, out_file = sys.argv[1:4]
g = json.load(open(graph_file))
g = g.get('graph', g)
nodes = {n['id']: n for n in g['nodes']}
ids = json.load(open(ids_file))

count = collections.Counter()
urls = {}
for key, nid in ids.items():
    n = nodes.get(nid)
    if not n:
        count['missing'] += 1
        continue
    count[n['status']] += 1
    for o in n.get('output') or []:
        if o['status'] == 'success':
            urls[key] = o['value']['url']
        elif o.get('error'):
            print(key, 'ERROR', str(o['error'])[:200])

print(dict(count), '끝난 그림', len(urls))
json.dump(urls, open(out_file, 'w'), ensure_ascii=False, indent=1)
