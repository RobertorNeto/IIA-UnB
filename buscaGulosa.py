def busca_Gulosa(grid, pos_inicial, pos_tesouro):
    from queue import PriorityQueue

    def calcularCusto(item,pos_tesouro):
        return abs(item[0]-pos_tesouro[0]) + abs(item[1] - pos_tesouro[1])
        
    def calcularLinhaColuna(i,pos_atual):
        if i == 0:
            return (pos_atual[0]-1,pos_atual[1])
        elif i == 1:
            return (pos_atual[0]+1,pos_atual[1])
        elif i == 2:
            return (pos_atual[0],pos_atual[1]-1)
        elif i == 3:
            return (pos_atual[0],pos_atual[1]+1)
        
    linhas = len(grid)
    colunas = len(grid[0])

    visited = {pos_inicial: None}
    pq = PriorityQueue()
    pq.put((0,pos_inicial))

    while not pq.empty():
        _, pos_atual = pq.get()

        if pos_atual == pos_tesouro:
            path = []
            current = pos_tesouro
            while current is not None:
                path.append(current)
                current = visited[current]
            path.reverse()
            return path
        
        for i in range(4):
            new_line,new_coluna = calcularLinhaColuna(i,pos_atual)
            newPos = (new_line, new_coluna)

            if 0 <= new_line < linhas and 0 <= new_coluna < colunas:
                item = grid[new_line][new_coluna]

                if item == '#':
                    continue

                new_custo = calcularCusto(newPos,pos_tesouro)

                if newPos not in visited:
                    visited[newPos] = pos_atual
                    pq.put((new_custo,newPos))
    return []

grid = [
    ['I', '.', 'L', 'L', 'L', '.', 'T'],
    ['.', '.', '.', 'L', '.', '.', '.'],
    ['.', '.', '.', '.', '.', '.', '.'],
]
pos_inicial = (0, 0)
pos_tesouro = (0, 6)

print(busca_Gulosa(grid, pos_inicial, pos_tesouro))