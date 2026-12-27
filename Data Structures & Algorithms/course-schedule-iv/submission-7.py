class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        
        course={}
        indegree=[0]*numCourses
        prereq_map={}
        course=[[] for _ in range(numCourses)]
        
        for pre,cr in prerequisites:
            course[pre].append(cr)
            indegree[cr]+=1
        prereq_map = [set() for _ in range(numCourses)]
        queue=deque()

        for i in range(len(indegree)):
            if indegree[i]==0:
                queue.append(i)
        
        while queue:
            u=queue.popleft()
            for v in course[u]:
                prereq_map[v].add(u)
                prereq_map[v].update(prereq_map[u])
                indegree[v]-=1
                if indegree[v]==0:
                    queue.append(v)
        
        return [u in prereq_map[v] for u,v in queries]



