# this file just contains the screen that allows the journal to toggle open and closed

screen journal_opener:
    if journal_unlocked:
        key "K_j" action ToggleScreen("journal")
    