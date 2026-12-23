# AdSage: AI build log

Avilash Rath, IIM Bangalore. Razorpay AI PM assignment, Track 1: Recover and Grow with AI.

Prototype: https://adsage-prototype.vercel.app/

## 1. Tools and models

| Tool | What I used it for |
|---|---|
| Claude (Opus 5.6) | Research, scoring sheets, prototype code, product note, pitch deck |
| Firecrawl and web search, inside Claude | Reading Razorpay's product pages, competitor pages and market reports |
| Claude skills (saved instructions) | Case ideation, case competition slides |
| Gemini | The photos, objects and icons in the pitch deck |
| Playwright, run by Claude | Clicking through the prototype to find errors, and taking the deck screenshots |
| Vercel | Hosting the prototype |

The prototype is one HTML file. It does not call any AI model or outside API.

## 2. How I worked

1. I presented my thoughts on the case and asked Claude to pushback on things before any solution: assumptions, scope, segments, journey, pain points and priorities.
2. I picked the problem, then asked to judge ideas in three groups: standard, unique and moonshot.
3. I cut the list, had it scored with RICE, and chose four ideas for the first version.
4. AI built the prototype in rounds. I clicked through it, said what was wrong, and had it changed.
5. I used the PM skill to attack my own prototype before making the deck.
6. The note and the deck came last, from the same numbers.

Prompts that changed the outcome, in my words and lightly cleaned up:

| Prompt | What it led to |
|---|---|
| "With all these inputs use firecrawl to research about adjacent industries/companies/countries" | Research and prioritisation came before solutions |
| "Nothing that relies on buyers replying." | A rule that removed nine ideas |
| "Keep the MVP part, and build another part where Meta is connected and she approves the changes." | The split between the first version and v2 |
| "Don't keep the other buttons. People will get confused if they don't work." | Every button left in the prototype works (earlier it had created the agentic Razorpay Dashboard UI) |
| "Use the PM skill. What do you think about this prototype? Pushback on things" | Three number problems found and fixed |
| "Use the actual factors I have given as reference and show the framework." | Full scoring tables in the deck |

## 3. One AI output I rejected

Claude's first pick for the solution was "Exit Poll". It would message buyers after an order and use their replies to judge the ad within about 24 hours. Claude scored it highest and recommended building it.

I rejected it. It only works if buyers reply, and a brand can't control that. If most people ignore the message, there is no product.

I turned that into a rule: nothing that needs a buyer to reply or act. Nine ideas were removed because of it. The next round gave the direction I built, which reads a screenshot of Ads Manager and forecasts the money a brand will keep.

Other things I had corrected:

| What was wrong | What changed |
|---|---|
| The prototype said an ad was "losing money", but its own range went above break-even | Return shipping was added, and break-even became ₹100 for every ad |
| The headline gain was in sales, not money kept | It now shows ₹11,500 more money kept a week |
| The first design looked poor and had buttons that did nothing | I gave a reference design and asked for only working buttons |
| A pop-up couldn't be read in dark mode | Fixed after I found it, then tested again in dark mode |
| The slide text sounded like AI | Rewritten in plain words |

## 4. What AI did and what I decided

| AI did | I decided |
|---|---|
| Searched and summarised public sources | To focus on D2C brands and the ad budget problem |
| Extended 9 ideas and did the scoring sums | Which ideas to drop, and the four to build |
| Drafted the screen text | The name AdSage, the flow and the plain writing style |
| Wrote all the prototype code | What each screen does, what waits for v2, and the final design |
| Stress tested metrics and limits | Suggested metrics and limits and approve them |
| Built the note and slides | The structure, what to cut, and showing the scoring factors |
| Made the images | Which images went into the deck |

I did not write the code by hand. My part was choosing the problem, setting the rules, rejecting weak output and testing the result.

## 5. Limitations, risks and checks

**What is simulated**
- Any screenshot uploaded to the prototype is read as the same sample.
- The forecast ranges are preset. They do not come from a trained model.
- The Meta connection and budget changes are a preview.
- Riya, her store, her orders and the past results are made up.

**What could be wrong**
- The problem scores and RICE inputs are my judgement, drafted with AI.
- Market numbers come mostly from companies describing their own networks. Several were read as search extracts and not as full reports.
- The business case assumes 30% of brands fit, 30% of those join by year 3, ₹4 lakh a month of ad spend each and a 1% fee.
- A real version needs delivery status from the brand's store or courier.

**What was checked**
- The RICE scores, problem scores and prototype sums were recalculated with a script.
- An automated click-through was run after each round of prototype changes. Dark mode was added to it after I found the pop-up problem.
- The prototype was tried with different margins and return costs to see if the advice still made sense.
- The deck and note were compared with the prototype so the numbers match.

**What I would check next**
1. Show the flow to five founders and ask if they would move money on it.
2. Run it on past orders and compare it with a simple average.
3. Pilot with 40 brands for six weeks.
