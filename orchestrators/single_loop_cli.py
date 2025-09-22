import argparse, anyio
from .single_loop import run_task
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--task', required=True); ap.add_argument('--max-steps', type=int, default=8)
    args=ap.parse_args(); run_id, run_dir = anyio.run(run_task, args.task, args.max_steps); print('Run saved to:', run_dir)
if __name__=='__main__': main()
