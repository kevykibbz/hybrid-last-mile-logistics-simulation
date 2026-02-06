# GitHub Upload Guide

Follow these steps to upload this project to GitHub.

## Prerequisites

1. **Git installed** on your machine
   - Windows: Download from https://git-scm.com/
   - Verify: `git --version`

2. **GitHub account** created
   - Sign up at https://github.com/

3. **Git configured** with your details:
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "your.email@example.com"
   ```

---

## Step-by-Step Upload Process

### Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `hybrid-logistics-simulation` (or your choice)
3. Description: "Hybrid DES+ABM simulation for urban last-mile logistics"
4. Choose **Public** or **Private**
5. **DO NOT** initialize with README, .gitignore, or license (we already have these)
6. Click **Create repository**

### Step 2: Initialize Local Repository

Open PowerShell in your project directory and run:

```powershell
cd "C:\Users\user\OneDrive\Documents\kevin\clients\Anandhu\task 1"
git init
```

### Step 3: Add Files to Git

```powershell
# Add all files (respects .gitignore)
git add .

# Check what will be committed
git status
```

**Expected files to be added:**
- ✅ All `.py` files in `src/`
- ✅ All `.md` documentation files
- ✅ `requirements.txt`
- ✅ `.gitignore`, `LICENSE`, `CONTRIBUTING.md`, `CHANGELOG.md`
- ✅ `.github/` templates and workflows
- ✅ Example outputs in `outputs/` (optional)

**Files excluded (as per .gitignore):**
- ❌ `*.pdf`, `*.docx` (personal documents)
- ❌ `__pycache__/` folders
- ❌ `.vscode/` settings
- ❌ `*.code-workspace` files

### Step 4: Make Initial Commit

```powershell
git commit -m "Initial commit: Hybrid logistics simulation v1.0.0"
```

### Step 5: Link to GitHub Repository

Replace `yourusername` with your actual GitHub username:

```powershell
git remote add origin https://github.com/yourusername/hybrid-logistics-simulation.git
```

### Step 6: Push to GitHub

```powershell
# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

**If prompted for credentials:**
- Use your GitHub username
- For password, use a **Personal Access Token** (PAT), not your account password
  - Generate PAT at: https://github.com/settings/tokens
  - Select scopes: `repo` (full control)

---

## Verify Upload

1. Go to your GitHub repository URL: `https://github.com/yourusername/hybrid-logistics-simulation`
2. Check that all files are visible
3. Verify README displays correctly with badges
4. Check that outputs are there (if you included them)

---

## Alternative: GitHub Desktop (GUI Method)

If you prefer a graphical interface:

1. Download **GitHub Desktop**: https://desktop.github.com/
2. Install and sign in with your GitHub account
3. Click **Add** → **Add Existing Repository**
4. Browse to: `C:\Users\user\OneDrive\Documents\kevin\clients\Anandhu\task 1`
5. Click **Publish repository**
6. Choose public/private and publish

---

## Post-Upload Checklist

After uploading to GitHub:

- [ ] Repository is accessible at the URL
- [ ] README displays correctly
- [ ] All source files are present
- [ ] License file is visible
- [ ] No sensitive files uploaded (check for PDFs, personal docs)
- [ ] Example outputs are included (optional)
- [ ] GitHub Actions workflow may run (check Actions tab)

---

## Update Repository URL in README

After creating the repository, update the badge URL in README.md:

Replace:
```markdown
[![Tests](https://github.com/yourusername/hybrid-logistics-simulation/workflows/...
```

With:
```markdown
[![Tests](https://github.com/ACTUAL-USERNAME/ACTUAL-REPO-NAME/workflows/...
```

---

## Optional: Add Topics to Repository

On GitHub repository page:
1. Click ⚙️ Settings icon next to "About"
2. Add topics: `simulation`, `python`, `logistics`, `agent-based-modeling`, `discrete-event-simulation`, `simpy`, `academic-project`
3. Save changes

---

## Future Updates

When you make changes:

```powershell
# Check status
git status

# Add changed files
git add .

# Commit with message
git commit -m "Description of changes"

# Push to GitHub
git push
```

---

## Exclude Outputs (Optional)

If you want to exclude output files from Git (to keep repo smaller):

1. Edit `.gitignore`, uncomment these lines:
   ```
   outputs/*.png
   outputs/*.csv
   ```

2. Remove tracked outputs:
   ```powershell
   git rm --cached outputs/*.png outputs/*.csv
   git commit -m "Remove output files from tracking"
   git push
   ```

---

## Common Issues

### Issue: "Permission denied"
**Solution**: Generate and use Personal Access Token (PAT) instead of password

### Issue: "Repository already exists"
**Solution**: You already created it. Just add remote and push:
```powershell
git remote add origin https://github.com/yourusername/repo-name.git
git push -u origin main
```

### Issue: "Updates were rejected"
**Solution**: Pull first, then push:
```powershell
git pull origin main --rebase
git push
```

### Issue: "Large files warning"
**Solution**: PDFs/images are already in `.gitignore`. If still appearing:
```powershell
git rm --cached filename.pdf
git commit -m "Remove large file"
```

---

## Clone Command (For Others)

After uploading, others can clone your repository:

```bash
git clone https://github.com/yourusername/hybrid-logistics-simulation.git
cd hybrid-logistics-simulation
pip install -r requirements.txt
python run_simulation.py
```

---

## Need Help?

- Git documentation: https://git-scm.com/doc
- GitHub guides: https://guides.github.com/
- Issue tracker: Open an issue in your repository

---

**Ready to upload!** Your project is now properly structured for GitHub. 🚀
