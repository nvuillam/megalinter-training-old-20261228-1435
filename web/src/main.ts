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
    })
}

render(new URLSearchParams(window.location.search).get("repo"));
