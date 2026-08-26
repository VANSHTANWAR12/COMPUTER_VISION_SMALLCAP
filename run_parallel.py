import subprocess
import argparse
import time
import os

def main():
    parser = argparse.ArgumentParser(description="Parallel Inference Runner")
    parser.add_argument("--total_images", type=int, required=True, help="Total number of images in the split (COCO: 40504, VizWiz: 7750)")
    parser.add_argument("--num_workers", type=int, default=8, help="Number of parallel workers")
    parser.add_argument("--infer_cmd", type=str, required=True, help="The base infer.py command string")
    
    args = parser.parse_args()
    
    chunk_size = args.total_images // args.num_workers
    processes = []
    
    print(f"Spawning {args.num_workers} workers...")
    for i in range(args.num_workers):
        start_idx = i * chunk_size
        end_idx = start_idx + chunk_size if i < args.num_workers - 1 else args.total_images
        
        # Build the command for this worker
        cmd = f"{args.infer_cmd} --start_idx {start_idx} --end_idx {end_idx}"
        print(f"Worker {i}: {cmd}")
        
        # Use shell=True for windows
        p = subprocess.Popen(cmd, shell=True)
        processes.append(p)
        
    print("Waiting for all workers to finish. This will take a while...")
    for i, p in enumerate(processes):
        p.wait()
        print(f"Worker {i} finished.")
        
    print("All workers finished processing!")

if __name__ == "__main__":
    main()
