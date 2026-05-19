import os
import json
from collections import OrderedDict

base_dir = "/home/dharshan/Documents/arkEngine"

# Create directories
os.makedirs(os.path.join(base_dir, "c"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "cpp"), exist_ok=True)

def process_file(filename, output_folder):
    filepath = os.path.join(base_dir, filename)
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
                
    # Fix objects: add 'id' sequentially
    fixed_objects = []
    for i, obj in enumerate(objects):
        new_obj = OrderedDict()
        new_obj["id"] = i + 1
        
        for k, v in obj.items():
            if k == "id":
                continue
            new_obj[k] = v
            
        fixed_objects.append(new_obj)
        
    out_filename = filename.replace(".txt", ".json")
    out_filepath = os.path.join(base_dir, output_folder, out_filename)
    with open(out_filepath, "w") as f:
        json.dump(fixed_objects, f, indent=2)
        
    print(f"File: {out_filename} in {output_folder}/ | Total Objects: {len(fixed_objects)}")

for i in range(1, 6):
    process_file(f"C-unit-{i}.txt", "c")
    process_file(f"CPP-unit-{i}.txt", "cpp")

print("All C and CPP files processed successfully.")
