#!/usr/bin/env bun

import { VERSION, greet } from "./index.ts";

const name = process.argv[2];

console.log(greet(name));
console.log(`{{cookiecutter.project_name}} v${VERSION}`);
