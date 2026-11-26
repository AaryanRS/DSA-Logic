"""
Real-world use:
Graph → Social networks.

Each user is a node, and a connection/friendship
between two users is an edge.
"""

social_network = {
    "Aaryan": ["Rahul", "Aman"],
    "Rahul": ["Aaryan", "Priya"],
    "Aman": ["Aaryan"],
    "Priya": ["Rahul"],
}

print(social_network["Aaryan"])