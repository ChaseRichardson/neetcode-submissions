class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        graph = defaultdict(list)
        indegree = [0] * numCourses

        for course, pre in prerequisites:
            indegree[course] += 1
            graph[pre].append(course)


        # now we have a graph of pre -> course
        # Along with an indegree list, thus what we can do
        # is loop through the courses that depend on the prereq, decrementing as we go
        # in the indegree list, if indegree[i] == 0, we can then go to that node on the
        # graph and so on

        stack = []
        for i, numDeg in enumerate(indegree):
            if numDeg == 0:
                stack.append(i)

        while stack:
            pre = stack.pop()
            for classes in graph[pre]:
                indegree[classes] -= 1

                if indegree[classes] == 0:
                    stack.append(classes)

        print(type(indegree))
        return sum(indegree) == 0

            

        
        