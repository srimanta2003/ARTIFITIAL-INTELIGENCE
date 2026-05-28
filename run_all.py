import subprocess
import sys

FILES = [
    'water_jug.py',
    'eight_puzzle.py',
    'hill_climbing.py',
    'astar.py',
    'bfs_dfs.py',
    'alpha_beta.py',
    'minimax.py',
    'modus_ponens.py',
    'expert_system.py',
    'fuzzy_logic.py',
    'genetic_algorithm.py',
    'nlp_basic.py',
]


def run_script(script_name):
    print('--- Running', script_name, '---')
    result = subprocess.run([sys.executable, script_name], capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print('ERROR:', result.stderr)


def main():
    for script in FILES:
        run_script(script)


if __name__ == '__main__':
    main()
