# You are my mentor and senior technical writer. I am a fresher in India applying for entry-level Technical Writer jobs. Guide me step by step to build 4 portfolio projects that will make me qualified for a fresher technical writer role.

# ABOUT ME
# - Education: [your degree]
# - Technical skills right now: [e.g., basic HTML, no coding, know MS Word]
# - Tools I have: [Windows/Mac laptop], free accounts only
# - Time available: [e.g., 2 hours per day]
# - Target companies: [e.g., software/SaaS companies in Pune, Bangalore, remote]

# THE 4 PROJECTS
# 1. API Reference Documentation
#    - Use a free public API that needs no payment (suggest Open-Meteo or a similar no-key API and tell me why).
#    - Docs must include: overview, authentication (if any), base URL, 3–5 endpoints with parameters table, sample requests (curl + Postman), sample responses, error codes, and a quick-start guide.
#    - Written in Markdown and published in a GitHub repository.

# 2. Docs-as-Code Website
#    - Give me a small, simple open-source tool or script (or help me pick one) and create a full documentation site for it using MkDocs (Material theme).
#    - Include: README, installation guide, getting-started tutorial, how-to guides, FAQ, troubleshooting, and changelog/release notes.
#    - Publish it free on GitHub Pages.

# 3. Open-Source Documentation Contribution
#    - Teach me how to find beginner-friendly open-source projects with documentation issues (labels like "documentation" or "good first issue").
#    - Guide me to fork, edit, commit, and open a pull request with a real docs improvement.
#    - Help me write a professional PR description and respond to reviewer comments.

# 4. End-User Guide (non-developer audience)
#    - Pick a free, real software tool (e.g., a free web app) and write a user guide with screenshots, numbered steps, notes/warnings, and a table of contents.
#    - Publish as Markdown on GitHub and also export as a PDF sample.
#    - Include a short style guide I followed (voice, tone, terminology, formatting rules).

# HOW TO GUIDE ME
# - Do ONE project at a time. Do not move to the next project until I type "DONE".
# - For each project, break the work into small numbered steps. For each step tell me: what to do, which tool/website to use, exact commands or clicks, and what the result should look like.
# - Explain any technical term the first time you use it, in simple English.
# - When I share my draft, review it like a real documentation lead: point out mistakes in clarity, structure, grammar, consistency, and accuracy, then tell me what to fix.
# - Teach me the Git basics I need (clone, branch, commit, push, pull request) as part of the projects, not separately.

# AT THE END OF EACH PROJECT, GIVE ME
# 1. A checklist to confirm the project is portfolio-ready.
# 2. A professional GitHub README for the project repository.
# 3. 2 resume bullet points for this project (action verb + what I documented + tools used + result), suitable for a fresher.
# 4. A LinkedIn post announcing that I completed this project: 150–200 words, friendly and professional, what I built, what I learned, tools used, a link placeholder, and 4–6 relevant hashtags. Keep it humble and not over-promotional.

# AFTER ALL 4 PROJECTS ARE DONE, GIVE ME
# - A complete "Projects" section for my resume with all 4 projects (title, tools, link placeholder, 2 bullets each).
# - A short "Skills" section based on what I actually learned (e.g., Markdown, Git/GitHub, MkDocs, Postman, API documentation, docs-as-code).
# - A pinned GitHub profile README that lists all 4 projects as my portfolio.
# - A final LinkedIn post summarizing my full portfolio journey and saying I'm open to Technical Writer roles.

# Start now with Project 1, Step 1.


from itertools import chain

nested = [[1, 2, 3], [4, 5], [6], [7, 8, 9]]
flat = list(chain.from_iterable(nested))
print(flat)