# AGENTS.md - Cellranger Development Guide

This file provides guidelines for agentic coding agents working in this repository.

## Project Overview

This is a Cellranger repository (v10.0.0) - a single-cell genomics analysis pipeline from 10x Genomics. The codebase consists of:
- **Rust**: Core computational pipelines (~50 crates in `lib/rust/`)
- **Python**: Environment setup and debugging utilities
- **MRO**: Martian pipeline definitions (`mro/`)

## Build Commands

### Rust Development

```bash
# Build entire workspace
cd lib/rust && cargo build

# Build specific crate (example: cr_lib)
cargo build -p cr_lib

# Run all tests
cargo test

# Run tests for specific crate
cargo test -p cr_lib

# Run a single test by name
cargo test -p cr_lib test_gex_missing_gex_section

# Run tests with output
cargo test -p cr_lib -- --nocapture

# Check (linting + compilation, no linking)
cargo check

# Run clippy lints
cargo clippy

# Format code
cargo fmt --check  # Check only
cargo fmt          # Auto-format
```

### Python Development

```bash
# Setup Python environment (uses uv)
uv sync

# Run Python tests (if any)
pytest
```

## Code Style Guidelines

### Rust (Edition 2024)

#### Imports
- Use absolute paths with `crate::`, `super::`, or full module paths
- Group imports: std → external → crate → local
- **Never use wildcard imports** (`use foo::*` is denied)
- Use `use` statements directly in functions when only needed there

#### Naming Conventions
- **Variables/functions**: `snake_case` (e.g., `let gene_expression`)
- **Types/Enums**: `PascalCase` (e.g., `struct MultiConfigCsv`)
- **Constants**: `SCREAMING_SNAKE_CASE` (e.g., `const MAX_READS`)
- **Crate names**: `kebab-case` in Cargo.toml

#### Error Handling
- Use `anyhow` for application code (context-rich errors)
- Use `thiserror` for library code (custom error types)
- Always add context with `.context()` or `.with_context(|| ...)`
- Use `bail!` macro for early returns on errors

#### Types
- Prefer explicit types in public APIs
- Use `Arc<T>` for shared ownership
- Use `&str` over `&String` for string slices
- Use `Cow<'a, str>` for borrowed/owned strings

#### Clippy Lints (Strictly Enforced)
The workspace denies many clippy lints (see `Cargo.toml` lines 242-300):
- `cloned_instead_of_copied` - deny
- `explicit_iter_loop` - deny
- `implicit_clone` - deny
- `manual_let_else` - deny
- `wildcard_imports` - deny
- `needless_collect` - deny
- And many more - run `cargo clippy` to see all violations

#### Formatting
- Run `cargo fmt` before committing
- Maximum line length: 100 characters (default)
- Use 4 spaces for indentation

#### Testing
- Use `#[test]` for unit tests
- Use `#[cfg(test)]` module for test utilities
- Use `insta` for snapshot testing
- Use `tempfile` for temporary test files

### Python

- Follow PEP 8 style
- Use type hints where possible
- Use `ruff` for linting if available

## Project Structure

```
cellranger/
├── lib/rust/           # Rust source (main codebase)
│   ├── cr_lib/         # Main library crate
│   ├── multi/          # Multi pipeline config
│   ├── cr_types/       # Type definitions
│   └── ...             # Other crates
├── mro/                # Martian pipeline definitions
│   └── rna/           # RNA pipelines
├── bin/                # Binary executables
├── pyproject.toml     # Python config
└── README.md          # This repo's notes
```

## Common Development Tasks

### Running a Single Test in MULTI_PREFLIGHT

```bash
cd lib/rust
cargo test -p cr_lib multi_preflight
```

### Adding a New Stage

1. Create Rust implementation in `lib/rust/cr_lib/src/stages/`
2. Add MRO definition in `mro/rna/` or relevant directory
3. Register in `_cr_lib_stages.mro`

### Debugging Martian Pipelines

Set `MROFLAGS="--vdrmode=disable"` to preserve intermediate files:

```bash
export MROFLAGS="--vdrmode=disable"
cellranger count --id=test ...
```

## Key Dependencies

- **martian**: Pipeline execution framework
- **martian-derive**: Procedural macros for stages
- **martian-filetypes**: File type handling
- **cr_types**: Core type definitions
- **anyhow**: Error handling
- **serde**: Serialization

## Notes

- This is a learning repository with Cellranger v10.0.0 source
- Python environment uses Cellranger 9.0.1
- The workspace uses Rust edition 2024
