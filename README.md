# AdSage

AdSage tells online brands which ads bring in money they keep.

**[Open the prototype](https://adsage-prototype.vercel.app/)** (works best on a laptop)

Made by Avilash Rath, IIM Bangalore, for the Razorpay AI PM assignment. Track 1: Recover and Grow with AI.

![AdSage showing that the best-looking ad is losing money](images/answer.jpg)

## The problem

Meta counts an order when it is placed. If the buyer chose cash on delivery and refuses the parcel, the brand finds out 8 to 10 days later. By then it has already spent more on that ad.

In the sample store, the best-looking ad shows 4.2x on Meta but brings back ₹83 for every ₹100 spent.

## What the prototype does

1. **Upload:** the merchant uploads a screenshot of Ads Manager.
2. **Check:** she confirms the ad names and fixes any that are unclear.
3. **Decide:** AdSage shows what each ad brings back and suggests one budget change.
4. **Act:** she makes the change herself, and AdSage later checks if it was right.

If an ad is new and has very few orders, AdSage asks her to wait.

![A new ad with 18 orders, marked Wait](images/wait.jpg)

Connecting Meta and approving changes inside AdSage is planned for version 2. The prototype has a preview of it.

## Submission files

| File | What it is |
|---|---|
| [Product note](docs/Avilash_Rath_2511048_IIMB_Razorpay_ProductNote.pdf) | One page on the problem, solution and metrics |
| [Pitch deck](docs/Avilash%20Rath_2511048_IIMB_Razorpay_PitchDeck.pptx) | Six slides |
| [Demo video](docs/Avilash%20Rath_2511048_IIMB_Razorpay_PitchVideo.mp4) | 84 seconds. Use the download button if it doesn't play on GitHub |
| [AI build log](docs/Avilash_Rath_2511048_IIMB_Razorpay_AIBuildLog.md) | Tools, prompts, a rejected idea, limits and checks |

## What is real and what is simulated

- The screens, buttons and budget sums work.
- Any screenshot you upload is read as the same sample.
- The forecast ranges are preset. They don't come from a trained model.
- The Meta connection is a preview. No real budget is changed.
- Riya, her store and her orders are made up.

## How it is built

The prototype is one file, [index.html](index.html), with HTML, CSS and JavaScript. It has no backend, database, API keys or AI calls. The only outside request is for Google Fonts.

To run it, download the repository and open index.html in a browser.

To run the click-through test:

```
pip install playwright
playwright install chromium
python tests/click_through.py
```
