class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        dependencies={}
        for i in range(numCourses):
            dependencies[i]=[]

        for a,b in prerequisites:
            dependencies[a].append(b)
        
        
        safe=set()
        visited=set()

        def dfs(course):
            if course in safe:
                return True
            if course in visited:
                return False
            visited.add(course)
            for i in dependencies[course]:
                if dfs(i) is False:
                    return False
            safe.add(course)
            visited.discard(course)
        
        for i in range(numCourses):
            if dfs(i) is False:
                return False     
        return True
            