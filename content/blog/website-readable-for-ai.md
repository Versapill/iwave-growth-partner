title: Is Your Website Readable for AI? A 10-Point Check
labels: AI Search, Websites
description: Ten checks you can do yourself in about 30 minutes to see whether AI assistants can access, read and understand your site. Includes a simple score.
service: website-design-development
related: recommended-by-chatgpt, seo-vs-aeo-vs-geo, website-visitors-no-leads
picture: A web page being scanned, with a score of 8 out of 10

A website can look great to people and be nearly empty to a machine. If the important text sits in images, loads only after a script runs or hides in a PDF, an AI assistant may miss it.

These ten checks take about 30 minutes, and you don't need a developer to do them. Give yourself one point for each yes.

## Can AI get in?

### 1. AI search crawlers aren't blocked

Add **/robots.txt** to your web address and read the file. Look for "Disallow" next to names such as OAI-SearchBot, PerplexityBot or Googlebot.

- **Pass:** they're allowed, or not mentioned at all.
- **Fix:** remove the block. OpenAI lists its crawlers and what each one does [here](https://developers.openai.com/api/docs/bots).

### 2. Your security service lets them through

Bot protection can block crawlers even when robots.txt allows them.

- **How to check:** ask whoever manages your hosting whether AI crawlers are being blocked at that level.
- **Pass:** you have a clear answer, and it's the one you want.

### 3. Your pages are in Google

Search for **site:yourdomain.com**. Do your main pages appear?

- **Pass:** your homepage and all service pages are listed.
- **Fix:** open Google Search Console, inspect the missing page and see what it says. Google's AI features draw on its normal search index, so a page that isn't indexed can't appear there either.

## Can AI read it?

### 4. The text is really text

Try to select your headline, prices and contact details with your mouse.

- **Pass:** you can highlight all of it.
- **Fix:** if text is part of an image, type it out on the page.

### 5. The content is there without scripts

Some websites build their pages in the browser with JavaScript. Not every crawler waits for that.

- **How to check:** right-click on the page, choose "View page source" and search for a sentence from the middle of your page.
- **Pass:** you find it.
- **Fix:** ask your developer about server-side rendering or static pages.

### 6. Important information isn't only in PDFs

Price lists, specifications and case studies often live in documents.

- **Pass:** the main facts are also on a normal page.

## Can AI understand it?

### 7. The first paragraph says what you do

Read only the first two sentences of your homepage. Do they say what you do, for whom and where?

- **Pass:** a stranger could explain your business after reading them.

> **Fail:** We help ambitious brands go further.

> **Pass:** We're an ERP consultancy that sets up Odoo for manufacturers in Canada.

### 8. Headings describe the content

Read your headings from top to bottom, without the text.

- **Pass:** they tell you what each part is about. "How long does installation take?" is good. "Our promise" isn't.

### 9. Questions get direct answers

Choose a question clients ask all the time and find the answer on your site.

- **Pass:** it's there, and the first sentence answers it.
- **Fix:** move the answer up. Put the background after it.

### 10. Structured data matches the page

Structured data is code that labels your content: this is a company, this is a service, this is its address.

- **How to check:** paste your address into the free validator at [schema.org](https://validator.schema.org/).
- **Pass:** it finds your organisation and services without errors, and the details are correct.

Keep your expectations realistic. Google stopped showing FAQ results in search in 2026, so FAQ markup no longer gets you extra space on the results page. Structured data still helps machines understand what they're looking at. It supports good content and can't replace it.

## Your score

| Points | What it means |
|---|---|
| **9 to 10** | The technical side is fine. Work on content and mentions |
| **6 to 8** | A good base. Fix the gaps, starting with checks 1 to 5 |
| **3 to 5** | AI assistants probably get an incomplete picture of you |
| **0 to 2** | Start with access. Nothing else counts until they can get in |

Checks 1 to 3 come first. If crawlers can't reach your pages, better headings won't help.

## A second opinion in two minutes

Give an AI assistant your homepage address and ask:

> Read this page. In three sentences, tell me what this company does, who it's for and why someone would choose it. Then list anything that was unclear or missing.

Compare the answer with what you'd say. If it's vague, your page probably is too. If it's wrong, find the sentence that caused it.

This isn't a scientific test, because a tool opening one page isn't the same as a crawler indexing your site. It's still one of the quickest ways to spot unclear writing.

## What to do next

Fix what you can today. Checks 4, 7, 8 and 9 only need someone who can edit text. For 1, 2, 5 and 10, send this list to your developer.

Being readable is the first step. To be mentioned, you also need good answers and other websites that talk about you. That's covered in [how to get your company recommended by ChatGPT](recommended-by-chatgpt.html).
