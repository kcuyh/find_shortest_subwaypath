with open("subway_distance.txt", "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f]


subway_idx = dict()
linked_subway = []
#역 인덱스
idx = 0

# 2줄씩 읽되, 한 줄씩 겹치게 이동
for i in range(len(lines) - 1):
    name1, _ = lines[i].split()
    name2, distance = lines[i + 1].split()
    distance = float(distance)

    if distance == 0:
        continue

    #print(name1, name2, distance)


    #딕셔너리에 역이름 : 인덱스
    for name in [name1, name2]:
        if name not in subway_idx:
            subway_idx[name] = idx
            linked_subway.append([])   # adjacency list 준비
            idx += 1

    #역 번호 2개 가져오기
    a = subway_idx[name1]
    b = subway_idx[name2]

    #양방향 거리 기록
    linked_subway[a].append([b, distance])
    linked_subway[b].append([a, distance])

idx_to_name = {v: k for k, v in subway_idx.items()}
#print(linked_subway)

#======================================================================================= 위에 데이터 전처리

heap = [-1]
size = 0

def heapify_up():
    global size
    root = int(size/2)
    child = size
    temp = heap[child]
    childkey = heap[child][1]
    while (root >= 1):
        if heap[root][1] > childkey:
            heap[child] = heap[root]
            child = root
            root = int(root/2)
        else:
            break

    heap[child] = temp

    # print(heap)


def heapify_down(root):
    global size
    temp = heap[root]
    rootkey = heap[root]

    child = 2 * root
    while(child <= size):
        if child < size and heap[child][1] > heap[child + 1][1]:
            child += 1

        if rootkey[1] < heap[child][1]:
            break
        else:
            heap[int(child/2)] = heap[child]
            child *= 2

    heap[int(child/2)] = temp
    
    # print(heap)

def pop():
    global size
    value = heap[1]
    heap[1] = heap[size]
    heap.pop()
    size -= 1
    if(size > 1):
        heapify_down(1)
    return value








#======================================================================================= 힙 구현
def dijkstra(start, end):

    dijkstra_table = [[-1, float('inf')] for _ in range(len(linked_subway))]
    visited = [0] * (len(linked_subway))
    
    global size, heap
    heap = [-1]
    size = 0


    #힙에 인접 거리 삽입하기 [역idx, 역의 distance + 간선의 거리]
    s_idx = subway_idx[start]
    visited[s_idx] = 1
    e_idx = subway_idx[end]
    dijkstra_table[s_idx] = [s_idx, 0]
    found = 0

    if(s_idx == e_idx):
        return round(dijkstra_table[s_idx][1], 1), [idx_to_name[s_idx]]

    for i in range(len(linked_subway[s_idx])):
        ls = linked_subway[s_idx]

        if (visited[linked_subway[s_idx][i][0]] == 0) and dijkstra_table[linked_subway[s_idx][i][0]][1] > dijkstra_table[s_idx][1] + ls[i][1]:
            heap.append([linked_subway[s_idx][i][0], dijkstra_table[s_idx][1] + ls[i][1], s_idx])
            size += 1
            heapify_up()
    
    #힙에서 거리가 제일 짧은 노드를 추출하기, 힙 재배치
    node = pop()

    #table 업데이트, 도착역idx 가 table에 값을 가지고 있으면, 프로그램 종료
    if (visited[node[0]] == 0):
        dijkstra_table[node[0]] = [s_idx, node[1]]
        visited[node[0]] = 1
    
        if node[0] == e_idx:
            found = 1

    last_idx = node[0]
    while(found == 0):
        for i in range(len(linked_subway[last_idx])):
            ls = linked_subway[last_idx]

            if (visited[linked_subway[last_idx][i][0]] == 0) and dijkstra_table[linked_subway[last_idx][i][0]][1] > dijkstra_table[last_idx][1] + ls[i][1]:
                heap.append([linked_subway[last_idx][i][0], dijkstra_table[last_idx][1] + ls[i][1], last_idx])
                size += 1
                heapify_up()
        
        #힙에서 거리가 제일 짧은 노드를 추출하기, 힙 재배치
        node = pop()

        #table 업데이트, 도착역idx 가 table에 값을 가지고 있으면, 프로그램 종료
        if (visited[node[0]] == 0):
            dijkstra_table[node[0]] = [node[2], node[1]]
            visited[node[0]] = 1
        
            if node[0] == e_idx:
                found = 1

        last_idx = node[0]

    print(dijkstra_table[e_idx][1])

    path = [idx_to_name[e_idx]]
    last_idx = e_idx
    while(last_idx != s_idx):
        last_idx = dijkstra_table[last_idx][0]
        path.append(idx_to_name[last_idx])

    for i in range(len(path)-1, -1 ,-1):
        print(path[i])
    
    path.reverse()
    return round(dijkstra_table[e_idx][1], 1), path

#======================================================================================= 다익스트라



#위 인덱스로 되어있는 그래프 그리기, 인덱스로 이루어진 링크드 리스트로 만들기. 이유는 지하철 노선은 많아봤자 10개 미만으로 연결되어있으니까.


#다익스트라 알고리즘으로 최단 거리 찾기. 우리가 원하는 시작과 끝을 받은 후, 인덱스로 반환. 우리가 찾는 인덱스의 최단거리를 구하면 프로그램 종료