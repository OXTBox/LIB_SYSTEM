#!/usr/bin/env python3
"""run_all_tests.py - every test set in ~/projects, in parts at the same time (tg-02). run_all_tests.sh starts it.

    python3 -I run_all_tests.py [--jobs 6] [--timeout 300] [--only WORD] [--no-mcp] [--no-python-engine] [--list]

Groups (each part is its own process with a timeout; a hang loses only that part; LONGER: the slow ones):
  lc      every xTalk test body (*/tests/*.txt that ends `return tLog`) on OXT-Beyond's Linux engine, no screen
          (OXT-BEYOND/tests/oxt_headless.py); the files whose Run line says `--engine both` on LiveCode 9.6.3 too
  py      every tests/run_tests.py and the other Python checks, xtalk_py's pytest
  xtpy    LIB_SCREENS' and the Games bench's xTalk tests in the Python engine (xtalk_py/tools/run_xtalk_tests.py)
  mcp     the tests that need LIB_MCP's LiveCode 9.6.3 standalone on Windows (port 8767): ONE AT A TIME, beside the
          others. Skipped (and said so) when the standalone does not answer: this script never starts it.
Not run, with the reason: SKIP below.
--only WORD: just the parts whose name holds WORD. --list: the parts, nothing run.
Out: the summary on screen and in LIB_SYSTEM/TESTS_LAST_RUN.md (with --only: in the log folder); every part's whole output in ~/projects/logs/tests_<stamp>/.
Exit status 1 when a part failed.
"""
import datetime, glob, os, re, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor

P = os.path.expanduser('~/projects')
VPY = os.path.join(P, 'xtalk_py', '.venv', 'bin', 'python')
HEADLESS = os.path.join(P, 'OXT-BEYOND', 'tests', 'oxt_headless.py')
LCMCP = os.path.join(P, 'LIB_MCP', 'tools', 'lcmcp')

# run by their .sh wrapper (they need settings the wrapper gives), or not xTalk test bodies on their own
TXT_BY_WRAPPER = {'LIB_EDITOR/tests/pick_games_headless.txt', 'LIB_EDITOR/tests/shape_games_headless.txt',
                  'LIB_AUDIO/tests/t84_sound_edit.txt', 'LIB_SFX/tests/sfx_test.txt'}
SKIP = {
    'LIB_COMFY/tests/kit_test.py': 'a maker, not a check (writes games for a kit and seed)',
    'LIB_COMFY/tests/chain_test.py': "needs ComfyUI's Python (torch / numpy)",
    'LIB_GIF/tests/same_twice.sh': 'records GIF logs twice (minutes); run by hand when the GIF maker changes',
    'LIB_VectorMap/tests/check_table.py': "reads every repo's reflog: holds only on the machine the work was done on (it is this one: run by hand)",
    'LIB_HOWTO/tests/play_step.sh': 'a player for the owner (a window), not a check',
    'LIB_HOWTO/tests/play_step_xt3d.sh': 'a player for the owner (a window), not a check',
    'LIB_EDITOR/tests/headless.sh': 'a tool the editor tests use (needs an example name)',
    'LIB_FONT/tests/bitfontmaker2_test.py': 'needs Pillow, which no Python here has (Windows Python: run by hand)',
    'xtalk_py/tools/golden.py': 'the LiveCode-measured golden cases: long (run in the background by hand)',
    'Python engine: LIB_SCREENS tests that open Menu_Screen_Maker.livecode': 'a binary stack: the Python engine opens harvests and script files only',
}
KNOWN = {   # failures that have a ticket in LIB_SYSTEM/ISSUES: (the part, words every failing line must hold, the ticket)
    'OXT-BEYOND/tests/t48_lib_input.txt': ('throwaway folder removed', '0074 (shell empty after deleting the Hunter player, OXT-Beyond only)'),
    'python engine: LIB_SCREENS/tests/t104_my_script.txt': ('the host not told', '0075 (Python error text has no LiveCode numbers)'),
    'OXT-BEYOND/tests/t06b_socket.txt': ('over 300 s', '0119 (hung once in a full run; run it alone: it must pass)'),
    'OXT-BEYOND/tests/t76_eagle_dive.txt': ('under 25 ms a frame', '0085 (speed check, fails under load; run it alone: it must pass)'),
    'OXT-BEYOND/tests/t24_squad_buggy.txt': ('from behind', '0083 (bomber check counts real time: fails once under load, passes alone)'),
    'OXT-BEYOND/tests/t76_bigball_rain.txt': ('it lands (frames)', '0108 (fails now and then, random places; run it alone: it must pass)'),
    'python engine: LIB_SCREENS/tests/t101_games_list.txt': ('a step under 33 ms', '0101 (speed check in the Python engine, fails under load; run it alone: it must pass)'),
}

