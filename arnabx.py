#!/usr/bin/env python3
import os, sys, json, time, shutil, socket, platform, urllib.request

def sys_info():
    d = shutil.disk_usage("/")
    t0 = time.time()
    try:
        s = socket.create_connection(("8.8.8.8", 53), timeout=2); s.close()
        lat = round((time.time() - t0) * 1000, 2)
    except Exception:
        lat = -1
    return {"host": platform.node(), "os": platform.system(), "python": platform.python_version(), "cores": os.cpu_count(), "disk_free_gb": round(d.free/(1024**3), 2), "latency_ms": lat}

def gh_audit(user="arnabdas789"):
    url = "https://api.github." + f"com/users/{user}/repos?per_page=100"
    req = urllib.request.Request(url, headers={"User-Agent": "ArnabX-DevCLI"})
    repos = json.loads(urllib.request.urlopen(req, timeout=15).read().decode())
    return {"user": user, "total_repos": len(repos), "total_stars": sum(r.get("stargazers_count", 0) for r in repos), "live_pages": len([r for r in repos if r.get("has_pages")])}

def prompt_gen(role, task):
    roles = {"architect": "Output JSON: architecture, risks, steps.", "auditor": "Find security flaws & fixes.", "coder": "Write clean zero-dependency code."}
    sm = roles.get(role, roles["coder"])
    return {"role": role, "est_tokens": (len(sm)+len(task))//4, "messages": [{"role": "system", "content": sm}, {"role": "user", "content": task}]}

def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    if cmd == "sys":
        print(json.dumps(sys_info(), indent=2))
    elif cmd == "audit":
        print(json.dumps(gh_audit(sys.argv[2] if len(sys.argv) > 2 else "arnabdas789"), indent=2))
    elif cmd == "prompt":
        print(json.dumps(prompt_gen(sys.argv[2] if len(sys.argv) > 2 else "architect", " ".join(sys.argv[3:]) or "Build scalable API"), indent=2))
    else:
        print(json.dumps({"ecosystem": "ArnabX DevCLI v3.0", "system": sys_info(), "github": gh_audit()}, indent=2))

if __name__ == "__main__":
    main()
