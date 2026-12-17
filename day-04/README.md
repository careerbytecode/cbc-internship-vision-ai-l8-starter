# Day 4: Build once, deploy many

What I built: ...

What it printed: ...

What I learned: ...

![output](output_day4.png)

> How: open Day 4 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day4.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Only what the server needs
- A SHA-256 for every file
- No tests, no data, no secrets

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-vision-ai-l8` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-vision-ai-l8.git` (first time only), then `%cd cbc-internship-vision-ai-l8` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p tools day-04` (it is fine if it is already there).
3. Make the file `tools/build.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== tools/build.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `tools/build.py`. Colab: start a new cell with the line `%%writefile tools/build.py`, paste the script under it and run the cell.
4. Make the file `day-04/build.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== day-04/build.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `day-04/build.py`. Colab: start a new cell with the line `%%writefile day-04/build.py`, paste the script under it and run the cell.
5. Run it from the repo folder: `python day-04/build.py`. Colab: `!python day-04/build.py`.
6. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day4.png`.
7. Open your Level 8 repo in Colab or VS Code and pull the latest files (`git pull`).
8. Add tools/build.py from today's task.
9. Finish `day-04/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day4.png` and add the line `![output](output_day4.png)`.
10. Save it on GitHub: `git add .` then `git commit -m "Day 4: Build once, deploy many"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
11. Open https://github.com/<your-username>/cbc-internship-vision-ai-l8/tree/main/day-04 and check your files are there. Copy that address, paste it in the Day 4 box below and press Send. Day 5 opens at once.
12. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-vision-ai-l8` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Make one build with tools/build.py and verify its manifest.

## Run
```
python day-04/build.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
