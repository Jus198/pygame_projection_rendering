vertexes = []
faces = []


for line in open('shuttle.obj'):
    #line = line.strip()

    if line[0] == 'v':
        vertexes.append(list(map(float,line.split(" ")[1:])))
    elif line[0] == 'f':
        faces.append(list(map(int,line.split(" ")[1:])))

print(vertexes)
print(faces)