# Oh My Task

Installation and usage documentation: **https://nanasis.github.io/oh-my-task/**

## Pi

```bash
pi install git:github.com/nanasis/oh-my-task
```

Restart Pi after the first installation. After an update, use `/reload` or restart Pi.

## GitHub Copilot CLI and other coding agents

Install to the shared Agent Skills directory with one command:

```bash
npx --yes github:nanasis/oh-my-task
```

Copilot CLI discovers this default `~/.agents/skills/oh-my-task` installation. Start a new session or run `/skills reload`, then prompt `Use /oh-my-task ...`.

If your agent documents a different skill directory:

```bash
npx --yes github:nanasis/oh-my-task --path /path/to/skills/oh-my-task
```
