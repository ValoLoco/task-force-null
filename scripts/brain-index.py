#!/usr/bin/env python3
"""Brain indexing script for Task Force Null.

Adds embeddings + vector search over brain/, missions/, wiki/ with auto-linking.
Vectors stored as .npy files in brain/vectors/ with manifest JSON.

Usage:
    python3 scripts/brain-index.py [--force]       # Full index
    python3 scripts/brain-index.py --incremental   # Only changed files
    python3 scripts/brain-index.py search "query"  # Search

Dependencies:
    - sentence-transformers (preferred, for high-quality embeddings)
    - numpy, json, pathlib (stdlib + numpy)
"""

from __future__ import annotations

import json
import hashlib
import os
import sys
import numpy as np
from pathlib import Path
from datetime import datetime, timezone

# Try to import sentence-transformers, fall back to TF-IDF embedding
try:
    from sentence_transformers import SentenceTransformer
    MODEL = SentenceTransformer("all-MiniLM-L6-v2")
    HAS_ST = True
except ImportError:
    HAS_ST = False
    # TF-IDF based fallback embedding — deterministic, no external ML deps
    _vocab: dict[str, int] = {}
    _idf: dict[str, float] = {}

def _build_vocab(texts: list[str]) -> None:
    """Build TF-IDF vocabulary from a list of texts."""
    global _vocab, _idf
    doc_count = len(texts)
    doc_freq: dict[str, int] = {}
    term_docs: dict[str, set[int]] = {}

    for i, text in enumerate(texts):
        words = _tokenize(text)
        for w in set(words):
            term_docs.setdefault(w, set()).add(i)

    for w, doc_set in term_docs.items():
        doc_freq[w] = len(doc_set)

    vocab_list = sorted(doc_freq.keys())
    _vocab = {w: i for i, w in enumerate(vocab_list)}
    _idf = {
        w: max(1.0, np.log(doc_count / (1 + df)) + 1.0)
        for w, df in doc_freq.items()
    }

def _tokenize(text: str) -> list[str]:
    """Simple word tokenizer."""
    import re
    # Lowercase, split on non-alphanumeric, filter short words
    words = re.findall(r"[a-zA-Z0-9_]{3,}", text.lower())
    return words

def _tfidf_vector(text: str, vocab_size: int) -> np.ndarray:
    """Generate a TF-IDF vector for text."""
    words = _tokenize(text)
    tf: dict[str, int] = {}
    for w in words:
        tf[w] = tf.get(w, 0) + 1

    total = len(words)
    if total == 0:
        return np.zeros(vocab_size, dtype=np.float32)

    vec = np.zeros(vocab_size, dtype=np.float32)
    for w, count in tf.items():
        if w in _vocab:
            idx = _vocab[w]
            tf_val = count / total
            idf_val = _idf.get(w, 1.0)
            vec[idx] = tf_val * idf_val

    # Normalize
    norm = np.linalg.norm(vec)
    if norm > 0:
        vec = vec / norm
    return vec

# Directories
REPO_ROOT = Path(__file__).resolve().parent.parent
BRAIN_DIR = REPO_ROOT / "brain"
MISSIONS_DIR = REPO_ROOT / "missions"
WIKI_DIR = REPO_ROOT / "wiki"
VECTORS_DIR = BRAIN_DIR / "vectors"
MANIFEST_FILE = VECTORS_DIR / "manifest.json"

# Supported file patterns (relative to repo root)
INDEX_PATTERNS = [
    "brain/*.md",
    "missions/**/*.md",
    "wiki/**/*.md",
]

# Number of search results to return
DEFAULT_TOP_K = 5


