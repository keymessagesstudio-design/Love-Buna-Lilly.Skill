# OUT-LOOP · design before deployment

Give the smallest runnable design for the user's actual environment. Do not claim anything is installed,
sent or scheduled without an authorized successful action. Avoid nested schedules or retries.
An explicit draft-only instruction applies to every run.

## Output

1. Loop specification with the six fields below.
2. One portable prompt for one run, including inputs, allowed actions, output, checks, and stopping rules.
3. The chosen runtime's install kit, the earliest likely failure and the named human checkpoint.
   Put unknown machine paths and credentials outside the prompt. Never include secrets.

| Field | Define |
|---|---|
| Trigger | Time and timezone, event or manual request. Handle missed and overlapping triggers. |
| Goal | Observable acceptance tests and the exact work product. |
| Actions | Allowed reads and writes. Keep external actions such as sending or publishing separate. |
| Verify | Independent read-only check of the final artifact against the original requirements. |
| State | Use an authorized project path such as `.enloop/state.json` with job ID, last successful input key, output path and open items. |
| Stop | Time limit, up to two repairs, stop on repeated failure or missing input, and who takes over. |

Use a stable key such as job plus date and input revision. Skip already completed work.
Write to a temporary file and replace the final draft only after verification. Keep prior valid output on failure.
Do not log personal data or secrets. Mark an incomplete job as open. Distinguish cap, unverified and pass.

## Pick one runtime

- For an observable finish line in Claude Code, use [/goal](https://code.claude.com/docs/en/goal).
  Require a concise printed test result that the evaluator can see. A model verdict alone cannot verify a file.
- For a cadence in an open session use `/loop`. Check the local command help for its exact syntax.
- For unattended work use the platform scheduler with one bounded command per trigger, or the user's existing automation service.
  Verify the working directory, timezone, authentication and minimal tool permissions for that account.
  Keep the schedule disabled until a test run is approved if the request was design-only.
- If a project-specific verifier must run before a Claude Code stop, use the optional hook below.
  A verifier should account for prior work and detect unchanged failures.

## Scheduler examples

Choose a supported executable and a working directory. One-shot `claude -p` should receive a self-contained
prompt. Use an absolute path when the scheduler has a different PATH. Prepare the project directory first.
Test a single draft run manually before activating any recurring job.

### Windows Task Scheduler

Set the program to the full path of `claude.exe`, arguments to `-p "..."` with the actual one-run prompt,
and Start in to the project root. Have the prompt save the draft and status to explicit authorized files.
Choose local weekdays at the agreed time. Check the scheduler's own timezone against the requested timezone.
Set the time limit on the task settings. A PowerShell settings object for a 20-minute ceiling is

```powershell
New-ScheduledTaskSettingsSet -ExecutionTimeLimit (New-TimeSpan -Minutes 20) -MultipleInstances IgnoreNew
```

[Task Scheduler settings](https://learn.microsoft.com/en-us/powershell/module/scheduledtasks/new-scheduledtasksettingsset)
limit the task. Windows `timeout.exe` only delays a command. Verify the runner exits and state is marked on cancellation.

### Linux and macOS

For Linux with GNU timeout and flock available, an example weekday 08:00 cron entry is

```text
0 8 * * 1-5 cd "$HOME/project" && /usr/bin/flock -n .enloop/job.lock /usr/bin/timeout -k 15s 20m claude -p "..." >> .enloop/run.log 2>&1
```

Create the output directory in setup. Replace the prompt and paths before use. Confirm that the cron timezone matches.
For macOS, choose launchd and a bounded wrapper suited to that machine. Never assume GNU tools are installed.
If no CLI exists, use an authorized automation service with the same scope, state, verification and handoff.

## Optional Stop hook

In a trusted project copy `scripts/stop_gate.py` to `.enloop/stop_gate.py` beside a read-only `.enloop/check.py`.
The checker must inspect the final work. Exit 0 for success, 1 for a repairable failure, 2 for a missing prerequisite
or the same unresolved fault twice. Print only a short safe diagnostic. Keep the verifier outside the maker's editable files.

Merge this entry into existing project settings only with authorization. This example assumes a POSIX shell and Python 3.

```json
{"hooks":{"Stop":[{"hooks":[{"type":"command","command":"python3 \"$CLAUDE_PROJECT_DIR/.enloop/stop_gate.py\"","timeout":45}]}]}}
```

On Windows use the installed Python executable and absolute quoted hook path with correct JSON escaping.
Keep the hook timeout longer than the verifier timeout, 30 seconds by default (`ENLOOP_CHECK_TIMEOUT`).
The gate records `.enloop/gate-SESSION.json` and checks even after the last allowed fix.
On failure after two forced repairs, or on an unavailable check, it allows the stop and reports a human handoff.
A gate warning is not a successful job. Have the scheduler inspect the stored result.
Review [Claude Code hook settings](https://code.claude.com/docs/en/hooks#stop) when changing the runtime.
