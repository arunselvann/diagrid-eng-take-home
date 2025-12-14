'''Git operations tools to help coding agent with file oprations'''
from dapr_agents import tool
from git import Repo, InvalidGitRepositoryError

def _get_repo(path="."):
    """Helper function to initialize the GitPython Repo object."""
    try:
        # Assumes the script is running inside the git repository
        repo = Repo(path, search_parent_directories=True)
        return repo
    except InvalidGitRepositoryError:
        return None

@tool
def get_git_status() -> str:
    """
    Retrieves the current status of the Git repository, including modified,
    untracked, and staged files.

    Returns:
        A formatted string summary of the git status.
    """
    repo = _get_repo()
    if repo is None:
        return "Error: Not a valid Git repository."

    # Capture the output of `git status` command
    status_output = repo.git.status()
    return status_output
