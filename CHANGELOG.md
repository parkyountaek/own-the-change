# Changelog

## 0.3.5 development

- Both hosts now explain the same condition before and after a change, point to the code decision, and separate executed paths from simulations and predictions.
- Ask for a simpler explanation, a focused code walkthrough or a flow diagram. Understanding Checks can emphasize basics, design or application within the existing question budget.
- Review selected records for repeated misconceptions and later corrections without generating a learner profile. The record format stays unchanged.
- Update both host packages and start a fresh session after publication.

## 0.3.4 development

- The five named entries are configured for explicit invocation on both hosts (`disable-model-invocation` in Claude, `allow_implicit_invocation: false` in Codex), so plain-language requests use the shared skill on both. Contract tests check that matching entries load the same protocol mode.
- One canonical wording rule: lead with the conclusion, one short sentence per debrief topic, one-sentence questions, brief parallel choices, at most two feedback sentences, and the shorter word when the meaning is the same. Questions and choices are numbered plain text, never a host question or form tool.
- Tighter protocol wording makes the reader modes up to 11.6 percent shorter in characters (`understanding` 24,223 to 21,405; `demo` and `doctor` 0.3 percent; `research` unchanged); the intended rule changes are the ones listed here. A test keeps every mode under 25,000 characters as a growth guard, not a token guarantee, and a truncated read must be completed before continuing.
- A new `review` mode loads follow-up rules for a later review without saving. Status is now fixed for missing evidence: `unknown` outside a Plan Check, `not_confirmed` with evidence and no answer, and `not_confirmed` for a Plan Check with a known goal. The validator still accepts earlier records.
- A conversation-only checkpoint no longer fails when `docs/ai-understanding` is unusable; that check runs only for a record path.
- Answer ordering uses `prepare_question.py --order` with choice numbers only. The JSON form put braces and quotes into the command, which Claude Code's shell check holds for approval, so Claude needed a prompt for every question while Codex did not. JSON stdin still works.
- The Stop hook fingerprints from the repository root, hashes untracked content without stopping at links, and shows the shortcut without caching when any Git step fails (status, listing, hashing, or diff). It runs `git status` once per stop instead of twice.
- Both host packages advance to 0.3.4. Update the plugin on each host and start a fresh session. The Stop shortcut stays Claude-only. No tag or GitHub release is implied.

## 0.3.3 development

- Show the Claude Stop shortcut once per set of pending changes in a session. When the same session stops again with identical staged, unstaged, and untracked content (for example after a debrief or a question-only turn), the hook stays quiet; a new edit or a new session shows it again. The hook keeps only a checksum per session in a private per-user temporary directory, reads no file contents into output, and still never writes a record. Without a session ID on stdin it shows the shortcut as before.
- Both host packages advance to 0.3.3 for the changed hook. Update the installed plugin and start a fresh session. No tag or GitHub release is implied.

## 0.3.2 - 2026-09-21

First tagged release (`v0.3.2`). Earlier versions were installable development snapshots from this repository's marketplaces and were never tagged.

- Ground Understanding Check questions in the final scoped change only: subagent or reviewer commentary, intermediate attempts, and discarded alternatives are not question material unless their effect survives in the code or a recorded remaining risk. Add a host smoke scenario for checks run after internal review commentary.
- Let the protocol reader skip already loaded sections on a mode switch with repeatable `--have <earlier-mode>`. In the complete workflow this avoids reprinting the shared sections (about half of three full mode loads); characters are still not billed tokens, and compaction or a version change requires a full reread.
- Show the Claude Stop shortcut only when the working tree has pending Git changes; a clean tree or a directory outside Git stays quiet. The hook still only suggests commands and never writes a record.
- State "follow links" in the shared skill entry so symlinked project discovery resolves the bundled helper paths, matching the named checkpoint skills.
- Both host packages advance to 0.3.2 for the changed hook, skill entry, reader, and protocol. Update the installed plugin and start a fresh session.

## 0.3.1 development

- Check the reason through concrete before/after cases or tests instead of defaulting to an abstract first question. Internally ground each distractor in a distinct code or requirement misunderstanding; do not print extra rationale or extend the ordering-helper payload.
- Replace weak fictional whitespace options with executable input/output and near-miss distinctions. Regression tests check their answer evidence and complete, unsure, and stopped record mappings; they do not certify arbitrary generated questions or human learning.
- Preserve the four-content-plus-uncertainty format, risk-based question budgets, number-only replies, short entry points, no-save behavior, and record schema. Refresh both host packages to 0.3.1; no tag, release, publication, or personal reinstall is implied.
- Retain the [0.2.3 versus 0.3.0 token pilot](docs/research/2026-09-11-token-pilot.md) with all eight runs and its limitations. Those savings are not measurements of 0.3.1.

## 0.3.0 development

- Bundle Demo and read-only Doctor actions for Claude and Codex; no source clone is needed to try the synthetic change.
- Use four content choices plus an explicit fifth uncertainty choice. A stateless helper preserves answer content while varying its position without a fixed cycle or immediate repeat.
- Strengthen concrete prediction/related-fix questions, specific misconception feedback, and natural conversational wording. Correct selections still do not prove independent explanation or long-term learning.
- Keep all eleven skill/command entry bodies within 250 characters. Load relevant canonical sections on demand, reuse unchanged evidence, and avoid repeated record writes. Actual token savings are not yet measured.
- Offer conversation-only completion and an explicit first-save destination/privacy choice. Record schema and legacy compatibility are unchanged.
- Replace the free-text first-use issue template with a selection-based form; explanations and follow-up remain optional. Add an informal two-task comparison and a learning-design review.
- Both host manifests advance to 0.3.0. This is a development version, not a tag or GitHub release. See the acceptance ledger for observed checks and remaining gaps.

