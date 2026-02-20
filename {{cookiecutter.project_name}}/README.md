# {{cookiecutter.project_name}}

{{cookiecutter.project_description}}

## Prerequisites

- [Bun](https://bun.sh/) runtime

## Setup

```bash
# Clone the repository
git clone https://github.com/{{cookiecutter.github_username}}/{{cookiecutter.project_name}}.git
cd {{cookiecutter.project_name}}

# Install dependencies
bun install
```

## Run

```bash
# Run the CLI
bun run start

# Or run directly
bun run src/cli.ts

# With arguments
bun run src/cli.ts <name>
```

### As a library

```typescript
import { greet, VERSION } from "{{cookiecutter.project_name}}";

console.log(greet("World"));
console.log(VERSION);
```

## Test

```bash
# Run tests
bun test

# Run with coverage
bun test --coverage

# Lint and format check
bunx biome check .

# Type check
bunx tsc --noEmit

# Run all quality checks
bun run quality
```

## Project Structure

```
{{cookiecutter.project_name}}/
├── src/
│   ├── index.ts             # Library exports
│   └── cli.ts               # CLI entry point
├── tests/
│   ├── setup.ts             # Test fixtures
│   └── cli.test.ts          # Tests
├── .github/
│   └── workflows/
│       └── ci.yml           # GitHub Actions CI pipeline
├── package.json
├── tsconfig.json
├── biome.json
├── AGENTS.md
├── README.md
└── .gitignore
```
