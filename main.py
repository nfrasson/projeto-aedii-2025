# Módulos 1, 2, 3 e 4: Implementação, Geração de Dados, Framework de Teste e Visualização
# Este arquivo contém a aplicação completa para comparar o desempenho
# das estruturas de dados e visualizar os resultados.

import random
import time
import sys
import matplotlib.pyplot as plt
import pandas as pd

# Aumenta o limite de recursão do Python para lidar com árvores grandes
sys.setrecursionlimit(2000000)

# --------------------------------------------------------------------------
# 1.1. Estrutura Não Indexada (Baseline)
# --------------------------------------------------------------------------
class NonIndexedList:
    """
    Simula uma estrutura não indexada usando uma lista Python.
    A busca (search) tem complexidade O(n), pois precisa percorrer
    a lista para encontrar um elemento (full scan).
    """
    def __init__(self):
        self.data = []
        self.rotations = 0 # Para compatibilidade de interface

    def insert(self, key, value):
        """Insere um par chave-valor."""
        self.data.append((key, value))

    def search(self, key):
        """Busca um valor pela chave, percorrendo a lista."""
        for k, v in self.data:
            if k == key:
                return v
        return None
    
    def __str__(self):
        return f"NonIndexedList with {len(self.data)} items."

# --------------------------------------------------------------------------
# 1.2. Estrutura Indexada: Árvore AVL
# --------------------------------------------------------------------------
class NodeAVL:
    """Nó para a Árvore AVL."""
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.height = 1

class AVLTree:
    """
    Implementação da Árvore AVL auto-balanceável.
    """
    def __init__(self):
        self.root = None
        self.rotations = 0

    def _get_height(self, node):
        if not node:
            return 0
        return node.height

    def _get_balance(self, node):
        if not node:
            return 0
        return self._get_height(node.left) - self._get_height(node.right)

    def _right_rotate(self, z):
        self.rotations += 1
        y = z.left
        T3 = y.right
        y.right = z
        z.left = T3
        z.height = 1 + max(self._get_height(z.left), self._get_height(z.right))
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))
        return y

    def _left_rotate(self, z):
        self.rotations += 1
        y = z.right
        T2 = y.left
        y.left = z
        z.right = T2
        z.height = 1 + max(self._get_height(z.left), self._get_height(z.right))
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))
        return y

    def insert(self, key, value):
        self.root = self._insert_recursive(self.root, key, value)

    def _insert_recursive(self, root, key, value):
        if not root:
            return NodeAVL(key, value)
        elif key < root.key:
            root.left = self._insert_recursive(root.left, key, value)
        else:
            root.right = self._insert_recursive(root.right, key, value)

        root.height = 1 + max(self._get_height(root.left), self._get_height(root.right))
        balance = self._get_balance(root)

        if balance > 1 and key < root.left.key:
            return self._right_rotate(root)
        if balance < -1 and key > root.right.key:
            return self._left_rotate(root)
        if balance > 1 and key > root.left.key:
            root.left = self._left_rotate(root.left)
            return self._right_rotate(root)
        if balance < -1 and key < root.right.key:
            root.right = self._right_rotate(root.right)
            return self._left_rotate(root)

        return root

    def search(self, key):
        return self._search_recursive(self.root, key)

    def _search_recursive(self, root, key):
        if not root or root.key == key:
            return root.value if root else None
        if key < root.key:
            return self._search_recursive(root.left, key)
        return self._search_recursive(root.right, key)
    
    def __str__(self):
        return f"AVLTree with {self.rotations} rotations."

# --------------------------------------------------------------------------
# 1.3. Estrutura Indexada: Árvore Rubro-Negra
# --------------------------------------------------------------------------
class NodeRBT:
    """Nó para a Árvore Rubro-Negra."""
    def __init__(self, key, value, color="RED"):
        self.key = key
        self.value = value
        self.parent = None
        self.left = None
        self.right = None
        self.color = color

