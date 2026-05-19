import os
import json

directory = "/home/dharshan/Documents/arkEngine/java"

for i in range(1, 6):
    filename = f"java-unit-{i}.txt"
    filepath = os.path.join(directory, filename)
    with open(filepath, "r") as f:
        content = f.read()
    
    decoder = json.JSONDecoder()
    pos = 0
    content = content.strip()
    objects = []
    while pos < len(content):
        while pos < len(content) and content[pos].isspace():
            pos += 1
        if pos >= len(content):
            break
        try:
            obj, index = decoder.raw_decode(content, pos)
            objects.append(obj)
            pos = index
        except json.JSONDecodeError as e:
            # try to recover by skipping to next {
            next_pos = content.find('{', pos)
            if next_pos != -1:
                pos = next_pos
            else:
                break
            
    has_id = False
    for obj in objects:
        if 'id' in obj:
            has_id = True
            break
    print(f"{filename} has id: {has_id}, num objects: {len(objects)}")
