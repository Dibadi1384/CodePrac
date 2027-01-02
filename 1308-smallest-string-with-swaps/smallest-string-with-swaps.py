from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(
        self, s: str, pairs: list[list[int]]
    ) -> str:

        n = len(s)

        # Initially, every index is its own group
        parent = list(range(n))

        # Number of nodes in each group
        size = [1] * n

        def find(x):
            # If x is not the root, keep following its parent
            if parent[x] != x:

                # Path compression:
                # Connect x directly to the root
                parent[x] = find(parent[x])

            return parent[x]

        def union(a, b):

            # Find the roots of both indices
            rootA = find(a)
            rootB = find(b)

            # Already in the same group
            if rootA == rootB:
                return

            # Attach the smaller group to the larger group
            # This prevents the tree from becoming too deep
            if size[rootA] < size[rootB]:
                rootA, rootB = rootB, rootA

            parent[rootB] = rootA
            size[rootA] += size[rootB]

        # Step 1: Merge all connected indices
        for a, b in pairs:
            union(a, b)

        # Step 2: Group indices that have the same root
        groups = defaultdict(list)

        for i in range(n):
            root = find(i)
            groups[root].append(i)

        # Strings are immutable, so convert to a list
        res = list(s)

        # Step 3: Rearrange characters within each group
        for indices in groups.values():

            # Extract and sort the characters in this group
            chars = sorted(s[i] for i in indices)

            # Put the smallest characters at the smallest indices
            for i, char in zip(indices, chars):
                res[i] = char

        return "".join(res)