def extract_text_from_md(filepath: Path) -> str:
    """Extract readable text from a markdown file."""
    lines = []
    with open(filepath, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            # Strip markdown formatting for simpler indexing
            text = line.strip()
            # Remove common markdown markers
            text = text.replace("**", "").replace("*", "").replace("__", "")
            text = text.replace("`", "").replace("#", "").replace(">", "")
            if text.strip():
                lines.append(text)
    return " ".join(lines)


def get_file_hash(filepath: Path) -> str:
    """Get SHA256 hash of a file for incremental indexing."""
    h = hashlib.sha256()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def discover_files() -> list[dict]:
    """Discover all markdown files to index."""
    files = []
    for pattern in INDEX_PATTERNS:
        matched = list(REPO_ROOT.glob(pattern))
        for f in matched:
            if f.is_file() and f.suffix == ".md":
                # Skip .git directory
                if ".git" in f.parts:
                    continue
                files.append({
                    "path": str(f),
                    "rel_path": str(f.relative_to(REPO_ROOT)),
                    "hash": get_file_hash(f),
                })
    return files


def load_manifest() -> dict:
    """Load the vector manifest."""
    if MANIFEST_FILE.exists():
        with open(MANIFEST_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"files": {}, "generated": None}


def save_manifest(manifest: dict) -> None:
    """Save the vector manifest."""
    VECTORS_DIR.mkdir(parents=True, exist_ok=True)
    with open(MANIFEST_FILE, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)


def generate_embedding(text: str, vocab_size: int = 0) -> np.ndarray:
    """Generate an embedding vector for the given text."""
    if HAS_ST:
        embedding = MODEL.encode(text)
        return np.array(embedding, dtype=np.float32)
    else:
        # TF-IDF fallback — deterministic, no external ML deps
        return _tfidf_vector(text, vocab_size)


def index_files(force: bool = False) -> dict:
    """Index all discovered markdown files.

    Returns dict with indexing results.
    """
    manifest = load_manifest()

    # Discover files
    all_files = discover_files()

    # Extract texts from all files for TF-IDF vocab building
    file_texts: dict[str, str] = {}
    for f in all_files:
        try:
            text = extract_text_from_md(Path(f["path"]))
            file_texts[f["rel_path"]] = text
        except Exception:
            file_texts[f["rel_path"]] = ""

    # Build TF-IDF vocab if not using sentence-transformers
    if not HAS_ST:
        all_texts = [t for t in file_texts.values() if t.strip()]
        _build_vocab(all_texts)
        vocab_size = len(_vocab)
    else:
        vocab_size = 0

    # Determine which files need indexing
    # A file needs re-indexing if:
    # - It's not in the manifest, OR
    # - Its hash has changed, OR
    # - force is True
    files_to_index = []
    files_unchanged = []

    for f in all_files:
        rel = f["rel_path"]
        existing = manifest["files"].get(rel)

        if force or not existing or existing.get("hash") != f["hash"]:
            files_to_index.append(f)
        else:
            files_unchanged.append(f)

    if not files_to_index and not force:
        print("No files to index. All are up to date.")
        return {"indexed": 0, "updated": 0, "skipped": len(files_unchanged)}

    # Load existing vectors for unchanged files
    indexed = 0
    updated = 0

    for f in files_to_index:
        filepath = Path(f["path"])
        try:
            # Extract text content
            text = file_texts.get(f["rel_path"], "")

            if not text.strip():
                print(f"  WARN: No extractable text in {f['rel_path']}, skipping")
                # Still mark as indexed to avoid re-processing
                manifest["files"][f["rel_path"]] = {
                    "hash": f["hash"],
                    "embedded": False,
                    "text": "",
                    "chunk_count": 0,
                }
                updated += 1
                continue

            # Generate embedding
            embedding = generate_embedding(text, vocab_size=vocab_size)

            # Store vector as .npy file
            vector_name = hashlib.sha256(f["path"].encode()).hexdigest()[:16]
            vector_file = VECTORS_DIR / f"{vector_name}.npy"

            np.save(vector_file, embedding)

            # Update manifest
            manifest["files"][f["rel_path"]] = {
                "hash": f["hash"],
                "embedded": True,
                "vector_file": vector_name,
                "vector_size": embedding.shape[0],
                "text_length": len(text),
                "last_indexed": datetime.now(timezone.utc).isoformat(),
            }

            indexed += 1
            print(f"  INDEXED: {f['rel_path']}")

        except Exception as e:
            print(f"  ERROR indexing {f['rel_path']}: {e}")

    # Remove vector files for files that are no longer in the index
    # (cleanup orphaned vectors)
    existing_rel_paths = set(manifest["files"].keys())
    current_rel_paths = {f["rel_path"] for f in all_files}

    for rel_path in existing_rel_paths - current_rel_paths:
        # Find and remove the corresponding vector file
        vector_entry = manifest["files"].get(rel_path)
        if vector_entry and "vector_file" in vector_entry:
            vf = VECTORS_DIR / f"{vector_entry['vector_file']}.npy"
            if vf.exists():
                vf.unlink()
                print(f"  REMOVED orphaned vector: {vf.name}")
        # Remove from manifest
        del manifest["files"][rel_path]

    # Update manifest timestamp
    manifest["generated"] = datetime.now(timezone.utc).isoformat()
    if not HAS_ST:
        manifest["vocab_size"] = vocab_size
        # Store vocab and idf for consistent search across processes
        manifest["_vocab"] = _vocab
        manifest["_idf"] = _idf
    save_manifest(manifest)

    result = {
        "indexed": indexed,
        "updated": updated,
        "skipped": len(files_unchanged),
        "total_discovered": len(all_files),
        "force": force,
    }
    print(f"\nIndexing complete: {indexed} new, {updated} updated, {len(files_unchanged)} skipped, {len(all_files)} total")
    return result


def search(query: str, top_k: int = DEFAULT_TOP_K) -> list[dict]:
    """Search for the given query against indexed vectors.

    Returns list of results sorted by relevance score (descending).
    Each result dict contains: file, line, score, rel_path
    """
    manifest = load_manifest()

    if not manifest["files"]:
        print("No indexed files found. Run 'tfn brain index' first.")
        return []

    # For TF-IDF fallback, load vocab/idf from manifest for consistency
    vocab_size = manifest.get("vocab_size", 0)
    if not HAS_ST:
        stored_vocab = manifest.get("_vocab")
        stored_idf = manifest.get("_idf")
        if stored_vocab and stored_idf:
            global _vocab, _idf
            _vocab = stored_vocab
            _idf = stored_idf
            vocab_size = len(_vocab)
        else:
            # Fallback: rebuild from indexed files (first run after upgrade)
            all_files = discover_files()
            texts = []
            for f in all_files:
                try:
                    text = extract_text_from_md(Path(f["path"]))
                    if text.strip():
                        texts.append(text)
                except Exception:
                    continue
            if texts:
                _build_vocab(texts)
                vocab_size = len(_vocab)

    # Generate query embedding
    query_embedding = generate_embedding(query, vocab_size=vocab_size)

    # Collect all vector-file mappings
    vectors = []
    results = []

    for rel_path, info in manifest["files"].items():
        if not info.get("embedded", False):
            continue

        vector_file = VECTORS_DIR / f"{info['vector_file']}.npy"

        if not vector_file.exists():
            continue

        try:
            vector = np.load(vector_file)
            # Compute cosine similarity
            query_norm = np.linalg.norm(query_embedding)
            vector_norm = np.linalg.norm(vector)

            if query_norm > 0 and vector_norm > 0:
                cosine_sim = np.dot(query_embedding, vector) / (query_norm * vector_norm)
            else:
                cosine_sim = 0.0

            vectors.append((vector, info, cosine_sim, rel_path))
        except Exception:
            continue

    if not vectors:
        print("No searchable vectors found.")
        return []

    # Sort by similarity (descending)
    vectors.sort(key=lambda x: x[2], reverse=True)

    # Build results
    for vector, info, score, path in vectors[:top_k]:
        results.append({
            "rel_path": path,
            "score": float(score),
            "vector_size": info.get("vector_size", 384),
        })

    return results


def generate_index_md() -> None:
    """Generate brain/index.generated.md with discovered links. The committed stub is brain/index.md."""
    BRAIN_INDEX = BRAIN_DIR / "index.generated.md"

    # Load manifest
    manifest = load_manifest()

    # Discover files
    all_files = discover_files()

    # Build table of contents
    entries = []
    for f in all_files:
        rel = f["rel_path"]
        info = manifest["files"].get(rel, {})

        # Extract first line or title from the file
        try:
            with open(f["path"], "r", encoding="utf-8", errors="replace") as fh:
                first_line = fh.readline().strip()
                # Remove markdown headers for display
                if first_line.startswith("#"):
                    first_line = first_line.lstrip("#").strip()
        except Exception:
            first_line = ""

        entries.append({
            "path": rel,
            "title": first_line or os.path.basename(rel),
            "embedded": info.get("embedded", False),
        })

    # Sort entries by title
    entries.sort(key=lambda x: x["title"].lower())

    # Generate markdown content
    lines = []
    lines.append("# Brain Index")
    lines.append("")
    lines.append("Shared **Task Force Null** memory for all squads. Read at deploy; write via AARs, promoted playbooks, and doctrine updates.")
    lines.append("")
    lines.append("| Path | Purpose | Related |")
    lines.append("|------|---------|---------|")

    # Link to related content
    for entry in entries:
        related_links = []
        if entry["embedded"]:
            # Find related content via vector similarity
            # This is a placeholder - real linking would use the search API
            related_links.append(f"[search](tfn brain search {entry['title']})")

        lines.append(f"| `{entry['path']}` | {entry['title']} | {' | '.join(related_links)} |")

    lines.append("")
    lines.append("**Read order for a new session:** `AGENTS.md`, then `brain/doctrine.md`, then the operator profile, then the active mission files. Load a playbook only when the task needs it.")
    lines.append("")
    lines.append("**Write policy:** Operators append AARs; Lead proposes playbook drafts; Command promotes after Rule-of-Two (squad-native content only).")
    lines.append("")
    lines.append("**Dashboard:** `./scripts/toc.sh`. Command runs it when the user asks for `TOC` or `give me the dashboard`.")

    content = "\n".join(lines)

    # Write if changed or if file doesn't exist
    if not BRAIN_INDEX.exists() or BRAIN_INDEX.read_text(encoding="utf-8") != content:
        with open(BRAIN_INDEX, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Updated: {BRAIN_INDEX}")
    else:
        print("brain/index.generated.md is up to date.")


def cmd_index(args) -> int:
    """Handle the brain index command."""
    force = getattr(args, "force", False)

    generate_only = args.generate_index_md and not force and not args.incremental
    if generate_only:
        print("Generating brain/index.generated.md...")
        generate_index_md()
        return 0

    if args.incremental:
        print("Running incremental indexing...")
        result = index_files(force=False)
    else:
        print("Running full brain indexing...")
        result = index_files(force=force)

    if args.generate_index_md:
        print("Generating brain/index.generated.md...")
        generate_index_md()

    return 0


def cmd_search(args) -> int:
    """Handle the brain search command."""
    query = args.query

    if not query:
        print("Error: Query is required.")
        print("Usage: tfn brain search <query> [--top-k N]")
        return 1

    top_k = getattr(args, "top_k", DEFAULT_TOP_K)

    results = search(query, top_k=top_k)

    # Output JSON for programmatic consumption (e.g. from tfn CLI)
    print(json.dumps(results))

    return 0


def main() -> None:
    """Main entry point for the brain-index script."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Task Force Null Brain Indexing and Vector Search"
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Index command
    index_parser = subparsers.add_parser("index", help="Index brain files")
    index_parser.add_argument(
        "--force", action="store_true",
        help="Force re-index all files even if unchanged"
    )
    index_parser.add_argument(
        "--incremental", action="store_true",
        help="Only index changed files"
    )
    index_parser.add_argument(
        "--generate-index-md", action="store_true",
        help="Generate brain/index.generated.md (on demand; not the committed stub)"
    )
    index_parser.set_defaults(func=cmd_index)

    # Search command
    search_parser = subparsers.add_parser("search", help="Search indexed content")
    search_parser.add_argument("query", help="Search query")
    search_parser.add_argument(
        "--top-k", type=int, default=DEFAULT_TOP_K,
        help=f"Number of results to return (default: {DEFAULT_TOP_K})"
    )
    search_parser.set_defaults(func=cmd_search)

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    args.func(args)


if __name__ == "__main__":
    main()