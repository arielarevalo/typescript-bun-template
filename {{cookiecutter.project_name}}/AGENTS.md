# Agent Instructions for {{cookiecutter.project_name}}

## Project Type
TypeScript application using Bun runtime and package manager

## Run Commands
```bash
# Run the CLI
bun run src/cli.ts

# Run with arguments
bun run src/cli.ts <name>

# Import as library
# import { greet, VERSION } from "{{cookiecutter.project_name}}";
```

## Test Commands
```bash
# Run all tests
bun test

# Run with coverage
bun test --coverage

# Run specific test file
bun test tests/cli.test.ts

# Run with watch mode
bun test --watch
```

## Quality Checks
```bash
# Check lint and format
bunx biome check .

# Lint and auto-fix
bunx biome check --fix .

# Format code
bunx biome format --write .

# Type check
bunx tsc --noEmit

# Run all checks
bunx biome check --fix . && bunx tsc --noEmit && bun test
```

## Project-Specific Conventions

### Code Style
- Flat `src/` layout with `index.ts` (library) and `cli.ts` (binary)
- Type hints required on all functions
- Tabs for indentation (enforced by Biome)
- Line width: 88 characters
- Descriptive names, no type-redundant suffixes

### Testing
- All tests in `tests/` directory
- Use `bun:test` (describe, test, expect)
- Aim for 80% coverage per feature
- Test types: unit, integration, e2e

### Dependencies
- Add runtime dependencies: `bun add <package>`
- Add dev dependencies: `bun add -d <package>`
- Bun runs TypeScript natively (no build step needed)

### Git Workflow
- Branch from `main`
- Run quality checks before committing
- All tests must pass before commit
- Never push until instructed
