# github_utils.py

import os
import shutil
from git import Repo
from github import Github
import stat
import time

# This is a new helper function to handle the Windows error
def on_rm_error(func, path, exc_info):
    """
    Error handler for shutil.rmtree.
    If the error is due to an access error (read only file)
    it attempts to add write permission and then retries.
    If the error is for another reason it re-raises the error.
    """
    os.chmod(path, stat.S_IWRITE)
    func(path)

def clone_repo(repo_url, local_path):
    """Clones a GitHub repository to a local path."""
    if os.path.exists(local_path):
        print("Removing existing repository...")
        shutil.rmtree(local_path, onerror=on_rm_error)
        time.sleep(1)
    print(f"Cloning {repo_url} to {local_path}...")
    Repo.clone_from(repo_url, local_path)
    return Repo(local_path)

def create_and_checkout_branch(repo, branch_name):
    """Creates a new branch and checks it out."""
    print(f"Creating and checking out new branch: {branch_name}")
    new_branch = repo.create_head(branch_name)
    new_branch.checkout()

def add_docstring_to_function(file_path, function_name, docstring):
    """Inserts a docstring into a function in a given file."""
    with open(file_path, 'r+') as f:
        lines = f.readlines()
        
        func_def_index = -1
        for i, line in enumerate(lines):
            if line.strip().startswith(f"def {function_name}("):
                func_def_index = i
                break
        
        if func_def_index != -1:
            indentation = len(lines[func_def_index]) - len(lines[func_def_index].lstrip())
            docstring_lines = docstring.strip().split('\n')
            
            indented_docstring = " " * (indentation + 4) + f'"""{docstring_lines[0]}\n'
            for ds_line in docstring_lines[1:]:
                 indented_docstring += " " * (indentation + 4) + f'{ds_line}\n'
            indented_docstring += " " * (indentation + 4) + '"""\n'
            
            lines.insert(func_def_index + 1, indented_docstring)
            f.seek(0)
            f.writelines(lines)
            print(f"✅ Successfully added docstring to {function_name} in {file_path}")

def commit_and_push_changes(repo, branch_name, commit_message):
    """Commits changes and pushes the branch to origin."""
    print("Committing changes...")
    repo.git.add(A=True)
    repo.index.commit(commit_message)
    print(f"Pushing branch {branch_name} to origin...")
    origin = repo.remote(name='origin')
    origin.push(branch_name)

def create_pull_request(github_token, repo_name, branch_name, title, body):
    """Creates a pull request on GitHub."""
    print("Creating pull request...")
    g = Github(github_token)
    repo = g.get_repo(repo_name)

    # --- THIS IS THE CORRECTION ---
    # Automatically get the default branch name (e.g., 'main' or 'master')
    default_branch = repo.default_branch
    print(f"Found default branch: '{default_branch}'")
    
    pr = repo.create_pull(
        title=title,
        body=body,
        head=branch_name,
        base=default_branch  # Use the detected branch name
    )
    print(f"🎉 Pull Request created: {pr.html_url}")
    return pr.html_url

