import glob
import re
f = glob.glob('/input/*')[0]
for rows in re.split('[0-9 ]+\n', open(f).read())[2:]:
    total = rows.find('\n') + 1
    rows += '#' * len(rows)
    dist = [-1] * len(rows)
    start = rows.find('E')
    dist[start] = 0
    queue = [start]
    for node in queue:
        for nxt in node + 1, node - 1, node + total, node - total:
            if rows[nxt] > '#' and dist[nxt] == -1:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    print(dist[rows.find('S')], file=open('/output' + f[6:-2] + 'out', 'a'))