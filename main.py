#!/usr/bin/env python3
"""Write the Node.js JSON cleanup program to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = '''const fs = require("fs");

// Read the whole JSON array from stdin (file descriptor 0).
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: keep only the first record seen for each id.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare ids numerically. Explicit comparisons stay exact for
// negative and large safe-integer ids, unlike subtraction.
function compareById(a, b) {
  if (a.id < b.id) return -1;
  if (a.id > b.id) return 1;
  return 0;
}

const survivors = [...firstById.values()];
survivors.sort(compareById);
process.stdout.write(JSON.stringify(survivors));
'''


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    with open(output_file, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(output_file, 0o644)


if __name__ == "__main__":
    main()
