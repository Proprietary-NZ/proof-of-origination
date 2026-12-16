"""RESEARCH ONLY: stateless predicate, no cryptography or network. Linux x86-64."""
import ctypes as c
import hashlib
import itertools
import json
import pathlib
import platform
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent
LIMIT = (1 << 64) - 1
FLAGS = (0, 1, 2, 255, 256, 257, 65536, 65537)
SEQ = (0, 1, 5, 2**32-1, 2**32, 2**32+1, 2**32+5,
       2**63-1, 2**63, LIMIT-2, LIMIT-1, LIMIT)

def expected(flags, exp, rec):
    for code, flag in enumerate(flags, 1):
        if flag != 1:
            return code
    if exp != rec:
        return 5
    return 6 if exp == LIMIT else 0

def run():
    if platform.machine() != 'x86_64' or sys.platform != 'linux':
        raise SystemExit('This example requires Linux x86-64 with GCC.')
    src = ROOT / 'guard.S'
    with tempfile.TemporaryDirectory() as td:
        so = pathlib.Path(td) / 'guard.so'
        subprocess.run(['gcc','-shared','-fPIC', str(src), '-o', str(so)],check=True)
        gate = c.CDLL(str(so)).pg_admit
        gate.argtypes = [c.c_uint32]*4+[c.c_uint64]*2
        gate.restype = c.c_int
        failures = []
        cases = 0
        for f in itertools.product(FLAGS,repeat=4):
            for exp,rec in itertools.product(SEQ,repeat=2):
                want = expected(f,exp,rec)
                got = gate(*f,exp,rec)
                cases += 1
                if want != got:
                    failures.append([*f, str(exp), str(rec),want,got])
        result = {'scope':'native predicate only; all inputs valid ABI-domain fixtures',
                  'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),
                  'binary_sha256':hashlib.sha256(so.read_bytes()).hexdigest(),
                  'checker_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),
                  'python':platform.python_version(),
                  'python_optimize':sys.flags.optimize,
                  'compiler':subprocess.check_output(['gcc','--version'],text=True).splitlines()[0],
                  'machine':platform.machine(),'cases':cases,'passed':cases-len(failures),
                  'failed':len(failures),'first_failures':failures[:20]}
    print(json.dumps(result,indent=2))
    return 1 if failures else 0

if __name__=='__main__':
    sys.exit(run())