LONGER = {   # slow, not stuck: seconds instead of --timeout, with the ticket
    'xtalk_py/tests/test_own_apps.py': 600,       # 0117: 150 s alone, over 300 s beside five others
}

def ticket(r):
    k = KNOWN.get(r['name'])
    if k and r['verdict'] == 'FAIL' and r['all_bad'] and all(k[0] in w for w in r['all_bad']):
        return k[1]
    return None
NOT_FOR_PYTHON = {   # LIB_SCREENS tests that pass in OXT-Beyond and 9.6.3 but cannot work in the Python engine (22 Dec 2026)
    't95_fade.txt': 'export snapshot needs drawn pixels; it opens the binary Maker stack too',
    't105_maker_script_tab.txt': 'opens the binary Maker stack', 't118_snow_and_sparkles.txt': 'opens the binary Maker stack',
    't119_ship_shoots_the_words.txt': 'opens the binary Maker stack',
    't85_options_memory.txt': 'one check wants no screen; the Python engine reports the real screen (1.15 is right there)',
}
SKIP.update({'Python engine: LIB_SCREENS/tests/' + k: v for k, v in NOT_FOR_PYTHON.items()})


def rel(p):
    return os.path.relpath(p, P)


def parts():
    out = []                                  # (group, name, cwd, argv, env)
    for f in sorted(glob.glob(os.path.join(P, '*', 'tests', '*.txt'))
                    + [os.path.join(P, 'LIB_BIT', 'editor', 'tests', n) for n in ('lc_help_test.txt', 'lc_pieces_test.txt')]):   # BitEditor (24 Dec; the others there rebuild its stack)
        r = rel(f)
        if r in TXT_BY_WRAPPER or r.startswith('xtalk_py/'):
            continue
        body = open(f, encoding='utf-8', errors='replace').read()
        if 'return tLog' not in body:
            continue
        eng = 'both' if re.search(r'oxt_headless\.py[^\n]*--engine both', body) else 'beyond'
        out.append(('lc', r, P, ['python3', '-I', HEADLESS, '--engine', eng, f], None))
    for f in sorted(glob.glob(os.path.join(P, '*', 'tests', 'run_tests.py'))):
        repo = os.path.dirname(os.path.dirname(f))
        if rel(repo) in MCP_REPOS:
            continue
        out.append(('py', rel(f), repo, [VPY if rel(repo) == 'xtalk_py' else 'python3', '-I', f], None))
    X = os.path.join(P, 'xtalk_py')
    for f in sorted(glob.glob(os.path.join(X, 'tests', 'test_*.py'))):
        out.append(('py', rel(f), X, [VPY, '-I', f], {'WAYLAND_DISPLAY': 'no-wayland'}))
    for f, py in (('LIB_COMFY/tests/kit_play_test.py', 'python3'), ('LIB_COMFY/tests/photon_play_test.py', 'python3'),
                  ('LIB_COMFY/tests/remix_play_test.py', 'python3'), ('LIB_VectorMap/tests/check_grid.py', 'python3'), ('LIB_VectorMap/tests/play_hidden.py', VPY),
                  ('LIB_VectorMap/tests/play_grid_hidden.py', VPY), ('LIB_HOWTO/tests/check_calls.py', 'python3'),
                  ('LIB_SCREENS/tests/t89_glow_per_game_xray.py', VPY), ('LIB_SCREENS/tests/t92_maker_keeps_layout.py', 'python3'),
                  ('xt3D_Raylib_Livecode_Bridge/tools/check_examples_xt.py', 'python3'), ('LIB_EDITOR/tests/pick_games.sh', 'bash'), ('LIB_EDITOR/tests/shape_games.sh', 'bash')):
        repo = os.path.join(P, f.split('/')[0])
        out.append(('py', f, repo, [py] + (['-I'] if py != 'bash' else []) + [os.path.join(P, f)], None))
    for f in sorted(glob.glob(os.path.join(P, 'LIB_SCREENS', 'tests', 't*.txt'))
                    + glob.glob(os.path.join(P, 'xt3D_Raylib_Livecode_Bridge', 'tests', '*_headless.txt'))      # the Games bench (tg-06)
                    + glob.glob(os.path.join(P, 'LIB_FACE', 'tests', 't*.txt'))):   # the face library and its Studio (fa-01)
        if 'Menu_Screen_Maker.livecode' in open(f, encoding='utf-8', errors='replace').read() or os.path.basename(f) in NOT_FOR_PYTHON:
            continue
        out.append(('xtpy', 'python engine: ' + rel(f), X, [VPY, '-I', 'tools/run_xtalk_tests.py', '--jobs', '1', f], None))
    for name in MCP_PARTS:
        f = os.path.join(P, name)
        repo = os.path.join(P, name.split('/')[0])
        out.append(('mcp', name, repo, (['bash', f] if f.endswith('.sh') else ['python3', '-I', f]), None))
    return out


