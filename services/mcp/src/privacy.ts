/**
 * Privacy contract (docs/specs/api-and-data.md section 0, rule 1): IDs and initials only.
 * No client names, contact details, notes or health content in any request or response.
 */

export const FORBIDDEN_FIELD_NAMES = [
  "name",
  "surname",
  "email",
  "email_client",
  "phone",
  "mobile",
  "address",
  "postcode",
  "dob",
  "date_of_birth",
  "diagnosis",
  "medication",
  "notes",
  "note",
  "clinical_notes",
  "presenting_issue",
] as const;

const FORBIDDEN = new Set<string>(FORBIDDEN_FIELD_NAMES);

/** True for a field name that could carry client data. `short_name` and `note_code` are allowed. */
export function isForbiddenKey(key: string): boolean {
  const k = key.toLowerCase();
  return FORBIDDEN.has(k) || /^(client|patient|first|last|full|contact)_name$/.test(k) || /_notes$/.test(k);
}

/** Every forbidden key found at any depth, as a dotted path. Empty means clean. */
export function findForbiddenKeys(value: unknown, path = ""): string[] {
  if (Array.isArray(value)) {
    return value.flatMap((v, i) => findForbiddenKeys(v, `${path}[${i}]`));
  }
  if (value !== null && typeof value === "object") {
    return Object.entries(value).flatMap(([k, v]) => {
      const here = path ? `${path}.${k}` : k;
      return [...(isForbiddenKey(k) ? [here] : []), ...findForbiddenKeys(v, here)];
    });
  }
  return [];
}