## 0.2.3 development

- Understanding Check now normally asks three multiple-choice questions, with two for low-risk changes and up to five for high-risk changes. Distinct evidence-supported coverage, visible progress, and one-question-at-a-time pacing replace the single-question default.
- Brief feedback advances the planned sequence even after an incorrect or unsure reply, without adding retries, remedial questions, or required essays. Users can shorten the check, skip a question, or stop; earlier answers and gaps are preserved.
- Conversation examples and smoke scenarios cover complete and interrupted checks. Record fields and the distinction between recognition and independent explanation are unchanged.
- Both host packages advance to 0.2.3 for the changed instructions. Update the installed plugin and start a fresh session. No tag or GitHub release is implied.

## 0.2.2 development

- Understanding Check now defaults to one multiple-choice question with number-only answers, an unsure choice, short feedback, and no required essay or retry. Free-text explanation and additional depth are opt-in.
- New records include `response_mode`. The validator rejects choice-only `confirmed` records and contradictory response modes, while continuing to read older records without the new field unchanged.
- Both host packages advance to 0.2.2. No tag or GitHub release is implied. Update the installed plugin and start a new session to receive the changed protocol.

## 0.2.1 development

At this point no tag or GitHub release existed; development packages were available through this repository's Claude and Codex marketplaces. See the [acceptance checklist](docs/acceptance-checklist.md) for tested installation methods and known limits.

### Added

- A README campaign image, live test badge, sharing kit, and explicit Codex development credit with co-author guidance for new assisted commits.
- Three native Codex checkpoint skills with picker labels and starter prompts. Use `/skills` to choose an action without writing a long prompt.
- A runnable synthetic demo, a short reading walkthrough, and optional first-use feedback and launch drafts.
- Contributor attribution, newcomer contribution ideas, code ownership, and support routes.
- Repository-root Claude and Codex marketplaces with separate complete packages, installable from `parkyountaek/own-the-change` through each host's plugin commands without a manual clone or build.
- A marketplace refresh command and CI checks that keep distribution files synchronized with canonical sources and reject unexpected files or symlinks.
- Self-contained Claude Code and Codex packages built from one maintained protocol.
- A generated Claude marketplace catalog that references its adjacent complete package.
- Explicit runtime language selection, preserving English schema identifiers and original user answers.
- Automated coverage for package isolation, localized records, installation collisions, and record-path boundaries.
- A synthetic host smoke test, contribution and security guidance, and a release checklist.
- Expanded README background explaining the gap between completed code and maintainable knowledge.
- A README everyday-use walkthrough covering target-project startup, debrief, optional planning, understanding questions, saved records, review, and troubleshooting.
- A one-command Claude launcher that builds a temporary package, opens the target project, and cleans up the package on exit without registering a marketplace.
- A lightweight code of conduct, a feature request template, and pinned development-only Ruff/ShellCheck checks in CI.
- Public homepage and repository links in both host manifests.
- A four-case smoke fixture covering surrounding, repeated, empty, and nonbreaking whitespace.

### Changed

- The generic skill defaults to Change Debrief when explicitly invoked without a checkpoint; installation and usage questions do not start a checkpoint.
- The README leads with a concrete change, installation, and first use; detailed local setup is collapsible.
- Both distribution manifests advance to 0.2.1 for the changed public package content. No tag or GitHub release is implied.
- Records use structured response and evidence fields, an explicit diff scope, `record_kind`, and a date list plus reason for follow-up. Older records require explicit migration; validation does not rewrite them.
- Actual local records are ignored by Git in this repository; public examples live in a separate fictional-fixture directory.
- Checkpoints respect the requested scope, reuse supplied evidence and answers, and allow skipping without blocking coding.
- User guides and shared instructions use plainer English; contributor guidance now covers terminology and tone. Commands, schema identifiers, and required record headings are unchanged.
- Claude marketplace metadata is now a build template, not an installable source-adapter catalog.

### Fixed

- Status-line validation rejected a matching status followed by a dash. Common dash separators now work without accepting a different status value.
- The `claude-project` setup hint now uses the launcher instead of suggesting a build path that may already exist.
- The launcher now supports Python module invocation and reports a file target as "not a directory."
- Package permissions copied from private source files: generated data now uses `644`, designated executables and directories use `755`, and source/existing parent permissions are preserved. Content-only copies avoid carrying source extended metadata.
- Source-relative paths that could fail after a host copied a plugin into its cache.
- Assessed statuses without an answer or required evidence, inconsistent record fields, and invalid follow-up dates.
- Malformed quoted/plain YAML scalars and actual/example directory confusion, including directory aliases.
- Context resolution that accepted an external record-directory symlink or a file occupying a record-directory path.
- Missing Claude command descriptions reported by the real host validator.
- Unresolved Claude plugin-root references; commands now use `${CLAUDE_PLUGIN_ROOT}` substitution.
- Ambiguous record privacy checks: the context helper now checks the exact path, reports tracking and ignore matches separately, and checks final-path links.

### Known limits

Claude cache-only loading remains unverified. The interactive launcher showed its commands and Stop shortcuts; its debrief was canceled at the normal permission prompt. Codex completed cache-only loading, but its plugin-list command still needed the local marketplace source. Real-user answer assessment and delayed recall have not been observed. These limits do not establish a measured learning benefit or compatibility with untested hosts.