SERIAL = ('LIB_AUDIO/tests/t7', 'LIB_AUDIO/tests/t8', 'OXT-BEYOND/tests/t78', 'OXT-BEYOND/tests/t79', 'OXT-BEYOND/tests/t80',
          'OXT-BEYOND/tests/t81', 'OXT-BEYOND/tests/t82', 'OXT-BEYOND/tests/t83')   # share LIB_AUDIO/tests/_root: one at a time
MCP_REPOS = {'LIB_BIT', 'LIB_DATA', 'LIB_MAP', 'LIB_MCP', 'LIB_TRACE'}
MCP_PARTS = ['LIB_BIT/tests/run_tests.py', 'LIB_BIT/tests/lean_tests.py', 'LIB_DATA/tests/run_tests.py', 'LIB_MAP/tests/run_tests.py',
             'LIB_MCP/tests/run_tests.py', 'LIB_TRACE/tests/run_tests.py', 'LIB_SFX/tests/run_test.sh', 'LIB_AUDIO/tests/run_t84.sh',
             'LIB_CITY/tests/editor_headless.sh', 'LIB_EDITOR/tests/e13_test.sh']


def judge(group, text, rc):
    """ok / FAIL, and the first lines that say why"""
    bad = [l for l in text.splitlines() if re.match(r'\s*(FAIL|THREW|COMPILE ERROR|Traceback|ERROR\b|E\s{3})', l)]
    if group == 'xtpy':
        m = re.search(r'^== \S+: (\d+) pass, (\d+) fail', text, re.M)
        if m and m.group(2) == '0' and rc == 0:
            return 'ok', int(m.group(1)), []
        return 'FAIL', int(m.group(1)) if m else 0, (bad or text.strip().splitlines()[-2:])
    if group == 'lc':
        bad += [l for l in text.splitlines() if re.search(r':\s*false\s*$', l)]
        passes = len(re.findall(r'^\s*PASS', text, re.M))
        if rc not in (0, None) and not bad:
            bad = ['exit %s' % rc] + text.strip().splitlines()[-2:]
        if not bad and not text.strip():
            bad = ['no output at all']
        return ('ok' if not bad else 'FAIL'), passes, bad
    if not text.strip():
        bad = ['no output at all']                    # a blank run is not a pass (ISSUES 0111)
    short = [m for m in re.finditer(r'\b(\d+) of (\d+)\b[^\n]*(pass|match)', text) if m.group(1) != m.group(2)]
    if rc != 0 or bad or short:
        return 'FAIL', 0, (bad or [m.group(0) for m in short] or text.strip().splitlines()[-3:])
    return 'ok', 0, []


def run(part, timeout, logdir):
    group, name, cwd, argv, env = part
    timeout = max(timeout, LONGER.get(name, 0))
    t0 = time.time()
    try:
        p = subprocess.run(argv, cwd=cwd, capture_output=True, text=True, timeout=timeout, errors='replace',
                           env=dict(os.environ, **(env or {})))
        text, rc = p.stdout + ('\n' + p.stderr if p.stderr.strip() else ''), p.returncode
        verdict, passes, why = judge(group, p.stdout if group in ('lc', 'xtpy') else text, rc)
    except subprocess.TimeoutExpired as e:
        text = (e.stdout or b'').decode('utf-8', 'replace') if isinstance(e.stdout, bytes) else (e.stdout or '')
        verdict, passes, why = 'HANG', 0, ['over %d s' % timeout]
    open(os.path.join(logdir, re.sub(r'[^A-Za-z0-9_.-]+', '_', name) + '.log'), 'w').write(' '.join(argv) + '\n\n' + text)
    return {'group': group, 'name': name, 'verdict': verdict, 'passes': passes, 'why': why[:4], 'all_bad': why, 's': round(time.time() - t0)}


