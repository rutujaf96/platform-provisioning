pipeline {
    agent any

    parameters {
        choice(name: 'GIT_PROVIDER', choices: ['GITHUB', 'GITLAB', 'BITBUCKET'], description: 'Select the Git Provider')
        string(name: 'REPO_NAME', defaultValue: 'my-new-infra-repo', description: 'Enter the repository name')
        choice(name: 'INFRA_TOOL', choices: ['TERRAFORM', 'ANSIBLE'], description: 'Select Infrastructure Tool')
    }

    environment {
        GITHUB_USERNAME   = 'rutujaf96' 
        GITLAB_GROUP      = 'rutujaf96'
        BITBUCKET_WORKSPACE = 'your-bitbucket-workspace'
    }

    stages {
        stage('Provision Repository') {
            steps {
                script {
                    echo "Provisioning ${params.INFRA_TOOL} repo on ${params.GIT_PROVIDER}..."
                    
                    withCredentials([
                        string(credentialsId: 'github-token', variable: 'GITHUB_TOKEN'),
                        string(credentialsId: 'gitlab-token', variable: 'GITLAB_TOKEN'),
                        string(credentialsId: 'bitbucket-token', variable: 'BITBUCKET_TOKEN')
                    ]) {
                        sh """
                            python3 scripts/create_repo.py ${params.GIT_PROVIDER} ${params.REPO_NAME} ${params.INFRA_TOOL}
                        """
                    }
                }
            }
        }
    }
}