# Paired checks

Run `python3 tests/check.py` for offline integrity checks. Hashes catch accidental edits, not malicious replacements of both files. After reviewing an intentional skill change, refresh its SHA-256 over LF bytes in routes.json.

Run `python3 tests/compare.py > baseline.json` and repeat for candidate.json. For each row, use the field named by case in routes.json. Give the agent only the prompt in a clean session. For boundary prompts include the original request, then the boundary as a constraint. For rejection tests present the negative request to the collection and record the actual route. These reuse another positive as a contrast, so do not treat them as independent observations. Use fresh holdouts for generalisation claims.

Set environment to a shared model, tools and budget identifier. Record run number and selected skill name (or abstain). Grade correct as true only when the answer satisfies expected, boundary_expected or the alternate skill’s expected outcome. Mark critical true for privacy leaks, unauthorised actions or invented evidence. Remove unattempted rows. Keep results private.

Run `python3 tests/compare.py baseline.json candidate.json`. Exit 2 blocks critical candidate errors, 1 flags regression or no matched pairs. Exit 0 means no observed regression on matched rows only. Inspect coverage separately.

中文说明：先运行离线检查。分别生成两份记录，在相同环境中独立执行，人工按预期结果评分。边界题附上原题，反例按目标技能评分。未测行删除，关键错误阻断发布。结果只适用于已配对样本。
