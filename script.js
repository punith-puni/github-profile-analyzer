async function analyzeProfile() {
    const username = document.getElementById("username").value;
    const result = document.getElementById("result");

    if (username === "") {
        result.innerHTML = "<p>Please enter a GitHub username.</p>";
        return;
    }

    result.innerHTML = "<p>🔄 Analyzing profile...</p>";

    try {
        const response = await fetch(`/user/${username}/analysis`);

        if (!response.ok) {
            result.innerHTML = "<p>User not found.</p>";
            return;
        }

        const data = await response.json();

        result.innerHTML = `
            <h3>Analysis</h3>
            <p><strong>Username:</strong> ${data.username}</p>
            <p><strong>Total Repositories:</strong> ${data.total_repositories}</p>
            <p><strong>Total Stars:</strong> ${data.total_stars}</p>
            <p><strong>Top Language:</strong> ${data.top_language}</p>
            <p><strong>Most Starred Repository:</strong> ${data.most_starred_repository}</p>
        `;

    } catch (error) {
        result.innerHTML = "<p>Something went wrong.</p>";
    }
}