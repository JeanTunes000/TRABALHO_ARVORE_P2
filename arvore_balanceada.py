import matplotlib.pyplot as plt
import networkx as nx


class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key


class BinaryTree:
    def __init__(self):
        self.root = None

    # -------- INORDER --------
    def inorder(self, root, arr):
        if root:
            self.inorder(root.left, arr)
            arr.append(root.val)
            self.inorder(root.right, arr)

    # -------- CRIAR ÁRVORE BALANCEADA --------
    def build_balanced(self, nums):
        if not nums:
            return None

        mid = len(nums) // 2
        root = Node(nums[mid])

        root.left = self.build_balanced(nums[:mid])
        root.right = self.build_balanced(nums[mid + 1:])

        return root

    # -------- BUSCA --------
    def search(self, root, key):
        if root is None:
            return None
        if root.val == key:
            return root
        if key < root.val:
            return self.search(root.left, key)
        return self.search(root.right, key)

    # -------- PRINT NO CONSOLE --------
    def print_tree(self, root, level=0, prefix="Root: "):
        if root:
            print("   " * level + prefix + str(root.val))
            self.print_tree(root.left, level + 1, "L--- ")
            self.print_tree(root.right, level + 1, "R--- ")

    # -------- DESENHAR ÁRVORE --------
    def plot_tree(self, root):
        if root is None:
            print("\nÁrvore vazia.")
            return

        graph = nx.DiGraph()
        pos = {}

        self._add_edges(graph, root, pos, x=0, y=0, dx=8)

        plt.figure(figsize=(12, 8))

        nx.draw(
            graph,
            pos,
            with_labels=True,
            node_size=1800,
            font_size=10,
            font_weight="bold",
            arrows=False,
        )

        plt.title("Árvore Binária de Busca Balanceada")

        # Corrige a árvore para não ficar de cabeça pra baixo
        plt.gca().invert_yaxis()

        # ✅ Agora a imagem fica aberta até você apertar ENTER
        plt.show(block=False)
        input("Pressione ENTER para continuar...")
        plt.close()

    def _add_edges(self, graph, node, pos, x, y, dx):
        if node:
            graph.add_node(node.val)
            pos[node.val] = (x, -y)

            if node.left:
                graph.add_edge(node.val, node.left.val)
                self._add_edges(graph, node.left, pos, x - dx, y - 1, dx / 2)

            if node.right:
                graph.add_edge(node.val, node.right.val)
                self._add_edges(graph, node.right, pos, x + dx, y - 1, dx / 2)


# -------- LER NÚMEROS DO ARQUIVO --------
def read_numbers_from_file(file_name):
    nums = []
    try:
        with open(file_name, "r") as file:
            for line in file:
                for part in line.split():
                    try:
                        nums.append(int(part))
                    except:
                        pass
    except:
        print("❌ Arquivo não encontrado.")
        return []
    return nums


# ================== PROGRAMA PRINCIPAL ======================

FILE_NAME = "numeros.txt"
numbers = read_numbers_from_file(FILE_NAME)

if not numbers:
    print("Nenhum número encontrado no arquivo.")
    exit()

numbers = sorted(list(set(numbers)))  # tira duplicados

tree = BinaryTree()
tree.root = tree.build_balanced(numbers)

print("\n✅ Árvore PERFEITAMENTE Balanceada Criada!\n")
tree.print_tree(tree.root)
tree.plot_tree(tree.root)


while True:
    print("\nO que deseja fazer?")
    print("1 - Buscar (e excluir se encontrar + rebalancear)")
    print("2 - Inserir número")
    print("3 - Excluir número")
    print("4 - Mostrar árvore")
    print("5 - Sair")

    option = input("Escolha: ")

    # -------- BUSCAR (E REMOVER) --------
    if option == "1":
        value = int(input("Número para buscar: "))

        result = tree.search(tree.root, value)

        if result:
            print(f"\n✅ O número {value} foi encontrado e será removido.")

            values = []
            tree.inorder(tree.root, values)
            values.remove(value)

            tree.root = tree.build_balanced(sorted(values))
        else:
            print(f"\n❌ O número {value} não foi encontrado.")

        tree.print_tree(tree.root)
        tree.plot_tree(tree.root)

    # -------- INSERIR --------
    elif option == "2":
        value = int(input("Número para inserir: "))

        values = []
        tree.inorder(tree.root, values)

        if value in values:
            print("\n⚠️ Esse número já existe!")
        else:
            values.append(value)
            tree.root = tree.build_balanced(sorted(values))
            print(f"\n✅ Número {value} inserido!")

        tree.print_tree(tree.root)
        tree.plot_tree(tree.root)

    # -------- EXCLUIR --------
    elif option == "3":
        value = int(input("Número para excluir: "))

        values = []
        tree.inorder(tree.root, values)

        if value not in values:
            print("\n❌ Número não encontrado!")
        else:
            values.remove(value)
            tree.root = tree.build_balanced(sorted(values))
            print(f"\n✅ Número {value} removido!")

        tree.print_tree(tree.root)
        tree.plot_tree(tree.root)

    # -------- MOSTRAR --------
    elif option == "4":
        tree.print_tree(tree.root)
        tree.plot_tree(tree.root)

    # -------- SAIR --------
    elif option == "5":
        print("\nPrograma encerrado.")
        break

    else:
        print("\n❌ Opção inválida!")