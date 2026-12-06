import os
import sys
import requests
import subprocess

# ==========================================
# CONFIGURATION 
# ==========================================
PROVIDER = sys.argv[1].upper()   
REPO_NAME = sys.argv[2]          
INFRA_TOOL = sys.argv[3]         

# GitHub Config
GH_TOKEN = os.environ.get('GITHUB_TOKEN')
GH_USER = os.environ.get('GITHUB_USERNAME')

# GitLab Config
GL_TOKEN = os.environ.get('GITLAB_TOKEN')
GL_GROUP = os.environ.get('GITLAB_GROUP')

# Bitbucket Config
BB_TOKEN = os.environ.get('BITBUCKET_TOKEN')
BB_WORKSPACE = os.environ.get('BITBUCKET_WORKSPACE')


def create_github_repo():
    print(f"Creating GitHub repo: {REPO_NAME}...")
    url = "https://api.github.com/user/repos"
    headers = {"Authorization": f"token {GH_TOKEN}", "Accept": "application/vnd.github.v3+json"}
    payload = {"name": REPO_NAME, "private": True, "auto_init": False}
    
    response = requests.post(url, headers=headers, json=payload)
    if response.status_code == 201:
        print("✅ GitHub Repo created successfully!")
        return response.json()['html_url'], f"https://oauth2:{GH_TOKEN}@github.com/{GH_USER}/{REPO_NAME}.git"
    elif response.status_code == 422:
        print("Repo already exists. Proceeding...")
        return f"https://github.com/{GH_USER}/{REPO_NAME}", f"https://oauth2:{GH_TOKEN}@github.com/{GH_USER}/{REPO_NAME}.git"
    else:
        print(f"❌ Error: {response.text}")
        sys.exit(1)

def create_gitlab_repo():
    print(f"Creating GitLab repo: {REPO_NAME}...")
    url = "https://gitlab.com/api/v4/projects"
    headers = {"PRIVATE-TOKEN": GL_TOKEN}
    payload = {"name": REPO_NAME, "visibility": "private"}
    
    response = requests.post(url, headers=headers, data=payload)
    if response.status_code == 201:
        print("✅ GitLab Repo created successfully!")
        return response.json()['web_url'], f"https://oauth2:{GL_TOKEN}@gitlab.com/{GL_GROUP}/{REPO_NAME}.git"
    elif response.status_code == 400 and "has already been taken" in response.text:
        print("Repo already exists. Proceeding...")
        return f"https://gitlab.com/{GL_GROUP}/{REPO_NAME}", f"https://oauth2:{GL_TOKEN}@gitlab.com/{GL_GROUP}/{REPO_NAME}.git"
    else:
        print(f"❌ Error: {response.text}")
        sys.exit(1)

def create_bitbucket_repo():
    print(f"Creating Bitbucket repo: {REPO_NAME}...")
    url = f"https://api.bitbucket.org/2.0/repositories/{BB_WORKSPACE}/{REPO_NAME}"
    headers = {"Authorization": f"Bearer {BB_TOKEN}"}
    payload = {"is_private": True, "scm": "git"}
    
    response = requests.put(url, headers=headers, json=payload)
    if response.status_code in [200, 201]:
        print("✅ Bitbucket Repo created successfully!")
        return response.json()['links']['html']['href'], f"https://x-token-auth:{BB_TOKEN}@bitbucket.org/{BB_WORKSPACE}/{REPO_NAME}.git"
    else:
        print(f"❌ Error: {response.text}")
        sys.exit(1)

