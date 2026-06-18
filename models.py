from pydantic import BaseModel

class GitHubAnalysis(BaseModel):
    username: str
    total_repositories: int
    total_stars: int
    most_starred_repository: str
    top_language: str



class GitHubProfile(BaseModel):
    username: str
    name: str | None
    followers: int
    following: int
    public_repositories: int
    profile_url: str
    bio: str | None
    location: str | None
    company: str | None