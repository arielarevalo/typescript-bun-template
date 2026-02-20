# TypeScript Bun Template

A [Cookiecutter](https://github.com/cookiecutter/cookiecutter) template for TypeScript projects using [Bun](https://bun.sh/) for runtime and package management.

## Features

- **Bun runtime**: Fast TypeScript execution with no build step
- **Dual entry points**: CLI binary (`src/cli.ts`) and library exports (`src/index.ts`)
- **Biome**: Linting, formatting, and import organization
- **Strict TypeScript**: Full type checking with `tsc --noEmit`
- **Testing**: Built-in `bun test` with coverage support
- **CI/CD ready**: GitHub Actions workflow included
- **Multiple license options**: Choose from MIT, Apache 2.0, GPL 3.0, or no license

## Usage

### Prerequisites

- Python 3.13 or higher (for cookiecutter)
- [uvx](https://docs.astral.sh/uv/) (comes with uv)
- [Bun](https://bun.sh/) runtime

### Generate a new project

```bash
uvx cookiecutter gh:arielarevalo/typescript-bun-template
```

You'll be prompted for:

- **project_name**: Your project name (e.g., `my-awesome-project`)
- **project_description**: A short description of your project
- **author_name**: Your full name
- **author_email**: Your email address
- **github_username**: Your GitHub username
- **open_source_license**: Choose from MIT, Apache-2.0, GPL-3.0, or "Not open source"

### Non-interactive mode

```bash
uvx cookiecutter gh:arielarevalo/typescript-bun-template --no-input \
    project_name=my-project \
    project_description="My awesome project" \
    author_name="Your Name" \
    author_email="you@example.com" \
    github_username=yourusername \
    open_source_license=MIT
```

## Generated Project Structure

```
my-project/
├── .github/
│   └── workflows/
│       └── ci.yml           # GitHub Actions CI pipeline
├── src/
│   ├── index.ts             # Library exports
│   └── cli.ts               # CLI entry point (bin)
├── tests/
│   ├── setup.ts             # Test fixtures
│   └── cli.test.ts          # Tests
├── .gitignore               # Node/TypeScript gitignore
├── AGENTS.md                # Instructions for AI coding assistants
├── biome.json               # Biome linter/formatter config
├── LICENSE                  # Your chosen license
├── package.json             # Project config and dependencies
├── README.md                # Project documentation
└── tsconfig.json            # TypeScript compiler config
```

## What's Included

### Tool Configuration

- **Biome** (`biome.json`): Linting, formatting (tabs, 88 char width), import organization
- **TypeScript** (`tsconfig.json`): Strict mode, ESNext target, bundler resolution
- **Bun**: Native TypeScript execution, built-in test runner

### Development Dependencies

- `@biomejs/biome`: Linting and formatting
- `@types/bun`: Bun type definitions
- `typescript`: Type checking with `tsc --noEmit`

### GitHub Actions CI

Automated CI pipeline that runs on push and PR:

- Linting and formatting with Biome
- Type checking with TypeScript
- Tests with coverage via Bun

### Quality Commands

```bash
# Check lint and format
bunx biome check .

# Lint and auto-fix
bunx biome check --fix .

# Format code
bunx biome format --write .

# Type check
bunx tsc --noEmit

# Run tests
bun test

# Run all checks
bunx biome check --fix . && bunx tsc --noEmit && bun test
```

## Post-Generation Steps

After generating your project:

```bash
cd your-project-name
git init
git add .
git commit -m "Initial commit from typescript-bun-template"
```

Then start coding!

## License

This template itself is licensed under the MIT License. Generated projects will use the license you select during generation.
