#!/usr/bin/env bash
set -euo pipefail

if ! read -r -p "What day are you starting? " day; then
  printf '\nNo day number provided.\n' >&2
  exit 1
fi

if [[ ! "$day" =~ ^[0-9]{1,3}$ ]]; then
  printf 'Enter a day number from 1 to 100.\n' >&2
  exit 1
fi

day_number=$((10#$day))
if (( day_number < 1 || day_number > 100 )); then
  printf 'Enter a day number from 1 to 100.\n' >&2
  exit 1
fi

day_dir="days/day-$(printf '%02d' "$day_number")"
if [[ -e "$day_dir" || -L "$day_dir" ]]; then
  printf '%s already exists; not overwriting it.\n' "$day_dir" >&2
  exit 1
fi

mkdir -p "$day_dir/app" "$day_dir/scripts" "$day_dir/project"
touch "$day_dir/NOTES.md" "$day_dir/app/main.py" "$day_dir/scripts/main.py" "$day_dir/project/main.py"

cat > "$day_dir/README.md" <<EOF
# Day $day_number — [Topic]

- Date: $(date +%Y-%m-%d)

## Summary

- [Briefly describe what you worked on and what you built.]

## Repository Structure

- \`app/\` — project files.
- \`scripts/\` — standalone scripts and exercises.
- \`project/\` — Goal project.

## Key files

- [NOTES.md](./NOTES.md) — notes and takeaways.
- [app/main.py](./app/main.py) — app entry point.
- [scripts/main.py](./scripts/main.py) — script entry point.

## Resources

- [Resource name](URL)
EOF

printf 'Created %s. Edit %s/README.md to fill in the details.\n' "$day_dir" "$day_dir"
cd "$day_dir"
