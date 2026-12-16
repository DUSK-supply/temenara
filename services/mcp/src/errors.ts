/** Structured tool errors. Never a stack trace (docs/specs/api-and-data.md section 0, rule 4). */

export const ERROR_CODES = ["plan_required", "not_found", "invalid_input", "rate_limited"] as const;
export type ErrorCode = (typeof ERROR_CODES)[number];

export interface ToolResult {
  [key: string]: unknown;
  content: { type: "text"; text: string }[];
  structuredContent: Record<string, unknown>;
  isError?: boolean;
}

export class ToolError extends Error {
  constructor(
    readonly code: ErrorCode,
    message: string,
    readonly extra: Record<string, unknown> = {},
  ) {
    super(message);
  }
}

export function ok(data: Record<string, unknown>): ToolResult {
  return { content: [{ type: "text", text: JSON.stringify(data) }], structuredContent: data };
}

export function fail(code: ErrorCode, message: string, extra: Record<string, unknown> = {}): ToolResult {
  const data = { error: { code, message, ...extra } };
  return { content: [{ type: "text", text: JSON.stringify(data) }], structuredContent: data, isError: true };
}
