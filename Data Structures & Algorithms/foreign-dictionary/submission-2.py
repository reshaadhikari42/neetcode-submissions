class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj_list = {}
        for word in words:
            for c in word:
                adj_list[c] = set() #need to have every char on adj_list

        for i in range(len(words)-1):
            minLen = min(len(words[i]), len(words[i+1]))
            if len(words[i]) > len(words[i+1]) and words[i][0:minLen] == words[i+1][0:minLen]:      
                return ''

            for j in range(minLen):
                if words[i][j] != words[i+1][j]: #found the nodes
                    adj_list[words[i][j]].add(words[i+1][j]) 
                    break


        #graph is now made so use topological sort
        #visit all neighbor nodes before visiting source
        stack = []
        visiting, visited = set(), set()
        def dfs(src):
            if src in visited: return True
            if src in visiting: return False #cycle
            visiting.add(src)
            for nei in adj_list[src]:
                if not dfs(nei):
                    return False
            visited.add(src)
            visiting.remove(src)
            stack.append(src)
            return True
        
        for c in adj_list:
            if not dfs(c): #invalid cycle detected
                return ''
        
        return ''.join(stack[::-1])
        

                



        