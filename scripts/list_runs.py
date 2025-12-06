"""Quickly list recently completed agent runs with latency stats."""
from telemetry.reader import list_runs


def main():
    for summary in list_runs():
        rid = summary.get('run_id', '<unknown>')
        print(f"{rid}: steps={summary['steps']} total_latency={summary['total_latency']:.3f}s avg={summary['avg_latency']:.3f}s finish={summary['finish_reason']}")


if __name__ == '__main__':
    main()
