import sys
from html.parser import HTMLParser

class Page(HTMLParser):
    title, titles, names, problems = None, [], set(), []

    def handle_starttag(self, tag, attrs):
        attrs, line = dict(attrs), self.getpos()[0]
        if tag == "title":
            self.title = line
        if tag == "meta":
            self.names.add(attrs.get("name"))
        if tag == "img" and "alt" not in attrs:
            self.problems.append((line, f'picture without alt text: {attrs.get("src")}'))

    def handle_data(self, data):
        if self.title and data.strip():
            if data.strip().lower() in ("untitled", "document"):
                self.problems.append((self.title, f'title is only "{data.strip()}"'))
            self.titles.append(data)
            self.title = None

page = Page()
page.feed(open(sys.argv[1], encoding="utf-8").read())
if not page.titles:
    page.problems.append((1, "no title"))
if "description" not in page.names:
    page.problems.append((1, "no description for Google"))
if "viewport" not in page.names:
    page.problems.append((1, "no viewport line, looks tiny on a phone"))

for line, text in sorted(page.problems):
    print(f"line {line}: {text}" if line > 1 else f"head: {text}")
print(len(page.problems), "problems" if len(page.problems) != 1 else "problem")
