# encode.py — FINAL WORKING VERSION (fixes path issues forever)
import base64
import gzip
import os

def encode_python_file_to_base64(input_file, output_file=None, compress=True):
    # === AUTOMATICALLY FIX THE PATH ===
    # This makes it work no matter where you run the script from
    script_dir = os.path.dirname(os.path.abspath(__file__))
    full_path = os.path.join(script_dir, input_file)
    
    # Debug: show what path we're actually trying
    print(f"[DEBUG] Looking for file at: {full_path}")
    if not os.path.exists(full_path):
        print("[ERROR] File does NOT exist at that path!")
        print(f"[INFO] Current working directory: {os.getcwd()}")
        print(f"[INFO] Files in current folder: {os.listdir('.')}")
        return

    try:
        with open(full_path, "rb") as f:
            original_bytes = f.read()

        if compress:
            payload_bytes = gzip.compress(original_bytes)
            print(f"[+] Original size : {len(original_bytes)} bytes")
            print(f"[+] Compressed size: {len(payload_bytes)} bytes")
        else:
            payload_bytes = original_bytes

        final_string = base64.b64encode(payload_bytes).decode("utf-8")

        if output_file:
            out_path = os.path.join(script_dir, output_file)
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(final_string)
            print(f"[+] Base64 saved to: {out_path}")

        print("\n" + "="*60)
        print("COPY THIS LINE INTO YOUR TROJAN:")
        print("="*60)
        print(f'blob = "{final_string}"')
        print("="*60)

        return final_string

    except Exception as e:
        print(f"[!] Unexpected error: {e}")


if __name__ == "__main__":
    # These paths are now relative to WHERE THIS SCRIPT IS, not where you run it from
    encode_python_file_to_base64(
        input_file=".\malware.py",       # ← must be in same folder as this encoder
        output_file="../trojan/payload.txt",    # optional
        compress=True                  # keep True for small blob
    )