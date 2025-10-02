# make a node (essentially defined by a list of parents and children of other nodes)
# make subtypes of nodes with more structure (tags{mh, ph, career, love, ...}, content, do/doing/done, ...)
    # add creation and modification time(s) to nodes
# graphs are going to have to be their own class
    # some methods I'll want to include are: isDirected, complete, isConnected, ...
# make it viewable

class Node:
    """A node in an arbitrary (directed) graph."""
    def __init__(self, edges=[], name=""):      # scope: are listst the best iterable for this?
        # scope: what about the type thingy when defining functions like __init__(self, edges::list, name::str) or smtn like that
        # scope: I feel like the whole default factory / data classes thingy is probably useful here for assigning things correctly
        # scope: assert edges is list of nodes
        self.edges = edges
        self.name = name

    def addEdge(self, x):
        # scope: assert x is a node
        self.edges.append(x)

    def delEdge(self, x):
        # scope: assert x is a node
        self.edges.remove(x)    # scope: is this correct syntax?

    def __repr__(self):
        # TENTATIVE
        edges = ""
        for edge in self.edges:
            edges += edge.name
            edges += "   "
        return edges

    def __str__(self):
        return self.name   # scope: if empty return something else


class Graph:
    """A set of nodes, allows various nice operatios"""
    def __init__(self, *args):      # scope: is this the right syntax?
        # scope: assert all args are nodes
        self.nodes = list(args)

    def addNode(self, x):
        # scope: assert x isa node
        self.nodes.append(x)

    def dirConnect(self, x, y):
        # scope: assert x and y are in self.nodes
        x.edges.append(y)

    def symConnect(self, x, y):
        self.dirConnect(x, y)
        self.dirConnect(y, x)

class Note(Node):
    """a node with a title and text. and a status. """
    def __init__(self, ):

n1 = Node()
n2 = Node([n1])
n3 = Node([n1, n2])

g = Graph(n1, n2)
print(type(g.nodes))


## Syntax:
## __init__, __repr__, and __str__
## that class functions need self as an arg
