# Kacper Latkowski index 10173
class BST:
    def __init__(this):
        this.root = None

    def add(this, key):

        if this.root is None:
            this.root = {
                'key': key,
                'left': None,
                'right': None
            }
            return True

        node = this.root

        while True:
            if key == node['key']:
                return False

            elif key < node['key']:
                if node['left'] is None:
                    node['left'] = {
                        'key': key,
                        'left': None,
                        'right': None
                    }
                    return True
                node = node['left']

            else:
                if node['right'] is None:
                    node['right'] = {
                        'key': key,
                        'left': None,
                        'right': None
                    }
                    return True
                node = node['right']

    def contains(this, key):
        node = this.root

        while node is not None:
            if key == node['key']:
                return True
            elif key < node['key']:
                node = node['left']
            else:
                node = node['right']

        return False


# ===== WYWOŁANIE =====

bst = BST()

print(bst.add(10))
print(bst.add(5))
print(bst.add(15))
print(bst.add(10))
print(bst.contains(5))
print(bst.contains(7))
print(bst.contains(15)) 