def main(a):
    opt = lambda k, d: a[a.index(k) + 1] if k in a else d       # noqa: E731
    jobs, timeout, only = int(opt('--jobs', 6)), int(opt('--timeout', 300)), opt('--only', None)
    todo = [x for x in parts() if not only or only in x[1]]
    if '--no-python-engine' in a:
        todo = [x for x in todo if x[0] != 'xtpy']
    if '--list' in a:
        for x in todo:
            print('%-5s %s' % (x[0], x[1]))
        print(len(todo), 'parts')
        return 0
    chain = [x for x in todo if x[0] != 'mcp' and any(x[1].startswith(c) for c in SERIAL)]
    mcp = [x for x in todo if x[0] == 'mcp']
    rest = [x for x in todo if x[0] != 'mcp' and x not in chain]
    mcp_note = ''
    if mcp and ('--no-mcp' in a or subprocess.run([LCMCP, '--standalone', 'ping'], capture_output=True, text=True,
                                                     timeout=20).returncode != 0):
        mcp_note = 'skipped: ' + ('--no-mcp' if '--no-mcp' in a else "LIB_MCP's standalone (port 8767) does not answer; start it, then run --only with a name")
        mcp = []
    stamp = datetime.datetime.now().strftime('%Y-%m-%d_%H%M')
    logdir = os.path.join(P, 'logs', 'tests_' + stamp)
    os.makedirs(logdir, exist_ok=True)
    print('%d parts (%d at a time; %d through the standalone and %d sharing a folder, one at a time); logs: %s' % (len(rest) + len(mcp) + len(chain), jobs, len(mcp), len(chain), logdir), flush=True)
    results, lock = [], threading.Lock()

    def note(r):
        with lock:
            results.append(r)
            if r['verdict'] != 'ok':
                print('%-4s %-5s %s  (%ss)  %s' % (r['verdict'], r['group'], r['name'], r['s'], ' / '.join(r['why'])[:200]), flush=True)

    def serial(items):
        for x in items:
            note(run(x, timeout, logdir))
    th = threading.Thread(target=serial, args=(mcp,))
    th.start()
    th2 = threading.Thread(target=serial, args=(chain,))
    th2.start()
    with ThreadPoolExecutor(jobs) as ex:
        for r in ex.map(lambda x: run(x, timeout, logdir), rest):
            note(r)
    th.join()
    th2.join()
    write_summary(results, mcp_note, stamp, logdir, os.path.join(P, 'LIB_SYSTEM', 'TESTS_LAST_RUN.md') if not only else os.path.join(logdir, 'SUMMARY.md'))
    return 1 if any(r['verdict'] != 'ok' for r in results) else 0


def write_summary(results, mcp_note, stamp, logdir, out):
    order = {'lc': 0, 'py': 1, 'xtpy': 2, 'mcp': 3}
    results.sort(key=lambda r: (order[r['group']], r['name']))
    L = ['# Tests, last run %s' % stamp.replace('_', ' '), '',
         'Written by `LIB_SYSTEM/tools/run_all_tests.sh` (every test set, in parts at once). Whole outputs: `%s`.' % rel(logdir), '',
         '| Group | parts | ok | FAIL | HANG |', '|---|---|---|---|---|']
    for g in ('lc', 'py', 'xtpy', 'mcp'):
        rs = [r for r in results if r['group'] == g]
        L.append('| %s | %d | %d | %d | %d |' % (g, len(rs), sum(r['verdict'] == 'ok' for r in rs),
                                                sum(r['verdict'] == 'FAIL' for r in rs), sum(r['verdict'] == 'HANG' for r in rs)))
    if mcp_note:
        L += ['', 'mcp: ' + mcp_note]
    bad = [r for r in results if r['verdict'] != 'ok']
    L += ['', '## Not ok (%d)' % len(bad), '']
    L += ['- **%s** %s `%s`%s: %s' % (r['verdict'], r['group'], r['name'],
                                       ' (ticket %s)' % ticket(r) if ticket(r) else ' **NO TICKET**',
                                       ' / '.join(w.strip() for w in r['why'])[:300].replace('|', '/'))
          for r in bad] or ['none']
    L.insert(4, 'Not ok without a ticket: **%d**.' % sum(not ticket(r) for r in bad))
    L.insert(5, '')
    L += ['', '## Not run, on purpose', ''] + ['- `%s`: %s' % (k, v) for k, v in sorted(SKIP.items())] + ['']
    open(out, 'w').write('\n'.join(L))
    print('\n'.join(L[4:4 + 8]))
    print('ok %d of %d; summary: %s' % (sum(r['verdict'] == 'ok' for r in results), len(results), rel(out)))


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
