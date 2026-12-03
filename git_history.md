# Git History Cleanup Assignment

## 1. Before Rebase onto Main

\<!-- Command: git log --oneline --graph  The feature branch was already based on main before the rebase. -->

## 2. After Rebase onto Main

\<!-- Command: git rebase main  Output: Current branch feature/payment-module is up to date. -->
<!--
Command: git log --oneline --graph

* 4100333 (HEAD -> feature/payment-module) fix: validate payment amount
* 78eeb41 WIP: payment failed
* 11b5e09 fix: validate payment amount
* 9b80a7c Add payment validation
* a7e05f7 (main) Add payment completion check
* bed0b66 Add payment status
* 5fceee3 Initial payment project

The feature branch has a linear history based on main.
-->

\<!-- Command: git log --oneline --graph  The rebase did not need to replay any commits because main was already an ancestor of the feature branch. -->

## 3. Before Interactive Rebase

\<!-- The feature branch contained several WIP and temporary commits, including the temporary test function and its removal.  Interactive rebase was used to clean these commits. -->

## 4. Interactive Rebase Operations

\<!-- 1. Squashed the WIP validation commit into the original payment    validation commit.  2. Reworded commit messages using Conventional Commit format.  3. Dropped the temporary test function commit.  4. Dropped the commit that removed the temporary test function. -->

## 5. After Interactive Rebase

\<!-- Final history (commit messages):  fix: validate payment amount WIP: payment failed fix: correct payment validation Add payment validation Add payment completion check  The feature branch has a linear history based on main. -->

## 6. Reflection

### What Changed?

The WIP validation commit was squashed into the original payment
validation commit. The temporary test function and its removal
commits were dropped because their combined effect was unnecessary.

Commit messages were reworded to follow Conventional Commit format,
using the fix: prefix.

The feature branch was rebased onto main. Git reported that the
branch was already up to date, so no commits needed to be replayed.

### Why Is Clean History Better for a Code Reviewer?

A clean history makes the project's development easier to understand.
It removes unnecessary WIP commits and temporary changes, allowing
reviewers to focus on meaningful changes.

### When Would I Choose Merge Over Rebase?

I would choose merge when integrating a shared branch that other
developers are already using. Merge preserves the original branch
history and avoids rewriting commits that other developers may
already depend on.
