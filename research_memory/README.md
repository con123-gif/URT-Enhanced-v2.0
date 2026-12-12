# Shared research memory v1

A dependency-free, Git-native foundation for shared RH, URT and Cathedral research. Git remains the canonical evidence store. This is not a replacement for the existing AGENTS.md, research protocols or proof verification.

## Quick start (from repository root)
- `python research_memory/memory.py search "light cone logarithmic time"`
- `python research_memory/memory.py search "resonance" --project rh --status unresolved`
- `python research_memory/memory.py graph`
- `python -m unittest discover -s research_memory -v`

The search uses lexical term ranking over eligible committed documents and structured records. Results provide path, immutable HEAD commit, lines and status. Unclassified documents must never be treated as proofs. A project/status filter intentionally restricts results to structured records. The scanner excludes untracked files, conversation_archive and drive_archive, skips files over 500 KB, and does not recurse into submodules. It scans the eligible corpus on demand; no performance claim is made. Do not assume every committed file is safe for further sharing.

## Recording a finding
Use the example JSON below as a template (replace all placeholders). The referenced commit and source path must exist locally. For an existing source, use its actual immutable commit hash and exact lines or equation locator. If a finding is new, save its evidence to Git first under existing project rules before recording its metadata. A working checkpoint can also remain in the existing research log pending a final record.

```json
{
  "id": "rh-unique-finding-id",
  "project": "rh",
  "title": "Short factual title",
  "claim": "Exact result, assumptions and limitations",
  "status": "unresolved",
  "source": {
    "path": "docs/example.md",
    "ref": "0123456789abcdef0123456789abcdef01234567",
    "locator": "lines 12–20"
  },
  "next_step": "Single executable next step",
  "links": []
}
```

Run `python research_memory/memory.py record /path/to/reviewed-note.json --public-approved` only after confirming that the exact contents are approved for the public repository. Review the resulting diff, then commit through the existing project protocol. Existing records cannot be overwritten by this command; publish a new linked correction and do not silently upgrade old claims. For proved, numerically_verified or disproved, add an evidence field naming the proof or execution command and result. This is a metadata check, not proof validation. Preserve the existing stricter evidence classifications in the source material. A theorem conditional on RH is not a proof of RH.

## Worker integration
See WORKER_PROTOCOL.md. All workers need access to the same merged branch; remote-only agents can retrieve JSON records and their cited source files directly via GitHub instead of running the CLI. No worker has been reconfigured by this branch.

## External adapters: proposed, not installed
- QMD: https://github.com/tobi/qmd — index an approved local Markdown export for semantic search.
- MCP Memory: https://github.com/modelcontextprotocol/servers/tree/main/src/memory — project vetted records into a local graph; keep Git as source of truth.
- LangExtract: https://github.com/google/langextract — stage extracted claims with source spans for human/proof review. Do not classify them as proved automatically.
- MarkItDown: https://github.com/microsoft/markitdown — convert reviewed files in a private staging folder.
- Whisper: https://github.com/openai/whisper — transcribe locally; review before promotion.
- GraphRAG: https://github.com/microsoft/graphrag — optional later, evaluate costs and retrieval gains.
- Obsidian Web Clipper: https://github.com/obsidianmd/obsidian-clipper — capture to a private vault.
- Claude cookbook: https://github.com/anthropics/claude-cookbooks — reference patterns for session handoff.

No secrets, private conversations, recordings or unpublished material are imported automatically. External services, paid model APIs and hosted MCP servers are not configured. The initial test uses a temporary local Git repository, not the full production archive. The prototype is intended for review and benchmarking before enabling scheduled workers.
