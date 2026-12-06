class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:

        graph = defaultdict(list)
        inoutdeg = defaultdict(int)

        for st,end in pairs:
            graph[st].append(end)
            inoutdeg[st]+=1
            inoutdeg[end]-=1
        
        startNode = pairs[0][0]

        for node in inoutdeg:
            if inoutdeg[node] ==1:
                startNode = node
                break

        path = []
        def dfs(curr):
            while graph[curr]:
                nextNode = graph[curr].pop()
                dfs(nextNode)
                path.append((curr,nextNode))

        dfs(startNode)
        return path[::-1]