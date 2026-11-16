class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj_list = {}
        #defaultdict only creates key for what we add, but here we need empty keys for characters that do't have nodes
        #so instead do this
        for w in words:
            for c in w:
                adj_list[c] = set()

        #creating adjacency list but also checking the prefix case
        for i in range(len(words)-1):
            minLength = min(len(words[i]), len(words[i+1]))
            if len(words[i]) > len(words[i+1]) and words[i][0:minLength] == words[i+1][0:minLength]: #word[i+1] is prefix but comes later
                return '' #invalid case

            #if not invalid
            for j in range(minLength):
                if words[i][j] != words[i+1][j]:
                    adj_list[words[i][j]].add(words[i+1][j])
                    break #we break out after finding the first different character

            #all above code to create graph. now we have graph and just want to do topological sort
        visited, visiting = set(), set()
        stack = []
            #Topological sort uses dfs
        def dfs(c):
            if c in visited:
                return True
            if c in visiting:
                return False

            visiting.add(c)
            for nei in adj_list[c]:
                if not dfs(nei):
                    return False
            stack.append(c)
            visiting.remove(c)
            visited.add(c)
            return True

            #calling dfs
        for c in adj_list:
            if not dfs(c): #if it has a cycle, its invalid
                return ''

        return ''.join(stack[::-1])
        