def create_folder_structure(base_dir):
    print(f"Creating complete empty folder structure for {INFRA_TOOL}...")
    os.makedirs(base_dir, exist_ok=True)

    folders = []
    files = []

    if INFRA_TOOL == "TERRAFORM":
        # ==========================================
        # TERRAFORM: Complete Production-Ready Structure
        # ==========================================
        folders = [
            "modules",
            "modules/vpc",
            "modules/eks",
            "modules/rds",
            "modules/iam",
            "environments",
            "environments/dev",
            "environments/qa",
            "environments/uat",
            "environments/prod",
            "backend"
        ]
        files = [
            # Root Level
            "main.tf",
            "variables.tf",
            "outputs.tf",
            "versions.tf",
            "terraform.tfvars",
            "README.md",
            ".gitignore",
            
            # Backend Configs
            "backend/dev.hcl",
            "backend/qa.hcl",
            "backend/uat.hcl",
            "backend/prod.hcl",
            
            # Modules (Empty files inside module folders)
            "modules/vpc/main.tf",
            "modules/vpc/variables.tf",
            "modules/vpc/outputs.tf",
            "modules/eks/main.tf",
            "modules/eks/variables.tf",
            "modules/eks/outputs.tf",
            "modules/rds/main.tf",
            "modules/rds/variables.tf",
            "modules/rds/outputs.tf",
            "modules/iam/main.tf",
            "modules/iam/variables.tf",
            "modules/iam/outputs.tf",
            
            # Environments
            "environments/dev/main.tf",
            "environments/dev/variables.tf",
            "environments/dev/terraform.tfvars",
            "environments/qa/main.tf",
            "environments/qa/variables.tf",
            "environments/qa/terraform.tfvars",
            "environments/uat/main.tf",
            "environments/uat/variables.tf",
            "environments/uat/terraform.tfvars",
            "environments/prod/main.tf",
            "environments/prod/variables.tf",
            "environments/prod/terraform.tfvars"
        ]

    elif INFRA_TOOL == "ANSIBLE":
        # ==========================================
        # ANSIBLE: Complete Production-Ready Structure
        # ==========================================
        folders = [
            "roles",
            "roles/common",
            "roles/common/tasks",
            "roles/common/handlers",
            "roles/common/templates",
            "roles/common/vars",
            "roles/common/defaults",
            "roles/common/meta",
            "roles/common/files",
            "roles/webserver",
            "roles/webserver/tasks",
            "roles/webserver/handlers",
            "roles/webserver/templates",
            "roles/webserver/vars",
            "roles/webserver/defaults",
            "roles/webserver/meta",
            "roles/webserver/files",
            "roles/database",
            "roles/database/tasks",
            "roles/database/handlers",
            "roles/database/templates",
            "roles/database/vars",
            "roles/database/defaults",
            "roles/database/meta",
            "roles/database/files",
            "inventories",
            "inventories/dev",
            "inventories/qa",
            "inventories/uat",
            "inventories/prod",
            "inventories/dev/group_vars",
            "inventories/dev/host_vars",
            "inventories/prod/group_vars",
            "inventories/prod/host_vars",
            "playbooks",
            "group_vars",
            "host_vars"
        ]
        files = [
            # Root Level
            "ansible.cfg",
            "requirements.yml",
            "README.md",
            ".gitignore",
            "site.yml",  # Master playbook
            
            # Inventories
            "inventories/dev/hosts",
            "inventories/qa/hosts",
            "inventories/uat/hosts",
            "inventories/prod/hosts",
            "inventories/dev/group_vars/all.yml",
            "inventories/prod/group_vars/all.yml",
            
            # Group/Host Vars
            "group_vars/all.yml",
            "group_vars/webservers.yml",
            "group_vars/dbservers.yml",
            "host_vars/example-host.yml",
            
            # Common Role
            "roles/common/tasks/main.yml",
            "roles/common/handlers/main.yml",
            "roles/common/vars/main.yml",
            "roles/common/defaults/main.yml",
            "roles/common/meta/main.yml",
            
            # Webserver Role
            "roles/webserver/tasks/main.yml",
            "roles/webserver/handlers/main.yml",
            "roles/webserver/vars/main.yml",
            "roles/webserver/defaults/main.yml",
            "roles/webserver/meta/main.yml",
            
            # Database Role
            "roles/database/tasks/main.yml",
            "roles/database/handlers/main.yml",
            "roles/database/vars/main.yml",
            "roles/database/defaults/main.yml",
            "roles/database/meta/main.yml",
            
            # Playbooks
            "playbooks/deploy-webserver.yml",
            "playbooks/deploy-database.yml",
            "playbooks/rollback.yml"
        ]

    # Folders create
    for folder in folders:
        os.makedirs(os.path.join(base_dir, folder), exist_ok=True)

    # Empty Files create
    for file in files:
        file_path = os.path.join(base_dir, file)
        
        if os.path.dirname(file_path):
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
        open(file_path, 'w').close()


def push_to_repo(auth_url, local_dir, repo_name):
    print("Pushing structure to repository...")
    subprocess.run(["git", "clone", auth_url], check=True)
    subprocess.run(f"cp -r {local_dir}/* {repo_name}/", shell=True, check=True)
    
    os.chdir(repo_name)
    subprocess.run(["git", "config", "user.email", "platform@automation.com"], check=True)
    subprocess.run(["git", "config", "user.name", "Platform Bot"], check=True)
    subprocess.run(["git", "checkout", "-b", "main"], check=False) 
    subprocess.run(["git", "add", "."], check=True)
    subprocess.run(["git", "commit", "-m", f"Initial {INFRA_TOOL} folder structure"], check=True)
    subprocess.run(["git", "push", "-u", "origin", "main", "--force"], check=True)
    
    os.chdir("..")
    subprocess.run(["rm", "-rf", repo_name, local_dir], check=True)
    print("✅ Structure pushed successfully!")

def main():
    if PROVIDER == "GITHUB":
        web_url, auth_url = create_github_repo()
    elif PROVIDER == "GITLAB":
        web_url, auth_url = create_gitlab_repo()
    elif PROVIDER == "BITBUCKET":
        web_url, auth_url = create_bitbucket_repo()
    else:
        print(f"❌ Unsupported provider: {PROVIDER}")
        sys.exit(1)

    base_dir = f"temp_{REPO_NAME}"
    create_folder_structure(base_dir)
    push_to_repo(auth_url, base_dir, REPO_NAME)

    print("\n" + "="*50)
    print(f"🚀 SUCCESS! Repository URL: {web_url}")
    print("="*50 + "\n")

if __name__ == "__main__":
    main()