TREE: str = '#'

def isTree(position: str):
        if len(position) != 1:
            raise ValueError('Position is more than one character')
        return position == TREE
