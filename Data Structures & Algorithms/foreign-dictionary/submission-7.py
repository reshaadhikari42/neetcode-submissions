class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj_list = {}
        for word in words:
            for c in word:
                adj_list[c] = set()

        for i in range(len(words) - 1):
            first = words[i]
            second = words[i + 1]
            minLength = min(len(first), len(second))
            if second == first[0:minLength] and len(first) > len(second):
                return ''
            else:
                for j in range(minLength): #works when 'z','z' string. they can be exact same strings
                    if first[j] != second[j]: #found
                        adj_list[first[j]].add(second[j])
                        break

        # adj list complete here, now topological sort
        visited, visiting = set(), set()
        stack = []

        def dfs(node):
            if node in visited:
                return True
            if node in visiting:
                return False
            visiting.add(node)
            if node in adj_list and len(adj_list[node]) > 0:
                for nei in adj_list[node]:
                    if not dfs(nei):
                        return False
            visited.add(node)
            stack.append(node)
            return True

        for each in adj_list:
            if not dfs(each):
                return ''

        return ''.join(stack[::-1])