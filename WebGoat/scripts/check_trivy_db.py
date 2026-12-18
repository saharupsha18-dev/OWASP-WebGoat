import json
import sys

from datetime import datetime,timezone

if len(sys.argv) < 2:
    print("ERROR: Metadata file path is missing.")
    sys.exit(2)

metadata_file= sys.argv[1]

try:
    with open(metadata_file) as f:
        metadata = json.load(f)

    updated_at = metadata["UpdatedAt"]

    updated_at = datetime.fromisoformat(updated_at.replace("Z", "+00:00"))

    now = datetime.now(timezone.utc)
    age = now - updated_at
    print(f"Database age: {age}")

    if age.total_seconds() >86400:
          sys.exit(1)
    sys.exit(0)      

except(OSError, KeyError, ValueError) :
    sys.exit(2)