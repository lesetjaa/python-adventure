# Day 00 — Repository Setup

- Date: 2026-06-22
- Duration: setup
- Course section: 100 Days of Code — Initial setup

## Summary

Initialized the repository structure for tracking daily progress on the 100 Days of Code™ Python bootcamp. This day's folder and documentation structure was AI-generated.

## Repository Structure

The folder layout follows a hybrid approach:

- `days/day-XX/README.md` — daily entry (notes, summary, snippets).
- `days/day-XX/scripts/` — runnable scripts and code for that day.
- `projects/` — larger, multi-file projects that span multiple days.
- `COMMIT_MESSAGES.md` — commit message guidelines.

## Key files

- [README.md](../../README.md) — main project overview.
- [COMMIT_MESSAGES.md](../../COMMIT_MESSAGES.md) — commit conventions.
- [days/day-template/](../day-template/) — template for future days.

## Notes & Resources

- This folder structure and documentation was generated with AI assistance to establish a clean, scalable format.
- Adapted from best practices for project-based learning logs.

## Start a new day

From the repository root, run:

```sh
bash scripts/new-day.sh
```

The script asks for the day number, creates the day's folders and starter files, and fills in a README template to edit.
