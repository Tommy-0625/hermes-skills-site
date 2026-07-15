# SIF MCP Setup

> Status: ⏳ PENDING — missing endpoint URL
> Last checked: 2026-07-08

## Current Credentials

- **API Key:** `SIFmcp260428qccmebxbmxf6xtqf` (provided by user on 2026-07-08)
- **Endpoint URL:** ❌ NOT YET PROVIDED
- **Old .env stale entry:** `SIF_MCP_API_KEY=AMAZON..._mcp` (old placeholder)

## What User Needs to Provide

The user needs to give the **API endpoint URL**. Likely formats:
- `https://api.sifdata.com/mcp`
- `https://mcp.sifdata.net`
- `https://sif.xxx.com/mcp`

## Configuration Steps (once endpoint is known)

### 1. Update .env

```bash
# Create a Python script to safely write the env var (avoid bash special char issues)
# Use write_file to create /tmp/set_sif_env.py:
```

```python
from pathlib import Path
env_path = Path("/Users/dongyue/ecom-hermes-agent/.env")
lines = env_path.read_text().splitlines()
new_lines = []
for l in lines:
    if l.startswith("SIF_MCP_ENDPOINT="):
        new_lines.append("SIF_MCP_ENDPOINT=https://your-endpoint-here")
    elif l.startswith("SIF_MCP_API_KEY="):
        new_lines.append("SIF_MCP_API_KEY=SIFmcp260428qccmebxbmxf6xtqf")
    else:
        new_lines.append(l)
env_path.write_text("\n".join(new_lines) + "\n")
print("SIF MCP .env updated")
```

```bash
python3 /tmp/set_sif_env.py
```

### 2. Configure MCP Server in config.yaml

Add to `~/.hermes-ecom/config.yaml`:

```yaml
mcp_servers:
  sif:
    url: "https://your-endpoint-here"
    headers:
      Authorization: "Bearer SIFmcp260428qccmebxbmxf6xtqf"
    timeout: 60
```

The API key format `SIFmcpXXXX...` looks like it might be a bearer token. Use as HTTP header `Authorization: Bearer SIFmcpXXXX...`.

### 3. Restart Hermes

Restart the agent so it re-reads config.yaml and discovers MCP tools.

## Verification

After restart, check tools appear:
```bash
grep -i "sif" ~/.hermes-ecom/logs/gateway.log | tail -5
# Expected: "mcp_sif_* tools registered"
```

Then list discovered MCP tools in session:
```
Used in chat: just ask to "用SIF查Amazon数据"
```

## What SIF MCP Can Do

SIF MCP provides Amazon product data — ASIN lookup, competitor tracking, search results, best seller rankings, pricing, reviews, and category analysis. Once connected, it replaces the need for browser-based Amazon scraping.
