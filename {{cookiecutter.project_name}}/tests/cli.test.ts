import { describe, expect, test } from "bun:test";
import { VERSION, greet } from "../src/index.ts";

describe("greet", () => {
	test("returns default greeting", () => {
		expect(greet()).toBe("Hello, World!");
	});

	test("returns greeting with custom name", () => {
		expect(greet("Bun")).toBe("Hello, Bun!");
	});
});

describe("VERSION", () => {
	test("is defined", () => {
		expect(VERSION).toBe("0.1.0");
	});
});

describe("cli", () => {
	test("runs without arguments", async () => {
		const proc = Bun.spawn(["bun", "run", "src/cli.ts"], {
			cwd: import.meta.dir.replace("/tests", ""),
			stdout: "pipe",
			stderr: "pipe",
		});

		const output = await new Response(proc.stdout).text();
		await proc.exited;

		expect(proc.exitCode).toBe(0);
		expect(output).toContain("Hello, World!");
	});

	test("runs with a name argument", async () => {
		const proc = Bun.spawn(["bun", "run", "src/cli.ts", "Bun"], {
			cwd: import.meta.dir.replace("/tests", ""),
			stdout: "pipe",
			stderr: "pipe",
		});

		const output = await new Response(proc.stdout).text();
		await proc.exited;

		expect(proc.exitCode).toBe(0);
		expect(output).toContain("Hello, Bun!");
	});
});
