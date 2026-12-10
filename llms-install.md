# Installing the LazyEdge MCP server

LazyEdge is a hosted, remote MCP server. There is nothing to clone, build or run: add its address to the client's MCP settings.

- URL: `https://api.lazyedge.net/v1/mcp?via=cline`
- Transport: Streamable HTTP
- Authentication: none for the free version (one NBA game a day, and one NFL game on NFL days, plus the graded record and NBA hit rates). With a LazyEdge API key, add the header `Authorization: Bearer YOUR_KEY` for every game. Do not send the header without a key: an empty or wrong key is refused rather than served free.

For Cline, add this entry under `mcpServers` in `cline_mcp_settings.json`:

```json
{
  "mcpServers": {
    "lazyedge": {
      "type": "streamableHttp",
      "url": "https://api.lazyedge.net/v1/mcp?via=cline",
      "disabled": false
    }
  }
}
```

With a key, add `"headers": { "Authorization": "Bearer YOUR_KEY" }` to the entry.

To check it works, call the `free_game` tool with no arguments. It returns today's free game, its start time and our number on it.
