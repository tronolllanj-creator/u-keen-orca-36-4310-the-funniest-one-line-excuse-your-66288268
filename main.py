import os
import sys

TEXT = "I brewed decaf through my brass portafilter this Monday because your brutal optimism deserves chemical sedation."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = ''.join([TEXT, chr(10)])
    
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError("Content validation failed")
        
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(f"{out_path} ({len(content)} chars)")

if __name__ == "__main__":
    main()
