import sys, json, base64, secrets, string, platform

def fmt_json(raw):
    return json.dumps(json.loads(raw), indent=2)

def b64_op(mode, text):
    if mode == "encode": return base64.b64encode(text.encode()).decode()
    if mode == "decode": return base64.b64decode(text.encode()).decode()
    raise ValueError("Use encode or decode")

def gen_pass(length=16):
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(secrets.choice(alphabet) for _ in range(int(length)))

def run(args=None):
    argv = args if args is not None else sys.argv[1:]
    if not argv or argv[0] in ("-h", "--help"):
        print("ArnabX DevCLI v1.0.0 | Commands: json <str> | b64 <encode|decode> <str> | pass [len] | sys")
        return 0
    cmd = argv[0]
    try:
        if cmd == "json": print(fmt_json(argv[1]))
        elif cmd == "b64": print(b64_op(argv[1], argv[2]))
        elif cmd == "pass": print(gen_pass(argv[1] if len(argv) > 1 else 16))
        elif cmd == "sys": print(f"OS: {platform.system()} | Python: {platform.python_version()}")
        else: print(f"Unknown command: {cmd}"); return 1
        return 0
    except Exception as e:
        print(f"Error: {e}"); return 1

if __name__ == "__main__": sys.exit(run())
