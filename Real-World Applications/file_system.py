"""
Real-world use:
Tree → File systems.

Folders can contain many files and subfolders,
creating a hierarchy that naturally fits a tree.
"""


class Folder:
    def __init__(self, name):
        self.name = name
        self.children = []


root = Folder("Projects")

web = Folder("Web")
mobile = Folder("Mobile")
backend = Folder("Backend")

root.children.append(web)
root.children.append(mobile)
root.children.append(backend)

for folder in root.children:
    print(folder.name)