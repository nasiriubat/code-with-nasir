# 5 Claude Code skills worth installing

The small coffee shop from the Code with Nasir video. Claude (AI) built this example for Nasir.

The shop has a bug on purpose. All three tests pass, but on a phone the cookie banner lies on top of the "Pay now" button.

## Try it

You need Node.js 22 or newer and Python 3.

```bash
npm test                                   # three tests, all pass
npm start                                  # open http://localhost:4173 in a narrow window
```

Now get the webapp-testing skill from Anthropic and run the browser check:

```bash
git clone --depth 1 https://github.com/anthropics/skills /tmp/skills
mkdir -p .claude/skills
cp -r /tmp/skills/skills/webapp-testing .claude/skills/
pip install playwright && playwright install chromium
npm run check                              # FAIL, the banner is in the way
```

Add this line to the `main` block in `public/style.css`, right after its `padding`, and run the check again:

```css
padding-bottom: 130px;
```

We wrote `checks/pay.py` ourselves, the way the skill describes it.

## The five skills

1. webapp-testing: https://github.com/anthropics/skills/tree/main/skills/webapp-testing
2. systematic-debugging: https://github.com/obra/superpowers/tree/main/skills/systematic-debugging
3. frontend-design: https://github.com/anthropics/skills/tree/main/skills/frontend-design
4. skill-creator: https://github.com/anthropics/skills/tree/main/skills/skill-creator
5. /code-review: already in Claude Code

Copy only the folders you want into `.claude/skills`, and read every `SKILL.md` before you use it. The skills belong to their authors and have their own licences.
