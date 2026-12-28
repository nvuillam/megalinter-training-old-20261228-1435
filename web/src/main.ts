import { fetchPulls, PullRequest } from "./api";

export function render(repo: string | null): void {
    if (repo === null) {
        return;
    }
    fetchPulls(repo).then((pulls: PullRequest[]) => {
        const list = document.getElementById("pulls")
        if (list) {
            list.innerHTML = pulls.map((pull) => `<li>${pull.title} (${pull.suggestions.join(", ")})</li>`).join("")
        }
    }).catch((error: Error) => {
        const list = document.getElementById("pulls")
        if (list) {
            list.textContent = `Could not load the pull requests: ${error.message}`
        }
    })
}

render(new URLSearchParams(window.location.search).get("repo"));
