# Day 1: Plan your delivery pipeline

What I built: ...

What it printed: ...

What I learned: ...

![output](output_day1.png)

> How: open Day 1 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day1.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Every push, the same stages
- Build once, deploy everywhere
- A red stage stops the release

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-vision-ai-l8` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-vision-ai-l8.git` (first time only), then `%cd cbc-internship-vision-ai-l8` and `!git pull`; in Colab put `!` before every command below.
2. Not done Day 0 yet? Do it first (open Day 0 above): your repo `cbc-internship-vision-ai-l8` must be on GitHub before you start.
3. Make the folder: `mkdir -p day-01` (it is fine if it is already there).
4. Make the file `day-01/pipeline.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-01/pipeline.py`. Colab: start a new cell with the line `%%writefile day-01/pipeline.py`, paste the script under it and run the cell.
5. Run it from the repo folder: `python day-01/pipeline.py`. Colab: `!python day-01/pipeline.py`.
6. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day1.png`.
7. Make your Level 8 repo from the starter link in ByteClass: it is your app as v2.2 (all Level 7 work in: the partner client, webhooks, OpenAPI, Dockerfile, /ready). Open it in Colab or VS Code (nothing to install).
8. Read project/PIPELINE.md and write which stage you think catches the most problems.
9. Finish `day-01/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day1.png` and add the line `![output](output_day1.png)`.
10. Save it on GitHub: `git add .` then `git commit -m "Day 1: Plan your delivery pipeline"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
11. Open https://github.com/<your-username>/cbc-internship-vision-ai-l8/tree/main/day-01 and check your files are there. Copy that address, paste it in the Day 1 box below and press Send. Day 2 opens at once.
12. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-vision-ai-l8` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Plan the 7 stages that take your reject or pass decision app from a push to users, safely.

## Run
```
python day-01/pipeline.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
