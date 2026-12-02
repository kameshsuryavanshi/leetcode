class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        parent = list(range(len(s)))
        
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        
        def union(x, y):
            rootX = find(x)
            rootY = find(y)
            if rootX != rootY:
                parent[rootX] = rootY
        
        for a, b in pairs:
            union(a, b)
        
        groups = collections.defaultdict(list)
        for i, char in enumerate(s):
            groups[find(i)].append(char)
        
        for root in groups:
            groups[root].sort(reverse=True)
        
        res = []
        for i in range(len(s)):
            res.append(groups[find(i)].pop())
            
        return "".join(res)   