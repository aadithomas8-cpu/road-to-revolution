# Road to Revolution

## Play the game

**[▶ Play Road to Revolution in your browser](https://aadithomas8-cpu.github.io/road-to-revolution/?v=5d3c3bea)**

No download, installation, or coding is needed. On the game page, select **Play Game**, enter a name, and press **Enter**.

### What you need

- A modern desktop browser (Chrome, Firefox, Edge, or Safari).
- An internet connection to load the game.
- A keyboard: move with **WASD** or the **arrow keys**; press **Space** to continue conversations.
- **No special firmware or software installation.**

## Run or build the project

To run it locally, install Python and Pygbag:

```bash
python -m pip install pygbag pygame-ce
python -m pygbag .
```

Then open `http://localhost:8000`.

The GitHub Pages workflow builds and publishes the browser version whenever changes are pushed to `main`.

## Publish changes to GitHub

Install and authenticate the GitHub CLI once with `gh auth login`, then publish
your local changes with:

```bash
python3 publish.py --message "Describe your update"
```

The script publishes changed files to `main`; GitHub Actions then builds and
deploys the website automatically. Update the play link above in this README
when you want to change the link shown to visitors.
