from queues import queue


class Node:
    def __init__(self, value, height=1):
        self.value = value
        self.left = None
        self.right = None
        self.height = height


class Binary_tree:
    def __init__(self):
        self.root = None
        self.dummy_root = None
        self.unsorted_root = None
        
    def read_data(self):
        file = open("linkedlist_input.txt", "r")

        while True:
            line = file.readline()

            if line == '':
                break

            if line.strip() == '':
                continue

            data = int(line.strip())
            self.root = self.balance_tree(self.root, data)

        file.close()

    def read_unsorted_data(self):
        file = open("Linkedlist_input.txt", "r")

        while True:
            line = file.readline()

            if line == '':
                break

            if line.strip() == '':
                continue

            data = int(line)
            self.unsorted_root = self.unsorted_insert(self.unsorted_root, data)

        file.close()

    def insert(self, root, value, height):
        if root is None:
            return Node(value, height)

        if value > root.value:
            root.right = self.insert(root.right, value, height + 1)

        elif value <= root.value:
            root.left = self.insert(root.left, value, height + 1)

        return root

    def insert_dummys(self, root, depth=1, maxdepth=None):
        if root is None:
            return None

        if maxdepth is None:
            maxdepth = self.find_depth_recursive(root)

        dummy_root = Node(root.value, depth)

        if depth < maxdepth:
            if root.left is None:
                dummy_root.left = Node(-1, depth + 1)
            else:
                dummy_root.left = self.insert_dummys(root.left, depth + 1, maxdepth)

            if root.right is None:
                dummy_root.right = Node(-1, depth + 1)
            else:
                dummy_root.right = self.insert_dummys(root.right, depth + 1, maxdepth)

        return dummy_root

    def unsorted_insert(self, unsorted_root, value):
        if unsorted_root is None:
            return Node(value)

        unsorted_root.right = self.unsorted_insert(unsorted_root.right, value)
        unsorted_root.left = self.unsorted_insert(unsorted_root.left, value)

        return unsorted_root

    def remove(self, root, value):
        if root is None:
            return None

        # Find the number
        if value < root.value:
            root.left = self.remove(root.left, value)

        elif value > root.value:
            root.right = self.remove(root.right, value)

        else:
            # THREE CASES

            # Case 1, no children
            # This also works with the C2 code because root.left is still None,
            # so it would replace itself with None.

            # Case 2, 1 child
            if root.left == None:
                return root.right

            elif root.right == None:
                return root.left

            # Case 3, 2 children
            successor = root.right

            while successor.left:
                successor = successor.left

            root.value = successor.value

            # Finds the double guy
            root.right = self.remove(root.right, successor.value)

        return root

    def find_nearest_ancestor_recursion(self, root, value, path):
        if root is None:
            return

        path.append(root.value)

        if value < root.value:
            self.find_nearest_ancestor_recursion(root.left, value, path)

        elif value > root.value:
            self.find_nearest_ancestor_recursion(root.right, value, path)

    def find_nearest_ancestor(self, root, value, value2):
        path1 = []
        path2 = []

        self.find_nearest_ancestor_recursion(root, value, path1)
        self.find_nearest_ancestor_recursion(root, value2, path2)

        i = 0

        while i < len(path1) and i < len(path2):
            if path1[i] != path2[i]:
                return path1[i - 1]

            i += 1

        return path1[i - 1]

    def inorder_print(self, root):
        if root is None:
            return

        self.inorder_print(root.left)
        print(root.value)
        self.inorder_print(root.right)

    def find_depth_recursive(self, root):
        if root is None:
            return 0

        left_down = self.find_depth_recursive(root.left)
        right_down = self.find_depth_recursive(root.right)

        return 1 + max(left_down, right_down)

    def find_depth(self, root):
        print(self.find_depth_recursive(root))
        return self.find_depth_recursive(root)

    def DFS_recursion(self, root, value):
        if root is None:
            return False

        if root.value == value:
            return True

        if self.DFS_recursion(root.left, value):
            return True

        if self.DFS_recursion(root.right, value):
            return True

        return False

    def DFS(self, unsorted_root, value):
        if self.DFS_recursion(unsorted_root, value) == True:
            print("your number is in the tree")

        else:
            print("your number is not in the tree, try a different value?")

        return self.DFS_recursion(unsorted_root, value)

    def BFS(self, root):
        if root == None:
            print("nothing in tree")
            return

        value = int(input("Input a number you would like to find: "))

        q = queue()
        q.enqeue(root)

        while q.head != None:
            current = q.deqeue()

            if current.value == value:
                print("Your value is in the tree!!!!")
                return True

            if current.left != None:
                q.enqeue(current.left)

            if current.right != None:
                q.enqeue(current.right)

        print("Your value is not in the tree :(")
        return False

    def get_height(self, root):
        if root == None:
            return 0

        return root.height

    def right_rotate(self, root):
        new_root = root.left
        old_root = new_root.right

        new_root.right = root
        root.left = old_root

        root.height = 1 + max(
            self.get_height(root.left),
            self.get_height(root.right)
        )

        new_root.height = 1 + max(
            self.get_height(new_root.left),
            self.get_height(new_root.right)
        )

        return new_root

    def left_rotate(self, root):
        new_root = root.right
        old_root = new_root.left

        new_root.left = root
        root.right = old_root

        root.height = 1 + max(
            self.get_height(root.left),
            self.get_height(root.right)
        )

        new_root.height = 1 + max(
            self.get_height(new_root.left),
            self.get_height(new_root.right)
        )

        return new_root
    
    def balance_tree(self, root, value):
        if root == None:
            return Node(value)

        # Finds spot and places it there
        if value > root.value:
            root.right = self.balance_tree(root.right, value)

        # Also finds spot and places it
        elif value <= root.value:
            root.left = self.balance_tree(root.left, value)

        # Checks height again
        root.height = 1 + max(self.get_height(root.left),self.get_height(root.right))

        # Balanced factor
        balanced_factor = (self.get_height(root.left) - self.get_height(root.right))

        if balanced_factor < -1 and value > root.right.value:
            return self.left_rotate(root)
        elif balanced_factor > 1 and value <= root.left.value:
            return self.right_rotate(root)
        elif balanced_factor > 1 and value > root.left.value:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)
        elif balanced_factor < -1 and value <= root.right.value:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)
        
                
                
        return root

    def print_tree_visual(self, root, dummy_root):
        dummy_root = self.insert_dummys(root)

        if dummy_root is None:
            return

        q = queue()
        q.enqeue(dummy_root)

        lowest_height = dummy_root.height

        # Find lowest height
        temp = queue()
        temp.enqeue(dummy_root)

        while temp.head != None:
            current = temp.deqeue()

            if current.height > lowest_height:
                lowest_height = current.height

            if current.left != None:
                temp.enqeue(current.left)

            if current.right != None:
                temp.enqeue(current.right)

        current_height = dummy_root.height
        space = 2 ** lowest_height

        while q.head != None:
            current = q.deqeue()

            if current.left != None:
                q.enqeue(current.left)

            if current.right != None:
                q.enqeue(current.right)

            if current_height != current.height:
                power = lowest_height - current.height
                space = 2 * 2 ** power

                print("\n", end="")
                current_height = current.height
                print(" " * space, end="")

            if current_height == 1:
                print(" " * (2 ** lowest_height - current.height), end="")

                if current.value != -1:
                    print(current.value, end="")

                continue

            if current.value != -1:
                print(current.value, end="")

            print(" " * (2 * space), end="")

    def print_tree(self, root):
        if root is None:
            return

        print(root.value)
        self.print_tree(root.left)
        self.print_tree(root.right)

    def Main_loop(self, root):
        self.print_tree(root)


tree = Binary_tree()
tree.read_data()
tree.dummy_root = tree.insert_dummys(tree.root)
tree.print_tree_visual(tree.root, tree.dummy_root)