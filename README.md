# Network automation drills

Practise network automation design decisions before you have to make them in production.

Each drill gives you a realistic situation. You choose a design, say why, answer a senior engineer's pushback, and compare your choice with a reference answer. Follow-up questions then add the complications that usually turn up later.

**[Try it in your browser](https://gwoodwa1.github.io/network-automation-drills/)**

![The CI/CD scenario, showing the situation and a diagram of today's workflow](docs/screenshot.png)

## Scenarios

| Scenario | What it covers |
|---|---|
| **Design the CI/CD pipeline** | Linting, unit tests with mocks, security and dependency checks, lab deployment with pre- and post-checks, branch protection, merge queues |
| **Build a validation layer for config deployment** | Jinja2 and CLI compared with typed models and NETCONF, YANG, OpenConfig, type safety, data that is silently dropped |
| **Review a Python script before it goes live** | Code smells from the field: hidden errors, passwords in code, versions compared as text, lists that remember, keys that are missing, a variable that changes type, type checkers, a check written by AI |
| **Agree coding standards before you review code** | Agreeing a standard as a team, small functions, required tests for changed logic, reviewing in order of harm: data models, hidden errors, SOLID and classes, script or app, separation of concerns, mocks and coverage, logging |
| **Roll out a NETCONF change to 2,500 routers** | Canaries and waves, concurrency limits, candidate config and confirmed commit, NETCONF compared with RESTCONF and gNMI, losing TACACS access, commit timeouts, retries, memory use |
| **Upgrade the software on 1,200 routers** | Redundancy groups, copying images without flooding the management network, checking image hashes with NETCONF, gNOI or CLI, approving a wave, when a router is really ready, recovering from a controller restart, choosing a tool |
| **Pick a language for a locked-down network** | Choosing between Go, Rust, Python and C++ from a list of requirements, self-contained builds, security approval, what to do when the requirements change |
| **Pick a language when security has to read the code** | The same tool under different rules, approved packages for two CPU types, checking many devices at once |
| **Build a real-time telemetry collector** | Choosing a language for gNMI at 2 million updates a second, subscriptions, full buffers, shared data in Go, streams that go quiet |
| **Analyse the Internet routing table** | Choosing pandas for changing questions, counting routes properly, slow loops, joins that find nothing, overlapping prefixes |

In the second scenario, your choice decides what happens next and which follow-up questions you get.

The situations and numbers are invented for training. The reference answers are opinions to argue with, so please [open an issue](https://github.com/gwoodwa1/network-automation-drills/issues) if you disagree with one.

## Run it locally

```bash
git clone https://github.com/gwoodwa1/network-automation-drills.git
cd network-automation-drills
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

You can also open `ProductionQuiz.html` directly, without a server. There is nothing to install or build. Scores are saved only in your browser.

## Deploy your own copy

### GitHub Pages

1. Fork this repository.
2. Go to **Settings > Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, then select `main` and `/ (root)`.
4. After a minute or so, your copy is live at `https://<your-username>.github.io/network-automation-drills/`.

### Any other web server

Copy these to the same folder on the server:

- `index.html`
- `ProductionQuiz.html`
- `questions.json`
- `images/`

It's a static site, so it needs no database or server-side code. The page loads its font from Google Fonts and uses a system font if that's blocked.

## Change the questions

All the questions and answers are in `questions.json`. Editors that support JSON Schema, such as VS Code, use `questions.schema.json` to offer autocomplete and flag mistakes.

1. Edit `questions.json`, and put any new images in `images/`.
2. Run `python3 embed.py`. This copies the questions into the page, so it also works when opened without a server.
3. Reload the page. If something is wrong, it tells you which question to fix.

To try out an idea first, use the **Content** tab in the page. Edits made there stay in your browser until you download the file.

### Question types

| Type | How it works |
|---|---|
| Scenario | Choose an option, the factors behind it and a reply to pushback. Options can have an `outcome` that shows what happens next. |
| Action and reason | A follow-up that asks what you would do, and why. |
| Find the problem lines | A follow-up with a `payload`, such as XML, where you select the lines that are wrong. |
| Select the true statements | A follow-up with a list of `statements`. |

Add `onlyIf` to a follow-up to ask it only after particular choices.

## Files

| File | Purpose |
|---|---|
| `ProductionQuiz.html` | The whole app, with a built-in copy of the questions |
| `index.html` | Sends visitors to the app |
| `questions.json` | Questions, answers and scoring |
| `questions.schema.json` | Describes the format of `questions.json` |
| `embed.py` | Copies the questions into the page |
| `images/` | Diagrams |

## Licence

[MIT](LICENSE). You can use, change and share the code and the questions, as long as you keep the copyright notice.
