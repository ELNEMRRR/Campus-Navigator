import heapq

names = {"A":"Server Room","B":"Lab 1","C":"Lab 2","D":"Hall 1","E":"Hall 2","F":"Library"}

edges = [("A","B",4),("A","C",3),("B","C",2),("B","D",7),("C","D",5),
         ("C","E",8),("D","E",2),("D","F",6),("E","F",3)]

graph = {v:[] for v in names}
for u,v,w in edges:
    graph[u].append((v,w))
    graph[v].append((u,w))

def dijkstra(graph,s):
    d = {v:float("inf") for v in graph}
    par = {}
    d[s]=0
    Q = [(0,s)]
    done = set()
    while Q:
        x,u = heapq.heappop(Q)
        if u in done: continue
        done.add(u)
        print("Settle",u,"d =",d[u])
        for v,w in graph[u]:
            if d[u]+w < d[v]:
                print("  ",v,":",d[u],"+",w,"=",d[u]+w,"<",d[v])
                d[v] = d[u]+w
                par[v]=u
                heapq.heappush(Q,(d[v],v))
    return d,par

def get_path(par,s,t):
    p=[t]
    while p[-1]!=s:
        p.append(par[p[-1]])
    p.reverse()
    return p

s="A"
d,par=dijkstra(graph,s)
print()
for v in names:
    print(names[v],"d =",d[v]," path:"," -> ".join(get_path(par,s,v)))