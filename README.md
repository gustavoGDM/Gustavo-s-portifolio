# Professional portfolio

An independent static website for Gustavo Dias Miguel. The production address is <https://gustavogdm.github.io/Gustavo-s-portifolio/>.

## Build and preview

Use Python 3.9 or newer and Git. Run commands from this repository's root. On systems where Python is called `python3`, substitute that command for `python`. There are no package dependencies.

```sh
python scripts/portfolio.py build
python scripts/portfolio.py preview
```

Open <http://127.0.0.1:8176/Gustavo-s-portifolio/>. Stop the preview with Ctrl+C. Use `--port 8177` if the default port is occupied. To review offline, open `dist/Gustavo-s-portifolio/index.html`. The preview builds first, so rerun it after editing source files.

## First deployment

1. Keep client and facility names out of public files, PDF text, metadata and commit history. Use broad Brazilian regions. Review the complete website and PDF locally. The public Git repository will expose all tracked files and commit history. Obtain Gustavo's explicit approval for the release, including the contact information, project descriptions and PDF, before pushing.
2. Confirm the GitHub account is `gustavogdm`. Use the existing public repository `gustavoGDM/Gustavo-s-portifolio`. Use the repository's **Settings → Pages → Build and deployment → Source → GitHub Actions**. If Pages settings require a first commit, enable Actions immediately after the approved first push, then rerun the workflow.
3. Check the local destination and stage the release from this project's own directory.

   ```sh
   git rev-parse --show-toplevel
   git remote get-url origin
   git status --short
   git add .github/workflows/pages.yml .gitignore README.md scripts/portfolio.py site/
   git diff --cached --stat
   ```

   The root should end in `professional-portfolio` and origin should be `https://github.com/gustavogdm/Gustavo-s-portifolio.git`. Review `git diff --cached` and open the staged PDF's source copy for inspection. Commit any staged changes with `git commit -m "Prepare portfolio release"`. If the local release is already committed, inspect `git log --oneline` and `git ls-tree -r --name-only HEAD`.

4. After explicit approval, run `git push -u origin main`. Authenticate with an account authorized to push workflow files. If Git reports an existing remote history, inspect it before proceeding.
5. Under **Actions → Deploy portfolio**, check both the build and deploy jobs. The build validates links and copies the four release files. The upload step uses the contents of `dist/Gustavo-s-portifolio/` so that GitHub supplies the project prefix exactly once. Deployment uses the built-in GitHub token and the `github-pages` environment.
6. Open the deployment URL and hard-refresh. Test the navigation, each expandable project, PDF download, email destination and LinkedIn URL. Repeat at a narrow viewport. A mail link opens the visitor's configured email client.

## Maintain the site

- Edit the biography, projects, contact links and accessibility text in `site/index.html`. Use `site/style.css` for layout and colors.
- Replace `site/assets/project-experience.pdf` with an approved, client-anonymized PDF using the same filename. The terrain image in `site/assets/relief.webp` is an illustration. It does not depict a client site.
- Use relative paths such as `./assets/filename` and fragment links such as `#work`. Add new release files to `FILES` in `scripts/portfolio.py`. Update required links there when contact details change. If the repo name changes, update the script's base, canonical URL, remote and this guide.
- Run the build and preview, inspect changes, and obtain approval for professional information or PDFs before each public push. Push approved commits to `main` to deploy. The generated `dist/` directory is ignored.
- For a failed deployment, inspect the first failing step in Actions. A configure-pages error usually warrants checking the Pages source and repository permissions. For a missing asset, check path case, the build file list and the upload directory. If the build reports an unexpected output file, inspect and move that file out of the generated directory, then rebuild.
- To redeploy the current approved revision, choose **Actions → Deploy portfolio → Run workflow** on `main`. To roll back a change, use `git revert <commit>`, rebuild and preview, then push the reviewed revert. Reverting updates the published site while retaining the previous commit in public history.

[GitHub's custom Pages workflow documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)
