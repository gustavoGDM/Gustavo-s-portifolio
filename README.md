# Gustavo Dias Miguel · Professional portfolio

The public site runs at <https://gustavogdm.github.io/Gustavo-s-portifolio/>. The V2 review branch is `feat/professional-portfolio-v2`. The production baseline for this review is `296aa30ec3dc44aaee12a73c6cec940a4ff53abe`. GitHub Actions reported success and the production home page returned HTTP 200 at the start of the review.

## Local build and preview

Use Git and Python 3.9 or later. Run these commands from the root of the independent `professional-portfolio` checkout. On Linux or macOS, use `python3` if necessary.

```sh
python scripts/portfolio.py build
python scripts/portfolio.py preview --port 8194
```

Open <http://127.0.0.1:8194/Gustavo-s-portifolio/>. Stop the server with Ctrl+C. To review offline, open `dist/Gustavo-s-portifolio/index.html`. Rebuild after editing source. No package installation, backend or network request is needed to build. The build renders the datasets to HTML and checks local references, section targets, contact links and the PDF header. JavaScript adds filters. All records remain available without it.

## Content maintenance

- **Projects.** Edit `data/projects.json`. Each record needs a unique stable `id`, title, category, period, broad location, role, scope, discipline tags and a Boolean `featured`. Use an existing category for consistent grouping. Categories and discipline filters are derived from the data. Links to a specific record use `#project-<id>`. Keep assigned responsibilities distinct from work performed by the wider team.
- **Publications.** Edit `data/publications.json`. Verify the DOI, journal, title, publication date and ordered authors against the publisher and Crossref. For abbreviated names, check the author's ORCID (0000-0001-6028-9115), affiliation or published byline. Use the displayed year and a numeric date array for sorting. Include the article type, topic and an original short summary grounded in the abstract. The renderer links each DOI to the publisher and highlights Gustavo's name. Publish bibliographic records only.
- **Technology.** Edit `data/technology.json`. Each initiative has a name, subtitle, application, description, tags and optional URL. Describe which work exists and which is in development. Set the URL to null until an official HTTPS site is confirmed. Obtain authorization for any future product logos.
- **Portfolio PDF.** Replace `site/assets/project-experience.pdf` only with a reviewed public version. Inspect every page, metadata, annotations and attachments. Keep client names, facility names, identifying drawings and proprietary figures out of the public file. Keep the same filename for old direct links. The V2 review preserves the V1 file byte for byte.
- **Layout and sharing.** Edit the section copy, navigation, structured data and metadata in `site/index.html`. Keep the section placeholders used by `scripts/render.py`. Edit `site/style.css` for presentation and `site/filter.js` for client-side filtering. The favicon and 1200 × 630 sharing image are in `site/assets`. Use relative internal asset URLs and absolute public URLs for canonical and sharing metadata. Register any new deployable asset in the `FILES` allowlist in `scripts/portfolio.py`.
- **Review checks.** Build and preview at 375, 768, 1024, 1440 and 1920 px. Exercise combined filters, zero results, reset, project links from the expertise section, all disclosure rows, keyboard navigation and the PDF download. Verify DOI destinations, email, LinkedIn, no horizontal overflow and a clean browser console. Inspect the complete diff and staged file list before approving publication. Keep internal source documents out of Git.

## Deploy an approved release

1. Check `git status --short --branch`, `git remote get-url origin` and `git diff main...HEAD`. The remote for the current site is `https://github.com/gustavoGDM/Gustavo-s-portifolio.git`. Obtain explicit approval for the final reviewed commit before a public push or merge.
2. From a clean checkout, update the local production branch with `git switch main` and `git pull --ff-only origin main`. Use `git merge --ff-only feat/professional-portfolio-v2` for the approved review. If production has advanced, reconcile and retest the combined changes on the development branch first.
3. Run `python scripts/portfolio.py build`, then `git push origin main`. Repository **Settings → Pages → Source** must be **GitHub Actions**. The workflow in `.github/workflows/pages.yml` builds on Ubuntu, uploads only `dist/Gustavo-s-portifolio` and deploys the artifact to the `github-pages` environment.
4. Inspect both jobs under **Actions → Deploy portfolio**. Open the production home page, a project link and the direct PDF. Test sharing metadata, mobile navigation and filters on the deployed build. If configuration failed before Pages was enabled, correct the source setting and rerun the workflow on main.
5. For an ordinary release rollback, revert the release commits on main in reverse chronological order, build and preview the restored site, then push the reviewed revert. Preserve public history.

## Proposed migration to /portfolio/

Migration is a separate decision requiring Gustavo's explicit approval. On 1 December 2026, public and owner-authenticated lookups of `gustavoGDM/portfolio` returned 404. The name appeared available at inspection time. Recheck immediately before creating the new repository.

1. Record the current working release SHA, Pages source, deployment URL and asset list. After approval, create a separate repository named `portfolio` under `gustavoGDM`. Keep the current repository and its Pages settings in place.
2. Prepare the new repository from the approved public source. Set `BASE` in `scripts/portfolio.py` to `/portfolio/`, change the Actions upload directory to `dist/portfolio`, and update this guide. Validate the new canonical URL, structured-data URL and absolute Open Graph URLs in the new copy. Use the new canonical on the new deployment only. Relative CSS, JS, images, fragments and download links resolve under either project prefix.
3. Deploy and verify the new site first. Test the home page, known fragment IDs, every local asset and the direct PDF. Compare the PDF digest. Test both desktop and mobile. Check that canonical and sharing URLs resolve under the new prefix before changing any existing entry point.
4. Once the new site passes, deploy a lightweight landing page in the existing repository at its original URL. Use a fixed destination and `location.replace` to preserve the query and fragment, plus a normal visible link and a no-script fallback. Retain all previously served assets, including the actual PDF at `assets/project-experience.pdf`, terrain image and stylesheet, at the old paths. Serve the proper bytes and MIME types for direct links. Set the landing page canonical to the new home.
5. Verify both addresses, a legacy project/contact fragment, the old direct PDF, and old image and stylesheet URLs. Only then update recruiter materials and LinkedIn. GitHub repository rename redirects exclude project-site URLs. [GitHub documentation](https://docs.github.com/en/repositories/creating-and-managing-repositories/renaming-a-repository)
6. **Rollback.** If the new site fails before cutover, keep serving the current site. If it fails after cutover, revert the redirect release in the original repository and redeploy the recorded working site there first. Confirm its home, fragments and PDF. Then repair the new repository or temporarily point its landing page back to the restored site. Verify both destinations to prevent a redirect loop.