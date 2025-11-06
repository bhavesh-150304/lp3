import heapq

class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq


def huffman_encoding(chars, freqs):
    heap = []
    for i in range(len(chars)):
        heapq.heappush(heap, Node(chars[i], freqs[i]))

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        merged = Node(None, left.freq + right.freq)
        merged.left = left
        merged.right = right

        heapq.heappush(heap, merged)

    root = heap[0]
    codes = {}
    generate_codes(root, "", codes)
    return codes


def generate_codes(node, current_code, codes):
    if node is None:
        return
    if node.char is not None:
        codes[node.char] = current_code
        return
    generate_codes(node.left, current_code + "0", codes)
    generate_codes(node.right, current_code + "1", codes)


if __name__ == "__main__":
    chars = ['A', 'B', 'C', 'D', 'E', 'F']
    freqs = [5, 9, 12, 13, 16, 45]

    print("Characters:", chars)
    print("Frequencies:", freqs)

    huffman_codes = huffman_encoding(chars, freqs)

    print("\nHuffman Codes:")
    for char, code in huffman_codes.items():
        print(f"{char}: {code}")
