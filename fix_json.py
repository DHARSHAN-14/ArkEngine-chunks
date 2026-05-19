import os
import json
from collections import OrderedDict

directory = "/home/dharshan/Documents/arkEngine/java"

def process_file(file_index):
    filename = f"java-unit-{file_index}.txt"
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
            # find next {
            next_pos = content.find('{', pos)
            if next_pos != -1:
                pos = next_pos
            else:
                break
                
    # Now fix the objects
    fixed_objects = []
    for i, obj in enumerate(objects):
        new_obj = OrderedDict()
        new_obj["id"] = i + 1
        
        # copy existing fields
        for k, v in obj.items():
            if k == "id":  # skip if it already has id
                continue
            new_obj[k] = v
            
        fixed_objects.append(new_obj)
        
    out_filename = filename.replace(".txt", ".json")
    out_filepath = os.path.join(directory, out_filename)
    with open(out_filepath, "w") as f:
        json.dump(fixed_objects, f, indent=2)
        
    print(f"File: {out_filename} | Total Objects: {len(fixed_objects)}")

for i in range(1, 6):
    process_file(i)

print("All files processed.")
