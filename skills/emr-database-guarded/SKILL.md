---
name: emr-database-guard
description: Review and guard EMR database-affecting commands, Laravel artisan operations, migrations, seeders, SQL scripts, Eloquent query changes, and data-fix code before execution. Use for EMR database safety whenever Codex may run or edit anything that can alter schema or data, including migrations, wipes, truncation, mass updates or deletes, raw SQL, seeders, jobs, and production-like data scripts.
---

# EMR Database — Safety Guard

## Core Rule

Treat database state as protected by default. Do not run destructive schema or data commands unless the user explicitly asks for that exact operation after seeing the risk.

Prefer read-only inspection, reversible migrations, scoped updates, backups, dry runs, and transaction-wrapped previews.

## Required Workflow

1. Classify the requested action before running commands or editing database-affecting code.
2. Run `scripts/check_db_safety.py` against proposed commands or changed files when practical.
3. If the action is read-only, proceed normally.
4. If the action can alter schema or data, explain the exact target, expected row/table impact, and rollback/backup plan before proceeding.
5. If the action is dangerous or ambiguous, stop and ask for explicit confirmation. Do not infer consent from broad requests like "fix it", "run setup", or "make database work".

## Risk Classes

### Allowed Without Extra Confirmation

- Read-only commands: `php artisan migrate:status`, `php artisan route:list`, `php artisan config:show`, `php artisan tinker` only for selects/counts.
- SQL reads: `SELECT`, `SHOW`, `DESCRIBE`, `EXPLAIN`.
- Code inspection and tests that do not mutate real databases.
- Creating a new migration file without running it.

### Requires Caution And Clear Scope

- `php artisan migrate` on a local/dev database.
- New migrations using `Schema::create`, `Schema::table`, `addColumn`, `renameColumn`, indexes, or constraints.
- Scoped data fixes with explicit `WHERE`/primary keys and small expected row counts.
- Seeder or factory changes for local/test data only.
- Eloquent/query builder `update`, `delete`, `forceDelete`, `restore`, `insert`, `upsert`, `increment`, `decrement`, `chunkById` writes, or queued jobs that perform writes.

Before proceeding, verify environment, database connection, target table(s), expected row count, and rollback plan.

### Block Until Explicit User Approval

- `php artisan migrate:fresh`, `migrate:refresh`, `migrate:reset`, `db:wipe`, `schema:dump --prune`, `passport:install --force`, destructive seed/reset commands, or any command with `--force` affecting database state.
- SQL or schema operations using `DROP`, `TRUNCATE`, `ALTER`, `RENAME`, `DELETE`, `UPDATE`, `INSERT INTO`, `MERGE`, `REPLACE`, `CREATE OR REPLACE`.
- Unscoped or broad writes: `UPDATE table SET ...` without `WHERE`, `DELETE FROM table` without `WHERE`, query builder/Eloquent updates/deletes without a narrow predicate.
- Changes to migration history tables or direct edits to production data.
- Any operation on production/staging/shared databases unless the user names the environment and approves the exact command.

## Laravel Guardrails

- Never run `migrate:fresh`, `migrate:refresh`, `migrate:reset`, `db:wipe`, or destructive seeders as a convenience step.
- Prefer `php artisan migrate:status` before `php artisan migrate`.
- Check `.env`, `APP_ENV`, `DB_CONNECTION`, `DB_DATABASE`, and the command target before running migrations.
- Do not use `--force` for database commands without explicit approval.
- For data corrections, prefer a dedicated, reversible command or migration with:
  - preflight counts,
  - a dry-run option,
  - transaction use where supported,
  - narrow `WHERE` clauses,
  - logging of affected IDs/counts,
  - rollback notes.

## Safer Patterns

Use these patterns when implementing database changes:

```php
DB::transaction(function () use ($ids) {
    Patient::whereIn('id', $ids)->update([
        'updated_at' => now(),
    ]);
});
```

```php
$query = Encounter::where('toecode', 'ER')->whereDate('created_at', today());
$count = (clone $query)->count();

if ($this->option('dry-run')) {
    $this->info("Would update {$count} encounters.");
    return self::SUCCESS;
}
```

Avoid these patterns unless explicitly approved:

```php
Patient::query()->delete();
DB::table('henctr')->update(['toecode' => 'ER']);
DB::statement('TRUNCATE TABLE hpersonal');
```

## Safety Scanner

Use the bundled scanner for proposed shell commands, SQL, PHP, migration, seeder, and script files:

```bash
python scripts/check_db_safety.py --text "php artisan migrate:fresh --seed"
python scripts/check_db_safety.py database/migrations/2026_01_01_000000_change_table.php
```

The scanner is conservative. Treat `block` findings as stop-and-confirm. Treat `warn` findings as requiring human-readable risk notes and scope checks.
