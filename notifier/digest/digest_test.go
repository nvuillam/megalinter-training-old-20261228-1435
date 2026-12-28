package digest

import "testing"

func TestRender(t *testing.T) {
	got := Render(Message{Reviewer: "maya", Pulls: []string{"Fix login", "Add page"}})
	want := "Hello maya, 2 pull requests wait for you:\n- Fix login\n- Add page\n"
	if got != want {
		t.Errorf("Render() = %q, want %q", got, want)
	}
}