class RedBlackTree:
    """
    Implementação da Árvore Rubro-Negra auto-balanceável.
    """
    def __init__(self):
        self.TNULL = NodeRBT(0, 0, color="BLACK")
        self.root = self.TNULL
        self.rotations = 0

    def _left_rotate(self, x):
        self.rotations += 1
        y = x.right
        x.right = y.left
        if y.left != self.TNULL:
            y.left.parent = x
        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y

    def _right_rotate(self, x):
        self.rotations += 1
        y = x.left
        x.left = y.right
        if y.right != self.TNULL:
            y.right.parent = x
        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y
        y.right = x
        x.parent = y

    def insert(self, key, value):
        node = NodeRBT(key, value)
        node.parent = None
        node.left = self.TNULL
        node.right = self.TNULL
        node.color = "RED"
        y = None
        x = self.root
        while x != self.TNULL:
            y = x
            if node.key < x.key:
                x = x.left
            else:
                x = x.right
        node.parent = y
        if y is None:
            self.root = node
        elif node.key < y.key:
            y.left = node
        else:
            y.right = node
        if node.parent is None:
            node.color = "BLACK"
            return
        if node.parent.parent is None:
            return
        self._fix_insert(node)

    def _fix_insert(self, k):
        while k.parent.color == "RED":
            if k.parent == k.parent.parent.right:
                u = k.parent.parent.left
                if u.color == "RED":
                    u.color = "BLACK"
                    k.parent.color = "BLACK"
                    k.parent.parent.color = "RED"
                    k = k.parent.parent
                else:
                    if k == k.parent.left:
                        k = k.parent
                        self._right_rotate(k)
                    k.parent.color = "BLACK"
                    k.parent.parent.color = "RED"
                    self._left_rotate(k.parent.parent)
            else:
                u = k.parent.parent.right
                if u.color == "RED":
                    u.color = "BLACK"
                    k.parent.color = "BLACK"
                    k.parent.parent.color = "RED"
                    k = k.parent.parent
                else:
                    if k == k.parent.right:
                        k = k.parent
                        self._left_rotate(k)
                    k.parent.color = "BLACK"
                    k.parent.parent.color = "RED"
                    self._right_rotate(k.parent.parent)
            if k == self.root:
                break
        self.root.color = "BLACK"

    def search(self, key):
        node = self.root
        while node != self.TNULL and key != node.key:
            if key < node.key:
                node = node.left
            else:
                node = node.right
        return node.value if node != self.TNULL else None

    def __str__(self):
        return f"RedBlackTree with {self.rotations} rotations."

# --------------------------------------------------------------------------
# 2. Geração de Dados de Entrada
# --------------------------------------------------------------------------
def generate_keys(n):
    """Gera 'n' chaves únicas e aleatórias."""
    print(f"Gerando {n} chaves únicas e aleatórias...")
    max_key_value = n * 10
    keys = random.sample(range(1, max_key_value + 1), n)
    print("Geração de chaves concluída.")
    return keys

