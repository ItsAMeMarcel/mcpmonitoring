# mcpmonitoring

A Model Context Protocol (MCP) server that provides AI assistants with access to system-level information through psutil. This enables LLMs to analyze and monitor system resources in real-time.

## Overview

mcpmonitoring implements an MCP server using FastMCP that exposes system monitoring tools to AI assistants. By providing structured access to CPU, memory, disk, network, and process information, it allows LLMs to perform intelligent system analysis and provide actionable insights.

## Features

- **CPU Monitoring** - Usage percentages, frequency, core counts
- **Memory Analysis** - Virtual and swap memory metrics
- **Disk Usage** - Storage capacity and utilization per path
- **Network Statistics** - I/O counters, active connections, interface addresses
- **Temperature Sensors** - Hardware temperature readings
- **Process Information** - Running processes with resource usage

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd mcpmonitoring

# Install dependencies with uv
uv sync
```

## Usage

### Running the Server

```bash
# Start the MCP server
uv run python main.py
```

### MCP Client Configuration

Add to your MCP client configuration (e.g., Claude Desktop):

```json
{
  "mcpServers": {
    "system-monitor": {
      "command": "uv",
      "args": ["run", "python", "/path/to/mcpmonitoring/main.py"]
    }
  }
}
```

## Available Tools

| Tool | Description |
|------|-------------|
| `get_cpu_info` | CPU usage, frequency, and core information |
| `get_mem_info` | Virtual memory metrics |
| `get_swap_mem_info` | Swap memory statistics |
| `get_disk_info` | Disk usage for specified path |
| `get_network_io_info` | Network I/O counters |
| `get_net_connections_info` | Active network connections |
| `get_net_if_addrs_info` | Network interface addresses |
| `get_sensors_temperatures_info` | Temperature sensor readings |
| `get_process_infos` | Running process information |

## Use Cases

### Performance Troubleshooting
Ask your AI assistant to identify performance bottlenecks:
- "Which processes are consuming the most CPU?"
- "Is my system running low on memory?"
- "Check if disk space is running out"

### System Health Monitoring
Get intelligent insights about system health:
- "Give me an overview of my system's current state"
- "Are there any concerning temperature readings?"
- "How much network traffic is my system generating?"

### Security Analysis
Investigate suspicious activity:
- "List all active network connections"
- "Are there any unusual processes running?"
- "Check for processes listening on unexpected ports"

### Capacity Planning
Analyze resource trends:
- "How much RAM is available for new applications?"
- "What's the current disk utilization?"
- "Analyze CPU usage patterns"

### DevOps and Development
Debug and optimize applications:
- "Find all Python processes and their memory usage"
- "Check if my development server is running"
- "Monitor resource usage while running tests"

## Development

```bash
# Install dev dependencies
uv sync --all-groups

# Run tests
uv run pytest

# Run linter
uv run ruff check .

# Format code
uv run ruff format .
```

## Requirements

- Python 3.12+
- Linux, macOS, or Windows

## License

MIT
