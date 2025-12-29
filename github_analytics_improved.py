"""
GitHub Analytics Module - Improved Version

"""

import requests
import pandas as pd
import matplotlib.pyplot as plt
import time
import warnings


def get_github_commits(owner, repo):
    """
    Get commits from a GitHub repository.
    
    Args:
        owner: GitHub username or organization name
        repo: Repository name
    
    Returns:
        DataFrame with commit data
    """
    # Check inputs
    if not owner or not repo:
        raise ValueError("Owner and repo cannot be empty")
    
    url = f"https://api.github.com/repos/{owner}/{repo}/commits"
    
    try:
        response = requests.get(url, params={"per_page": 100}, timeout=30)
        
        # Handle rate limiting
        if response.status_code == 403:
            print("Rate limit hit, waiting...")
            time.sleep(60)
            response = requests.get(url, params={"per_page": 100}, timeout=30)
        
        # Handle errors
        if response.status_code == 404:
            raise ValueError(f"Repository '{owner}/{repo}' not found")
        elif response.status_code != 200:
            response.raise_for_status()
        
        commits = response.json()
        
        # Extract data
        data = []
        for commit in commits:
            try:
                data.append({
                    "sha": commit.get("sha", ""),
                    "message": commit.get("commit", {}).get("message", ""),
                    "author": commit.get("commit", {}).get("author", {}).get("name", ""),
                    "author_email": commit.get("commit", {}).get("author", {}).get("email", ""),
                    "date": commit.get("commit", {}).get("author", {}).get("date", ""),
                    "committer": commit.get("commit", {}).get("committer", {}).get("name", ""),
                    "committer_email": commit.get("commit", {}).get("committer", {}).get("email", ""),
                    "committer_date": commit.get("commit", {}).get("committer", {}).get("date", ""),
                    "author_login": commit.get("author", {}).get("login", "") if commit.get("author") else "",
                    "committer_login": commit.get("committer", {}).get("login", "") if commit.get("committer") else "",
                })
            except Exception as e:
                warnings.warn(f"Skipping malformed commit: {e}")
                continue
        
        return pd.DataFrame(data)
        
    except requests.exceptions.RequestException as e:
        raise requests.exceptions.RequestException(f"Network error: {e}")


def plot_commits_histogram(commits_df):
    """
    Create a histogram of commits per author.
    
    Args:
        commits_df: DataFrame with commit data
    
    Returns:
        Plot with author counts
    """
    if commits_df.empty:
        raise ValueError("DataFrame cannot be empty")
    
    if 'author' not in commits_df.columns:
        raise ValueError("DataFrame must have 'author' column")
    
    author_counts = commits_df["author"].value_counts()
    
    plt.figure(figsize=(12, 8))
    bars = plt.bar(
        range(len(author_counts)),
        author_counts.values,
        color="skyblue",
        alpha=0.7,
        edgecolor="black",
        linewidth=0.5,
    )
    
    plt.xticks(range(len(author_counts)), author_counts.index, rotation=45, ha="right")
    plt.xlabel("Authors")
    plt.ylabel("Number of Commits")
    plt.title("Commits per Author")
    plt.grid(True, alpha=0.3, axis="y")
    
    # Add value labels
    for i, bar in enumerate(bars):
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2.0,
            height + 0.1,
            f"{int(height)}",
            ha="center",
            va="bottom",
            fontsize=8,
        )
    
    plt.tight_layout()
    plt.show()
    
    return author_counts


def get_most_active_user(commits_df, verbose=True):
    """
    Find the most active user and get their GitHub info.
    
    Args:
        commits_df: DataFrame with commit data
        verbose: Whether to print info
    
    Returns:
        Dictionary with user info or None
    """
    if commits_df.empty:
        raise ValueError("DataFrame cannot be empty")
    
    if 'author' not in commits_df.columns or 'author_login' not in commits_df.columns:
        raise ValueError("DataFrame must have 'author' and 'author_login' columns")
    
    # Find most active user
    author_counts = commits_df["author"].value_counts()
    most_active = author_counts.index[0]
    commit_count = author_counts.iloc[0]
    
    if verbose:
        print(f"Most active: {most_active} with {commit_count} commits")
    
    # Get GitHub username
    user_data = commits_df[commits_df["author"] == most_active].iloc[0]
    github_username = user_data.get("author_login", "")
    
    if not github_username:
        if verbose:
            print("No GitHub username found")
        return None
    
    try:
        # Get user info from GitHub
        user_url = f"https://api.github.com/users/{github_username}"
        response = requests.get(user_url, timeout=30)
        
        if response.status_code == 200:
            user_info = response.json()
            
            if verbose:
                print(f"GitHub: {user_info.get('login', 'N/A')}")
                print(f"Name: {user_info.get('name', 'N/A')}")
                print(f"Repos: {user_info.get('public_repos', 'N/A')}")
                print(f"Followers: {user_info.get('followers', 'N/A')}")
            
            return user_info
        else:
            if verbose:
                print("Could not get user info")
            return None
            
    except requests.exceptions.RequestException as e:
        if verbose:
            print(f"Error: {e}")
        return None


def analyze_repository(owner, repo, plot=True, verbose=True):
    """
    Analyze a GitHub repository.
    
    Args:
        owner: GitHub username or organization
        repo: Repository name
        plot: Whether to create plot
        verbose: Whether to print info
    
    Returns:
        Dictionary with analysis results
    """
    if verbose:
        print(f"Analyzing {owner}/{repo}...")
    
    try:
        # Get commits
        commits_df = get_github_commits(owner, repo)
        
        if commits_df.empty:
            print("No commits found")
            return {
                "commits_df": commits_df,
                "most_active_user": None,
                "total_commits": 0,
                "total_authors": 0,
            }
        
        if verbose:
            print(f"Found {len(commits_df)} commits")
        
        # Create plot
        if plot:
            try:
                plot_commits_histogram(commits_df)
            except Exception as e:
                print(f"Plot failed: {e}")
        
        # Find most active user
        most_active_info = get_most_active_user(commits_df, verbose=verbose)
        
        return {
            "commits_df": commits_df,
            "most_active_user": most_active_info,
            "total_commits": len(commits_df),
            "total_authors": commits_df["author"].nunique(),
        }
        
    except Exception as e:
        print(f"Analysis failed: {e}")
        raise


# Test the module
if __name__ == "__main__":
    try:
        result = analyze_repository("numpy", "numpy")
        print(f"Done: {result['total_commits']} commits, {result['total_authors']} authors")
    except Exception as e:
        print(f"Test failed: {e}")