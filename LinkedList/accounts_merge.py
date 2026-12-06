class Solution:
    def accountsMerge(self, accounts):
        parent = {}
        email_to_name = {}

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            root_x = find(x)
            root_y = find(y)

            if root_x != root_y:
                parent[root_y] = root_x

        # Initialize emails and merge connected emails
        for account in accounts:
            name = account[0]
            first_email = account[1]

            for email in account[1:]:
                if email not in parent:
                    parent[email] = email

                email_to_name[email] = name
                union(first_email, email)

        # Group emails by their root
        groups = {}

        for email in parent:
            root = find(email)

            if root not in groups:
                groups[root] = []

            groups[root].append(email)

        # Build final answer
        result = []

        for root, emails in groups.items():
            result.append([
                email_to_name[root],
                *sorted(emails)
            ])

        return result
