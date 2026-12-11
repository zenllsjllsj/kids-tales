"""Run a command inside a Windows Job Object with a hard committed-memory cap.

usage: python capped_run.py <cap_gb> <log_prefix> -- <exe> [args...]
Also polls system commit once a second and kills the job if free commit drops under 5 GB.
Writes <log_prefix>.log (stdout+stderr) and <log_prefix>.mem.csv; prints a RESULT line.
"""
import ctypes, ctypes.wintypes as wt, subprocess, sys, time, os

k32 = ctypes.WinDLL("kernel32", use_last_error=True)

class BASIC(ctypes.Structure):
    _fields_ = [("PerProcessUserTimeLimit", ctypes.c_int64), ("PerJobUserTimeLimit", ctypes.c_int64),
                ("LimitFlags", wt.DWORD), ("MinimumWorkingSetSize", ctypes.c_size_t),
                ("MaximumWorkingSetSize", ctypes.c_size_t), ("ActiveProcessLimit", wt.DWORD),
                ("Affinity", ctypes.c_size_t), ("PriorityClass", wt.DWORD), ("SchedulingClass", wt.DWORD)]

class IOC(ctypes.Structure):
    _fields_ = [(n, ctypes.c_uint64) for n in ("r", "w", "o", "rb", "wb", "ob")]

class EXT(ctypes.Structure):
    _fields_ = [("Basic", BASIC), ("Io", IOC), ("ProcessMemoryLimit", ctypes.c_size_t),
                ("JobMemoryLimit", ctypes.c_size_t), ("PeakProcessMemoryUsed", ctypes.c_size_t),
                ("PeakJobMemoryUsed", ctypes.c_size_t)]

class MEMSTAT(ctypes.Structure):
    _fields_ = [("dwLength", wt.DWORD), ("dwMemoryLoad", wt.DWORD), ("ullTotalPhys", ctypes.c_uint64),
                ("ullAvailPhys", ctypes.c_uint64), ("ullTotalPageFile", ctypes.c_uint64),
                ("ullAvailPageFile", ctypes.c_uint64), ("ullTotalVirtual", ctypes.c_uint64),
                ("ullAvailVirtual", ctypes.c_uint64), ("ullAvailExtendedVirtual", ctypes.c_uint64)]

def memstat():
    m = MEMSTAT(); m.dwLength = ctypes.sizeof(m)
    k32.GlobalMemoryStatusEx(ctypes.byref(m))
    return m.ullAvailPhys / 2**30, m.ullAvailPageFile / 2**30

k32.CreateJobObjectW.restype = wt.HANDLE
k32.OpenProcess.restype = wt.HANDLE

def main():
    cap_gb = float(sys.argv[1]); prefix = sys.argv[2]
    cmd = sys.argv[sys.argv.index("--") + 1:]
    job = k32.CreateJobObjectW(None, None)
    info = EXT()
    info.Basic.LimitFlags = 0x200 | 0x2000  # JOB_MEMORY | KILL_ON_JOB_CLOSE
    info.JobMemoryLimit = int(cap_gb * 2**30)
    if not k32.SetInformationJobObject(job, 9, ctypes.byref(info), ctypes.sizeof(info)):
        sys.exit(f"SetInformationJobObject failed {ctypes.get_last_error()}")
    logf = open(prefix + ".log", "w", encoding="utf-8", errors="replace")
    t0 = time.time()
    p = subprocess.Popen(cmd, stdout=logf, stderr=subprocess.STDOUT)
    hproc = k32.OpenProcess(0x1F0FFF, False, p.pid)
    if not k32.AssignProcessToJobObject(job, hproc):
        p.kill(); sys.exit(f"AssignProcessToJobObject failed {ctypes.get_last_error()}")
    memf = open(prefix + ".mem.csv", "w")
    memf.write("t_s,ram_free_gb,commit_free_gb,job_peak_gb\n")
    min_ram, min_commit, killed = 99.0, 99.0, False
    while p.poll() is None:
        time.sleep(1)
        ram, commit = memstat()
        q = EXT(); k32.QueryInformationJobObject(job, 9, ctypes.byref(q), ctypes.sizeof(q), None)
        memf.write(f"{time.time()-t0:.0f},{ram:.2f},{commit:.2f},{q.PeakJobMemoryUsed/2**30:.2f}\n"); memf.flush()
        min_ram, min_commit = min(min_ram, ram), min(min_commit, commit)
        if commit < 5.0:
            k32.TerminateJobObject(job, 99); killed = True; break
    p.wait()
    q = EXT(); k32.QueryInformationJobObject(job, 9, ctypes.byref(q), ctypes.sizeof(q), None)
    print(f"RESULT exit={p.returncode} wall_s={time.time()-t0:.1f} job_peak_gb={q.PeakJobMemoryUsed/2**30:.2f} "
          f"cap_gb={cap_gb} min_ram_free_gb={min_ram:.2f} min_commit_free_gb={min_commit:.2f} killed_low_commit={killed}")

if __name__ == "__main__":
    main()
