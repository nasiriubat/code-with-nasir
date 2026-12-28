# Your first Chrome extension: how long is this page?

The extension from the Code with Nasir video "Build your first Chrome extension". Click its icon on any page, press Count, and it tells you how many minutes the page takes to read.

| Folder | What it is |
|---|---|
| `how-long-is-this/` | The finished extension |
| `without-permission/` | The version from the middle of the video, where nothing happens |
| `answers/` | The two tasks: the number of words, and its own icon |

## Put it into Chrome

1. Download this branch and unzip it.
2. Open `chrome://extensions` and turn on **Developer mode**.
3. Click **Load unpacked** and choose the folder `how-long-is-this`.
4. Open an article, click the extension's icon, and press **Count**.

After a change in `manifest.json`, press the reload button on the extension's card. Changes in the popup work without it.

It can't read Chrome's own pages, such as `chrome://extensions` or the Chrome Web Store, so try it on a normal page.

## What the permissions do

- `scripting`: run a function inside a page
- `activeTab`: only in the tab where you clicked the icon

The reading time is an estimate: the words on the page, menus included, divided by 200 a minute.

Tested in Chrome for Testing 159 on Linux on 28 December 2026.
