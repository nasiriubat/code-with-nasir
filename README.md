# n8n for free on your own computer

The commands and the workflow from the video. Tested with n8n 3.7.6 and Docker on Linux.

## Start it

You need [Docker](https://docs.docker.com/get-started/get-docker/). Run the two commands in `commands.txt`,
then open http://localhost:5678 and make an owner account.

- Your work stays in the `n8n_data` volume, so it is still there after a restart.
- Stop n8n with Ctrl+C. Start it again with the second command.
- On Windows PowerShell, write the second command on one line without the `\` signs.
- n8n now recommends Docker Compose for a permanent setup:
  https://docs.n8n.io/deploy/host-n8n/

## The workflow

1. In n8n, make a data table called `Messages` with three text columns: `name`, `message`, `urgent`.
2. Make a new workflow and import `workflow.json` (menu with the three dots, "Import from file").
3. Open "Save as urgent" and "Save for later", and choose your `Messages` table in both.
4. Press Execute, fill in the form, and look at the table.
5. Press Publish to give the form its own address.

## Try it yourself

Add a second If node on the "false" line that looks for the word `refund`, and give it its own table.

## Before you put it online

n8n stores the passwords and keys of the apps you connect. Keep it updated and use https.
Free edition: https://docs.n8n.io/deploy/host-n8n/community-edition-features/
Licence: https://docs.n8n.io/n8n-community-license/community-license/license-faq
