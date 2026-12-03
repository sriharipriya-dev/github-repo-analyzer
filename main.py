import json
import requests


class Repository:
    def __init__(self, name, stars, language, description):
        self.name = name
        self.stars = stars
        self.language = language or "Not specified"
        self.description = description

    def quality_score(self):
        score = 0
        if self.description:
            score += 40
        if self.language != "Not specified":
            score += 30
        if self.stars > 0:
            score += 30
        return score


def fetch_repos(username):
    url = f"https://api.github.com/users/{username}/repos"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 404:
            print("Error: GitHub username not found!")
            return None
        elif response.status_code != 200:
            print(f"Error: API request failed (Status Code: {response.status_code})")
            return None
        return response.json()
    except requests.exceptions.RequestException as e:
        print("Network error occurred:", e)
        return None


def analyze_repos(repos_data, username):
    repos = []
    for item in repos_data:
        repo = Repository(
            name=item["name"],
            stars=item["stargazers_count"],
            language=item["language"],
            description=item["description"],
        )
        repos.append(repo)

    total_stars = sum(r.stars for r in repos)

    # Count languages using a dictionary
    languages = {}
    for r in repos:
        languages[r.language] = languages.get(r.language, 0) + 1

    # Top 3 repositories by stars
    top_repos = sorted(repos, key=lambda r: r.stars, reverse=True)[:3]

    # Average quality score
    avg_quality = sum(r.quality_score() for r in repos) / len(repos) if repos else 0

    print("\n--- GitHub Profile Report ---")
    print(f"Total Repositories : {len(repos)}")
    print(f"Total Stars        : {total_stars}")
    print(f"Languages Used     : {languages}")
    print(f"Profile Quality    : {avg_quality:.1f} / 100")
    print("\nTop 3 Repositories:")
    for i, r in enumerate(top_repos, 1):
        print(f"  {i}. {r.name} ({r.stars} stars | {r.language})")

    # Save report to a JSON file
    report = {
        "username": username,
        "total_repositories": len(repos),
        "total_stars": total_stars,
        "languages_used": languages,
        "profile_quality_score": round(avg_quality, 1),
        "top_repositories": [
            {"name": r.name, "stars": r.stars, "language": r.language}
            for r in top_repos
        ],
    }

    filename = f"{username}_report.json"
    with open(filename, "w") as f:
        json.dump(report, f, indent=4)
    print(f"\nReport saved to {filename}!")


if __name__ == "__main__":
    username = input("Enter GitHub username: ")
    data = fetch_repos(username)

    if data is not None:
        analyze_repos(data, username)