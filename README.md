# Enhanced Agent Representation Broker

A lightweight, single-file agent-task matching system with real-time monitoring and health checks. Suitable for coordinating AI agents or task allocation in distributed systems.

## Features

- **Dynamic Matching**: Register agents with capabilities and submit tasks with requirements; the broker matches automatically.
- **Performance Insights**: Get status metrics including agent/task counts, pending vs assigned tasks, and match counts.
- **Robustness Checks**: Health check endpoint for integration monitoring.
- **CLI**: Simple command-line interface for demo, status, and health checks.

## Usage

```bash
# Show help
python3 main.py --help

# Run demo (creates sample agents and tasks, performs matching)
python3 main.py --demo

# Get broker status and metrics
python3 main.py --status

# Perform health check
python3 main.py --health
```

## Programmatic Use

```python
from main import AgentBroker

broker = AgentBroker()
broker.register_agent("agent1", ["python", "api design"])
broker.submit_task("task1", ["python"])
broker.match_tasks()
print(broker.get_matched_tasks("agent1"))  # ['task1']
print(broker.get_status())                # detailed metrics
```

## Requirements

- Python 3.8+
- No external dependencies (uses only standard library)

## Output Format

- `--status`: JSON with timestamp, agent count, task counts (pending/assigned), and metrics.
- `--health`: JSON with status and timestamp.
- `--demo`: Prints broker status after creating and matching demo data.
