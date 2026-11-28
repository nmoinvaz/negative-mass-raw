# --------------------------------------------------------------------------------------------------------------------
# mutations: name -> the checks that must fire (computed on the development set, raw I298-dh610 dev/mut, declared in its README before the runs of record)
# --------------------------------------------------------------------------------------------------------------------
MUTATIONS = {}


def main():
    global MUT
    argv = sys.argv[1:]
    opts = dict(a.lstrip("-").split("=", 1) if "=" in a else (a.lstrip("-"), True) for a in argv[1:])
    cmd = argv[0] if argv else "help"
    if "mutate" in opts:
        MUT = opts["mutate"]
    import platform
    import numba as nb
    la = open("/proc/loadavg").read().split()[:3] if platform.system() == "Linux" else ["?"]
    print(f"settled_mass_delta_d56.py {cmd} {opts}: numba {nb.__version__}, numpy {np.__version__}, python {platform.python_version()}, {platform.node()}, "
          f"load average at start {' '.join(la)}, mutation {MUT}, {time.strftime('%Y-%m-%d %H:%M:%S')}", flush=True)
    if cmd == "pstar":
        pstar_cmd(int(opts["n"]), int(opts["k"]), opts["out"])
    elif cmd == "job":
        job_cmd(int(opts["n"]), int(opts["k"]), int(opts["e"]), opts["out"], opts["pstar"])
    elif cmd == "member":
        member_cmd(int(opts["n"]), int(opts["k"]), int(opts["e"]), opts["out"], opts["pstar"])
    elif cmd == "read":
        read_cmd(int(opts["n"]), opts["root"], opts["pstar"], ks=(int(opts["k"]),) if "k" in opts else KS, es=(int(opts["e"]),) if "e" in opts else E_ALL)
    elif cmd == "planted":
        sys.exit(planted_cmd())
    elif cmd == "analyze":
        sys.exit(analyze_cmd(opts["root"], opts["pstar"]))
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
