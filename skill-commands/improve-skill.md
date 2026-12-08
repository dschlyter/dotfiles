---
name: improve-skill
description: Suggest improvements to one of our skills
---

The user will ask about one of our skills. The goal is to review the quality of this skill and identify potential improvements.

If the skill asked for does not exist, it might also be a command. Check the command dir as well.

## Review

First, read the skill and assess it.

We also want to make a comparison with alternatives. Search the web for similar skills, or general practice around writing skills. Use this as a comparison point, and do a critical review.

If working inside a company context, searching documentation and codebases for skills that are similar is also a good comparison point.

Add the current session (if it exists) as a data point - how did the skill actually perform?
Past sessions can also be searched, transcripts in `~/.claude/projects/*/*.jsonl` contain `<command-name>/<skill>` on invocation.

## Prefer Simplicity

Skills should ideally be simple, provide the right information but trust the agent's capabilities (which will improve over time) to handle the details.

We should avoid being overly prescriptive and provide too detailed and explicit steps. Also avoid excessively guarding against a specific error or issue that might have occurred, consider if such defensiveness makes sense in the overall picture.

## Write Review

Present to the user first a summary review with a few sentences.

Then provide a numbered list of issues, and potentially improvements.

## Make improvements

The user should first confirm that we should make improvements and identify the issues.

Draft a small addition or change, or even better removal of text, to the skill, and display this to the user for confirmation. Only update skill files after approval.

Work on the issues one by one until all issues identified by the user are solved. This keeps the user in the loop for details, which keeps the skill high quality.