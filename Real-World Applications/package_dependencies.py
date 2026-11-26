"""
Real-world use:
Topological Sort → Package managers and build systems.

If package A depends on B, B must be installed first.
Topological Sort finds a valid order that respects all
these dependencies.
"""

from collections import deque


dependencies = {
    "App": ["React"],
    "React": ["some-library"],
    "some-library": [],
    "Express": ["some-library"],
}


def install_order(dependencies):
    # Count how many dependencies each package has
    indegree = {package: 0 for package in dependencies}

    for package in dependencies:
        for dependency in dependencies[package]:
            indegree[package] += 1

    # Packages with no dependencies can go first
    queue = deque(
        package for package in dependencies
        if indegree[package] == 0
    )

    order = []

    while queue:
        package = queue.popleft()
        order.append(package)

        for other_package in dependencies:
            if package in dependencies[other_package]:
                indegree[other_package] -= 1

                if indegree[other_package] == 0:
                    queue.append(other_package)

    return order


print(install_order(dependencies))