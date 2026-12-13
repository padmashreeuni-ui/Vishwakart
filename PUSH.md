# Pushing this to GitHub

The remote is already set to https://github.com/padmashreeuni-ui/Vishwakart.git

## From your computer

```bash
cd vishwakart
git push -u origin main
```

Git will ask for your GitHub username and a Personal Access Token as the password
(GitHub stopped accepting account passwords in 2021). Make a token at
https://github.com/settings/tokens  →  Generate new token (classic)  →  tick `repo`.

If `git` is not installed, use GitHub Desktop: File → Add Local Repository → pick this
folder → Publish repository.

## Turning on GitHub Pages

Repo → Settings → Pages → Source: "Deploy from a branch" → `main` / `/ (root)` → Save.

The site is live at https://padmashreeuni-ui.github.io/Vishwakart/ a minute or so later.
