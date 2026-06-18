import httpx
from fastapi import HTTPException
from collections import Counter

BASE_URL = "https://api.github.com"


async def get_github_profile(username: str):
    """
    Fetch basic GitHub profile information.
    """

    url = f"{BASE_URL}/users/{username}"

    async with httpx.AsyncClient() as client:
        response = await client.get(url)

    if response.status_code == 404:
        raise HTTPException(
            status_code=404,
            detail="GitHub user not found"
        )

    if response.status_code != 200:
        raise HTTPException(
            status_code=response.status_code,
            detail="Error fetching GitHub profile"
        )

    data = response.json()

    return {
        "username": data["login"],
        "name": data["name"] or "Not Available",
        "followers": data["followers"],
        "following": data["following"],
        "public_repositories": data["public_repos"],
        "profile_url": data["html_url"],
        "bio": data["bio"] or "No bio available",
        "location": data["location"] or "Not Available",
        "company": data["company"] or "Not Available"
    }


async def analyze_repositories(username: str):
    """
    Analyze a user's public repositories.
    """

    url = f"{BASE_URL}/users/{username}/repos"

    async with httpx.AsyncClient() as client:
        response = await client.get(url)

    if response.status_code == 404:
        raise HTTPException(
            status_code=404,
            detail="GitHub user not found"
        )

    if response.status_code != 200:
        raise HTTPException(
            status_code=response.status_code,
            detail="Error fetching repositories"
        )

    repos = response.json()

    total_stars = 0
    languages = []
    most_starred_repo = "No repositories"
    max_stars = -1

    for repo in repos:

        stars = repo["stargazers_count"]
        total_stars += stars

        if stars > max_stars:
            max_stars = stars
            most_starred_repo = repo["name"]

        if repo["language"]:
            languages.append(repo["language"])

    if languages:
        top_language = Counter(languages).most_common(1)[0][0]
    else:
        top_language = "No language detected"

    return {
        "username": username,
        "total_repositories": len(repos),
        "total_stars": total_stars,
        "most_starred_repository": most_starred_repo,
        "top_language": top_language
    }