# --------------------------------------------------------------------------
# 3. Execução dos Experimentos (Framework de Teste)
# --------------------------------------------------------------------------
def run_experiment(struct_class, scenario, keys):
    """
    Executa um experimento para uma dada estrutura e cenário.

    Args:
        struct_class: A classe da estrutura de dados a ser testada (ex: AVLTree).
        scenario (str): 'write-heavy' ou 'read-heavy'.
        keys (list): A lista de chaves a serem usadas no experimento.

    Returns:
        dict: Um dicionário com os resultados ('time' e 'rotations').
    """
    struct_instance = struct_class()
    
    if scenario == 'write-heavy':
        start_time = time.perf_counter()
        for key in keys:
            struct_instance.insert(key, f"valor_{key}")
        end_time = time.perf_counter()
        
        return {
            "time": end_time - start_time,
            "rotations": struct_instance.rotations
        }
        
    elif scenario == 'read-heavy':
        # Fase de população (não cronometrada para este cenário)
        for key in keys:
            struct_instance.insert(key, f"valor_{key}")
        
        # Seleciona um subconjunto de chaves para buscar
        keys_to_search = random.sample(keys, len(keys) // 10) # Busca 10% das chaves
        
        start_time = time.perf_counter()
        for key in keys_to_search:
            struct_instance.search(key)
        end_time = time.perf_counter()
        
        return {
            "time": end_time - start_time,
            "rotations": struct_instance.rotations # Rotações da fase de população
        }

# --------------------------------------------------------------------------
# 4. Análise e Visualização dos Resultados (LÓGICA ATUALIZADA)
# --------------------------------------------------------------------------
def plot_results(results_df):
    """
    Plota os resultados dos experimentos com escalas ajustadas para melhor visualização.

    Args:
        results_df (pd.DataFrame): DataFrame com os resultados dos testes.
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 7))
    fig.suptitle('Análise de Desempenho: Tempo de Execução vs. Tamanho da Entrada', fontsize=16)

    # --- Gráfico 1: Cenário Write-Heavy ---
    ax1.set_title('Cenário: Escrita Intensiva (Write-Heavy)')
    write_df = results_df[results_df['scenario'] == 'write-heavy']
    for struct_name in write_df['structure'].unique():
        struct_df = write_df[write_df['structure'] == struct_name]
        ax1.plot(struct_df['size'], struct_df['time'], marker='o', linestyle='-', label=struct_name)
    
    ax1.set_xlabel('Tamanho da Entrada (Nº de Itens)')
    ax1.set_ylabel('Tempo de Execução (segundos)')
    ax1.legend()
    ax1.grid(True, which='both', linestyle='--', linewidth=0.5)
    ax1.set_xscale('log') 
    ax1.set_yscale('linear')

    # --- Gráfico 2: Cenário Read-Heavy ---
    ax2.set_title('Cenário: Leitura Intensiva (Read-Heavy)')
    read_df = results_df[results_df['scenario'] == 'read-heavy']
    
    # CORREÇÃO: Itera sobre todas as estruturas disponíveis nos dados de leitura
    # para garantir que a Lista Não Indexada seja plotada quando seus dados existirem.
    for struct_name in read_df['structure'].unique():
        struct_df = read_df[read_df['structure'] == struct_name]
        if not struct_df.empty:
            ax2.plot(struct_df['size'], struct_df['time'], marker='o', linestyle='-', label=struct_name)

    ax2.set_xlabel('Tamanho da Entrada (Nº de Itens)')
    ax2.set_ylabel('Tempo de Execução (segundos)')
    ax2.legend()
    ax2.grid(True, which='both', linestyle='--', linewidth=0.5)
    ax2.set_xscale('log')
    ax2.set_yscale('linear')


    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.show()

# --- Bloco Principal de Execução ---
if __name__ == '__main__':
    
    # Define os tamanhos dos inputs para os testes
    input_sizes = [10000, 50000, 100000, 200000, 1000000, 10000000]
    structures_to_test = [
        ("Lista Não Indexada", NonIndexedList),
        ("Árvore AVL", AVLTree),
        ("Árvore Rubro-Negra", RedBlackTree)
    ]
    scenarios = ['write-heavy', 'read-heavy']
    
    all_results = []

    # Executa os experimentos
    for size in input_sizes:
        print(f"\n--- INICIANDO TESTES PARA {size:,} ITENS ---")
        generated_keys = generate_keys(size)
        
        for name, struct_class in structures_to_test:
            for scenario in scenarios:
                print(f"  - Testando: {name} | Cenário: {scenario}")
                
                # A lista não indexada é muito lenta para volumes grandes.
                # Pulamos os testes para economizar tempo.
                if struct_class == NonIndexedList and size > 100000:
                    print("    -> Pulado (muito lento para este tamanho)")
                    continue

                result = run_experiment(struct_class, scenario, generated_keys)
                result['structure'] = name
                result['size'] = size
                result['scenario'] = scenario
                all_results.append(result)

    # Converte a lista de resultados em um DataFrame do Pandas
    results_df = pd.DataFrame(all_results)

    # Imprime a tabela de resultados
    print("\n\n--- TABELA DE RESULTADOS FINAIS ---")
    header = f"{'Estrutura':<22} | {'Tamanho':>12} | {'Cenário':<15} | {'Tempo (s)':>12} | {'Rotações':>12}"
    print(header)
    print("-" * (len(header) + 2))
    
    for index, res in results_df.iterrows():
        print(f"{res['structure']:<22} | {res['size']:>12,} | {res['scenario']:<15} | {res['time']:>12.4f} | {res['rotations']:>12,}")

    # Plota os gráficos
    if not results_df.empty:
        plot_results(results_df)
