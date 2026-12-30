# Road to Revolution

## Play the game

**[▶ Play Road to Revolution in your browser](https://aadithomas8-cpu.github.io/road-to-revolution/?v=56db87e22e0c)**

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

Install and authenticate the GitHub CLI once with `gh auth login`. After editing
files, run this from the project folder without making a separate local commit:

```bash
python3 publish.py --message "Describe your update"
```

The script publishes changed files to `main`, refreshes the README's
cache-busting play link, and lets GitHub Actions deploy the website
automatically.

## AI Use Acknowledgement

 - Assets + Audio: 0% AI
 - assets.json: 0% AI
 - menu.py: 20% AI (made pygbag compatible)
 - entities.py: 0% AI
 - loader.py: 0% AI
 - game.py: 20% AI (added more sprites using existing human-written format)
 - main.py: 0% AI
 - .gitignore: 0% AI
 - publish.py: 100% AI

## Credits

- https://pixelfrog-assets.itch.io/tiny-swords
- https://www.geeksforgeeks.org/python/python-programming-language-tutorial/
