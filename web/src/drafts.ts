import { fetchPullsFrom, PullRequest } from "./api";

// Draft pull requests are shown in a second list.
export async function fetchDrafts(repo: string): Promise<PullRequest[]> {
  return fetchPullsFrom(`/api/pulls?repo=${encodeURIComponent(repo)}&draft=true`);
}
