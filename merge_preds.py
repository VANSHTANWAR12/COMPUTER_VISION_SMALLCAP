import json
import glob
import sys
import os

def merge_jsons(pattern, outfile):
    files = glob.glob(pattern)
    files = sorted(files)
    
    if not files:
        print(f"No files found matching {pattern}")
        return
        
    all_preds = []
    for f in files:
        with open(f, 'r') as fp:
            data = json.load(fp)
            all_preds.extend(data)
            
    with open(outfile, 'w') as fp:
        json.dump(all_preds, fp)
        
    print(f"Successfully merged {len(files)} files into {outfile} with {len(all_preds)} total predictions.")
    
    # Optionally remove the chunks
    # for f in files:
    #     os.remove(f)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python merge_preds.py <input_pattern> <output_file>")
        sys.exit(1)
    merge_jsons(sys.argv[1], sys.argv[2])
