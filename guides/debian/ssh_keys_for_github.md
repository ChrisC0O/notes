# SSH keys for GitHub

Dec 16, 2026 · @Chris

## Why SSH instead of HTTPS

An SSH key lets you `git pull` and `git push` without typing anything. GitHub stopped accepting account passwords over HTTPS in 2021, so the alternative is a personal access token you paste or cache — which expires and has to be rotated.

An SSH key pair is two files. The private key stays on your machine and is never shared; the public key goes to GitHub. GitHub checks that you hold the matching private key, and the push or pull proceeds.

You create the key once per machine. All your repos then use it.

## 1. Generate the key pair

Run this as your normal user, not as root — the key belongs to your account, not the system.

```bash
ssh-keygen -t ed25519 -C "your-email@example.com"
```

Ed25519 is the current recommended key type: shorter, faster and stronger than the old RSA keys. The comment after `-C` is just a label so you can tell keys apart later on GitHub; your email is the convention.

You get three prompts:

- **File location** — press Enter to accept `~/.ssh/id_ed25519`. Only change this if you already have a key there.
- **Passphrase** — type one. It encrypts the private key, so someone who copies the file still cannot use it. The agent in step 3 means you only type it once per login.
- **Confirm passphrase** — type it again.

That leaves you two files:

| File | What it is | Share it? |
| --- | --- | --- |
| `~/.ssh/id_ed25519` | Private key | Never |
| `~/.ssh/id_ed25519.pub` | Public key | Yes, this is the one GitHub gets |

If you are ever unsure which is which: the public one ends in `.pub`.

## 2. Add the public key to GitHub

Print the public key and copy the whole line:

```bash
cat ~/.ssh/id_ed25519.pub
```

It looks like `ssh-ed25519 AAAAC3Nza...` followed by your comment. Select all of it, including the `ssh-ed25519` prefix and the trailing comment.

Then in your browser:

1. Go to [github.com/settings/keys](https://github.com/settings/keys) — or **your avatar → Settings → SSH and GPG keys**.
2. Click **New SSH key**.
3. **Title**: something that identifies the machine, like `debian-desktop`. This is how you know which key to revoke later.
4. **Key type**: leave it on *Authentication Key*.
5. Paste into **Key**, then click **Add SSH key**.

GitHub may ask you to confirm your password. Note that the key is tied to your GitHub account, not to a single repository — one key covers every repo you have access to.

## 3. Load the key into ssh-agent

The agent holds your decrypted private key in memory so the passphrase is asked once per login, not once per pull.

```bash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
```

On Cinnamon this is mostly already handled: the desktop session starts an agent for you, and GNOME Keyring prompts for the passphrase in a dialog the first time a key is used, then remembers it for the session. The commands above are what you need over SSH or in a bare terminal.

To make the key load automatically on every login without the agent dance, add it to your SSH config instead — see the config section below.

## 4. Test the connection

```bash
ssh -T git@github.com
```

First time, it asks you to verify GitHub’s host fingerprint. Type `yes`. A successful result greets you by username and tells you GitHub does not provide shell access — that message is the success case, not an error.

If you instead get `Permission denied (publickey)`, the key is not reaching GitHub. See troubleshooting at the end.

## 5. Point existing repos at SSH

This is the step people miss. A repo you cloned over HTTPS keeps using HTTPS and will still ask for credentials, even with a working key. Check what a repo is using:

```bash
cd ~/path/to/your/repo
git remote -v
```

If the URL starts with `https://github.com/`, switch it:

```bash
git remote set-url origin git@github.com:USERNAME/REPO.git
```

Substitute your own account and repo name. The two URL forms for the same repository:

| Protocol | URL form |
| --- | --- |
| HTTPS | `https://github.com/USERNAME/REPO.git` |
| SSH | `git@github.com:USERNAME/REPO.git` |

Note the colon after `github.com` in the SSH form, where HTTPS has a slash. Run `git remote -v` again to confirm, then `git pull` should work with no prompt.

## 6. Clone new repos over SSH

On a repository page, click the green **Code** button and pick the **SSH** tab before copying. Then:

```bash
git clone git@github.com:USERNAME/REPO.git
```

Anything cloned this way needs no remote fix later.

## Optional: \~/.ssh/config

A config file saves you from re-running `ssh-add` and makes multiple accounts manageable. Create or edit `~/.ssh/config`:

```
Host github.com
    HostName github.com
    User git
    IdentityFile ~/.ssh/id_ed25519
    AddKeysToAgent yes
```

`AddKeysToAgent yes` loads the key into the agent on first use automatically. Fix the permissions, which SSH is strict about:

```bash
chmod 600 ~/.ssh/config
```

### Two GitHub accounts

If you need a work and a personal account on the same machine, generate a second key under a different filename and give each an alias:

```
Host github-work
    HostName github.com
    User git
    IdentityFile ~/.ssh/id_ed25519_work
```

Then use the alias in place of the hostname in remote URLs: `git@github-work:ORG/REPO.git`. The alias is what selects the key.

## Troubleshooting

| Symptom | Cause | Fix |
| --- | --- | --- |
| `Permission denied (publickey)` | Key not loaded, or not on GitHub | `ssh-add -l` to list loaded keys; re-add with `ssh-add ~/.ssh/id_ed25519` |
| Still asks for username and password | Remote is still HTTPS | `git remote -v`, then `git remote set-url` (step 5) |
| `WARNING: UNPROTECTED PRIVATE KEY FILE` | Private key is world-readable | `chmod 600 ~/.ssh/id_ed25519` and `chmod 700 ~/.ssh` |
| `Could not open a connection to your authentication agent` | No agent running | `eval "$(ssh-agent -s)"` first |
| Works as your user, fails under `sudo` | Root has its own `~/.ssh` | Never run git as root on your own repos |

To see exactly where a handshake fails:

```bash
ssh -vT git@github.com
```

The verbose output shows which key files were offered and whether the server accepted one. If your key never appears in that list, it is not loaded — go back to step 3.

## Sources

- [GitHub Docs — Connecting to GitHub with SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)
- [GitHub Docs — Managing remote repositories](https://docs.github.com/en/get-started/getting-started-with-git/managing-remote-repositories)
