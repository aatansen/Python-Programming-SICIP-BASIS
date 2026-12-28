<div align="center">
<h1>Git & Github</h1>
</div>

# Content

- [Content](#content)
  - [Git \& GitHub](#git--github)
    - [What is Git?](#what-is-git)
    - [What is Version Control?](#what-is-version-control)
      - [Types](#types)
    - [What Can Version Control Do?](#what-can-version-control-do)
    - [Popular Version Control Systems](#popular-version-control-systems)
    - [Inventor of Git](#inventor-of-git)
  - [Git Setup](#git-setup)
    - [Install Git](#install-git)
    - [GitHub Setup](#github-setup)
    - [Create Repository](#create-repository)
  - [Git Configuration](#git-configuration)
    - [Local vs Global Config](#local-vs-global-config)
      - [Local](#local)
      - [Global](#global)
  - [Git Workflow](#git-workflow)
    - [Staging vs Commit](#staging-vs-commit)
      - [Staging](#staging)
      - [Commit](#commit)
    - [Commit Structure](#commit-structure)
  - [Git History](#git-history)
    - [Git Log](#git-log)
    - [Useful Git History Commands](#useful-git-history-commands)
    - [Diff](#diff)
    - [Revert](#revert)
    - [Push](#push)
  - [Branching](#branching)
  - [What is a Branch?](#what-is-a-branch)
    - [Branch Characteristics](#branch-characteristics)
    - [Branch Operations](#branch-operations)
    - [Branch Conflicts](#branch-conflicts)
  - [Fetch, Merge, Pull](#fetch-merge-pull)
  - [Push / Pull Workflow](#push--pull-workflow)
  - [Stash](#stash)
  - [Merge Strategies](#merge-strategies)
  - [Git Rebase](#git-rebase)
  - [Merge vs Rebase vs Squash](#merge-vs-rebase-vs-squash)
  - [Advanced Git Tools](#advanced-git-tools)
  - [GitHub Features](#github-features)
  - [Bonus Topics](#bonus-topics)

## Git & GitHub

### What is Git?

- Git is a **popular version control system** used in software development.
- It is:

  - Open source
  - Scalable
  - Widely used in industry

---
[⬆️ Go to Content](#content)

### What is Version Control?

- A system to manage changes in files, programs, and directories.

#### Types

- Centralized (e.g., SVN, Perforce)
- Distributed (e.g., Git, Mercurial)

---
[⬆️ Go to Content](#content)

### What Can Version Control Do?

- Track files in different states
- Combine different versions of files
- Identify specific versions
- Revert changes when needed

---
[⬆️ Go to Content](#content)

### Popular Version Control Systems

- Git → Distributed, most widely used
- Subversion (SVN) → Centralized, simple workflow
- Mercurial → Distributed, beginner-friendly
- CVS → Older centralized system
- Perforce (Helix Core) → Enterprise-level centralized system
- Bazaar → Simple distributed system
- Monotone → Focus on integrity and simplicity

---
[⬆️ Go to Content](#content)

### Inventor of Git

> **Linus Torvalds**

- Created Linux kernel (1991)
- Created Git (2005) for Linux development management
- Other projects:

  - Subsurface (diving software)
  - Audio noise experimentation

---
[⬆️ Go to Content](#content)

## Git Setup

### Install Git

- [https://git-scm.com/install/windows](https://git-scm.com/install/windows)

  ```sh
  git --version
  ```

### GitHub Setup

- [https://github.com/login](https://github.com/login)

---
[⬆️ Go to Content](#content)

### Create Repository

- A repository (repo) is a directory containing:

  - Files
  - Sub-directories
  - Git history

⚠️ Do not edit `.git` folder manually

- Create repo locally:

  ```sh
  git init
  ```

- Clone existing repo:

  ```sh
  git clone <repo-url>
  ```

---
[⬆️ Go to Content](#content)

## Git Configuration

### Local vs Global Config

#### Local

- Used when working on shared or temporary machines

  ```sh
  git config --local user.name "Your Name"
  git config --local user.email "your@email.com"
  ```

#### Global

- Used on personal machine

  ```sh
  git config --global user.name "Your Name"
  git config --global user.email "your@email.com"
  ```

- Check config:

  ```sh
  git config --list
  git config --global --list
  git config --local --list
  ```

Notes:

- Use GitHub username and email
- Check Windows credential manager if needed

---
[⬆️ Go to Content](#content)

## Git Workflow

- Modify files
- Stage changes
- Commit changes
- Push to remote repository

- Full workflow commands:

  ```sh
  git status
  git add .
  git commit -m "your message"
  git push origin main
  ```

---
[⬆️ Go to Content](#content)

### Staging vs Commit

#### Staging

- Preparing files for commit

  ```sh
  git add file.txt
  git add .
  ```

#### Commit

- Saving snapshot of changes

  ```sh
  git commit -m "your message"
  ```

---
[⬆️ Go to Content](#content)

### Commit Structure

- Each commit contains:

  - Unique ID
  - Message
  - Timestamp
  - Changes

- View commit details:

  ```sh
  git show
  ```

---
[⬆️ Go to Content](#content)

## Git History

### Git Log

- Shows commit history
- Can become long and complex

  ```sh
  git log
  ```

- Cleaner view:

  ```sh
  git log --oneline --graph --all
  ```

---
[⬆️ Go to Content](#content)

### Useful Git History Commands

- View logs
- Filter by time
- View specific commit details
- Compare commits (diff)

  ```sh
  git log --since="2 days ago"
  git log --author="name"
  git show <commit-id>
  ```

---
[⬆️ Go to Content](#content)

### Diff

- Shows differences between versions
- Helps track changes

  ```sh
  git diff
  git diff <commit-id>
  git diff file.txt
  ```

---
[⬆️ Go to Content](#content)

### Revert

- Used to undo changes safely

  ```sh
  git revert <commit-id>
  ```

---
[⬆️ Go to Content](#content)

### Push

- Sends local commits to remote repository

  ```sh
  git push origin main
  ```

- First time push (set upstream):

  ```sh
  git push -u origin main
  ```

---
[⬆️ Go to Content](#content)

## Branching

## What is a Branch?

- A branch is an independent version of a repository
- Used for parallel development

- Check current branch:

  ```sh
  git branch
  ```

- See all branches (including remote):

  ```sh
  git branch -a
  ```

---
[⬆️ Go to Content](#content)

### Branch Characteristics

- Files may differ between branches
- Some files may not exist in all branches
- Enables multiple workflows

- Switch between branches:

  ```sh
  git checkout <branch-name>
  ```

- Modern way:

  ```sh
  git switch <branch-name>
  ```

---
[⬆️ Go to Content](#content)

### Branch Operations

- Create branch
- Merge branch
- Delete branch
- Remote branch management

- Create branch:

  ```sh
  git branch new-feature
  ```

- Create + switch:

  ```sh
  git checkout -b new-feature
  ```

- Modern:

  ```sh
  git switch -c new-feature
  ```

- Delete branch:

  ```sh
  git branch -d new-feature
  ```

- Force delete:

  ```sh
  git branch -D new-feature
  ```

- Push branch to remote:

  ```sh
  git push origin new-feature
  ```

- Delete remote branch:

  ```sh
  git push origin --delete new-feature
  ```

---
[⬆️ Go to Content](#content)

### Branch Conflicts

- Occur when multiple changes affect same file
- Must be resolved manually

- After conflict:

  ```sh
  git status
  ```

- Mark resolved:

  ```sh
  git add .
  git commit
  ```

---
[⬆️ Go to Content](#content)

## Fetch, Merge, Pull

- Fetch → Get updates from remote
- Merge → Combine changes
- Pull → Fetch + Merge (automatic)

  ```sh
  git fetch
  git merge origin/main
  git pull
  ```

- Pull specific branch:

  ```sh
  git pull origin main
  ```

---
[⬆️ Go to Content](#content)

## Push / Pull Workflow

- Pull latest changes
- Make changes
- Commit
- Push updates

  ```sh
  git pull
  git add .
  git commit -m "your message"
  git push
  ```

---
[⬆️ Go to Content](#content)

## Stash

- Temporarily saves changes without committing
- Useful when switching tasks

  ```sh
  git stash
  ```

- View stashes:

  ```sh
  git stash list
  ```

- Apply stash:

  ```sh
  git stash apply
  ```

- Apply + remove:

  ```sh
  git stash pop
  ```

- Drop stash:

  ```sh
  git stash drop
  ```

---
[⬆️ Go to Content](#content)

## Merge Strategies

- Different ways to combine branches
- Can preserve or simplify history

- Default merge:

  ```sh
  git merge feature-branch
  ```

- No fast-forward (keep history):

  ```sh
  git merge --no-ff feature-branch
  ```

- Abort merge:

  ```sh
  git merge --abort
  ```

---
[⬆️ Go to Content](#content)

## Git Rebase

- Rewrites commit history
- Used for cleaner linear history
- Can squash commits

  ```sh
  git rebase main
  ```

- Interactive rebase:

  ```sh
  git rebase -i HEAD~3
  ```

- Abort rebase:

  ```sh
  git rebase --abort
  ```

- Continue after conflict:

  ```sh
  git rebase --continue
  ```

---
[⬆️ Go to Content](#content)

## Merge vs Rebase vs Squash

- Merge → Keeps history
- Rebase → Linear history
- Squash → Combines commits

- Squash during merge:

  ```sh
  git merge --squash feature-branch
  ```

- Squash via rebase:

  ```sh
  git rebase -i HEAD~3
  ```

---
[⬆️ Go to Content](#content)

## Advanced Git Tools

- Cherry-pick → Apply specific commits
- Amend → Modify last commit
- Filter-repo → Clean or rewrite history

  ```sh
  git cherry-pick <commit-id>
  ```

  ```sh
  git commit --amend
  ```

- Change last commit message:

  ```sh
  git commit --amend -m "new message"
  ```

- (Advanced) rewrite history:

  ```sh
  git filter-repo
  ```

---
[⬆️ Go to Content](#content)

## GitHub Features

- Repository hosting
- Forking projects
- Issues tracking
- Pull requests
- Project management tools
- README documentation
- CI/CD integration

- Add remote:

  ```sh
  git remote add origin <repo-url>
  ```

- View remotes:

  ```sh
  git remote -v
  ```

- Fork workflow (after cloning fork):

  ```sh
  git remote add upstream <original-repo-url>
  git fetch upstream
  git merge upstream/main
  ```

---
[⬆️ Go to Content](#content)

## Bonus Topics

- [Conventional commits](https://www.conventionalcommits.org)
- [GUI tools for Git](https://git-scm.com/tools/guis)

- Example conventional commit:

  ```sh
  git commit -m "feat: add login system"
  git commit -m "fix: resolve bug in auth"
  ```

---
[⬆️ Go to Content](#content)
