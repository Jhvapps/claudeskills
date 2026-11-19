# Ratings and reviews

When and how to ask for ratings, how to reply, and how to recover from a bad rating.

Source: the App Masters YouTube channel (mostly Steve P. Young and guests).
Built from 432 items filed under ratings-reviews (238 videos), plus related items
filed under other topics (ASO, paywalls, launch, policy, Apple Ads).
Video counts are approximate: they come from the extracted notes, not a re-watch.
Platform checks done on 2026-11-18.

Labels:
- Current: last two years and not contradicted, or timeless.
- Check first: older, or depends on platform rules, tools or prices that move.
- Dead: the channel reversed it, or the platforms forbid it today.

---

## 1. The rules

Ordered by importance and weight of evidence. Dead rules sit at the end (26 to 32).

### 1. Ask right after the user's first win

- Freshness: Current
- Evidence: about 70 videos, 2019-01 to 2026-11. The most repeated rule on the channel.
- Why: people rate highest straight after they succeed. Unhappy users review
  unprompted; happy ones rarely do unless asked.
- How:
  - Map the user journey and name the first success moment.
  - Examples from the channel: first level or puzzle won, first entry saved,
    first recipe imported, first photo batch deleted, first export, cube solved,
    ride completed, first AI image made, first routine finished.
  - Call the system prompt straight after that moment, not at a random point.
  - Shorten the path to the win. 21 Moves got users to a solved cube within
    about 5 minutes, with about 80% success, then asked.
  - Good segments to ask: recent buyers, heavy users (Zinio used 15+ sessions in 2 weeks).
  - If the user skips, ask again at the next win (Shotsy re-asks after its "You did it" screen).
  - Moments when the user just received something (a gift, free credits) also work,
    but never during a $0 promotion (rule 12).
- Sources: (Live Wallpaper App Making $1 Million a Month, 2019-01);
  (Optimizing and Managing App Store Reviews, 2021-05);
  (Bootstrapping a Puzzle App to 10M+ Installs, 2025-03);
  (Copy This Product-Led Growth Strategy, 2025-04);
  (The App Growth Strategy Behind LightX's 50M+ Installs, 2025-08);
  (How to 3X Your App Store Ratings, 2025-09);
  (App Growth Secrets for 2026 "They" Don't Want You to Know, 2026-01);
  (How a Solo Founder Built a $30K/Month App with 5.2M Installs, 2026-01);
  (The Paywall Strategy That Increased Conversions by 56%, 2026-07);
  (This GLP-Tracker App Makes $200K MRR (Copy Their Paywall), about 2026-11, exact date missing).

### 2. Use the system prompt, and spend it carefully

- Freshness: Current (timeless and checked: Apple 5.6.1 and the StoreKit and Play In-App Review docs still require the system prompt, read 2026-11-18)
- Evidence: about 30 videos, 2017-07 to 2025-11; newest cited source 2024-07.
- Why: users rate without leaving the app, so you get far more ratings.
  Clients doubled ratings after switching from custom store redirects.
  Apple guideline 5.6.1 disallows custom review prompts.
- How:
  - iOS: StoreKit RequestReviewAction or AppStore.requestReview(in:)
    (older apps use SKStoreReviewController).
  - Android: the Google Play In-App Review API.
  - Apple shows the prompt at most 3 times in 365 days per user, and you
    cannot tell who rated. Pick your 3 moments.
  - Space asks at least 1 to 2 weeks apart (Apple HIG). The channel suggested
    re-asking after 2 to 4 weeks.
  - Never wire the prompt API to a button: it may not appear. For a permanent
    "Rate us" button, open the store review page instead (rule 21).
  - Google: show the card as it is, with no overlay around it.
- Sources: (The Biggest App Store Optimization Changes in iOS 11, 2017-07);
  (Is App Store Optimization (ASO) Dead?, 2020-02);
  (ASO What's Working Today in 2020 - MGS Presentation, 2020-03);
  (Optimizing and Managing App Store Reviews, 2021-05);
  (Marketing Budget Allocation for Mobile Apps (Part 2 with Customlytics), 2022-05);
  (5 App Marketing Strategies That I Got WRONG, 2022-07);
  (Apple Search Ads 2023 Workshop, 2023-04);
  (How to Transform ANY Business into a Profitable APP Business, 2024-07).

### 3. Never ask on the first screen, mid-task, or at a low moment

- Freshness: Current
- Evidence: about 25 videos, 2019-03 to 2026-10.
- Why: Steve repeatedly got one-star reviews from users annoyed at being asked
  before they had used the app. Apple's HIG says avoid first launch and onboarding.
- How:
  - Remove any prompt from the very first screen and from repeated screens.
  - Do not interrupt the most exciting part of a game or a task.
  - Do not ask straight after a forced exit ad, after a declined paywall,
    after an error, or at any point of frustration.
  - Do not nag on every screen.
- Sources: (How to Respond to App Store Reviews on iOS, 2019-03);
  (App Marketing LIVE with Steve P. Young (App Audits), 2020-04);
  (App Store Optimization for Apps Ready to Scale (Part 3/4), 2021-09);
  (We Fix Your AdMob Policy Violations, 2022-07);
  (Conversion Rate Optimization for Mobile Apps, 2023-03);
  (How to Instantly 2X Your App Store Ratings, 2023-05);
  (Grow Your App in 24 Hours with These Proven Google Play ASO Techniques, 2024-10);
  (How to 3X Your App Store Ratings, 2025-09);
  (How Reframe Scaled to $10M+ ARR, 2026-10).

### 4. Use the second or third open as a fallback trigger

- Freshness: Current
- Evidence: about 25 videos, 2019-02 to 2026-02.
- Why: only about a quarter of first-time users come back. Anyone who returns
  probably likes the app, and waiting longer (day 4, open 7) means most users
  never see the ask.
- How:
  - Trigger on session 2 or 3, ideally after that session's key action.
  - Back off gradually after a skip.
  - Steve's late-2025 view: second open plus action-based prompts.
- Sources: (Analyzing a VPN App Earning $3M a Month (Hotspot Shield), 2019-02);
  (My Apps Revenue & Downloads, 2021-01);
  (Mobile App Market Insights to Help You Succeed in 2022, 2022-02);
  (Indie Success Stories of 2022, 2022-12);
  (How to 3X Your App Store Ratings, 2025-09);
  (From The Big Bang Theory to App Founder, 2025-10);
  (App Marketing Trends for 2026, 2025-11);
  (App Marketing 101: How to Grow in a Crowded App Market, 2026-02).

### 5. Build rating count: 5, then 100, then 1,000

- Freshness: Current
- Evidence: about 50 videos, 2017-10 to 2026-09.
- Why: shoppers compare counts, not only stars. A high average from a tiny
  count looks like friends and family. Ads and Apple Ads deliver poorly to
  listings with 1 to 5 ratings. Recent ratings feed App Store ranking.
- How:
  - Milestones: about 100 ratings, then about 1,000.
  - Get to roughly 100 before spending on paid ads or Apple Ads.
    Even 20 ratings may be too few for Apple Ads to deliver.
  - Think in new ratings per month, not lifetime totals.
  - Once past about 100, shift focus from volume to average (rule 16).
  - Do not let fear of bad reviews stop you collecting them: 1,000 reviews
    that include 200 bad ones is fine, while zero reviews leaves you
    invisible in the App Store (2024-04 short).
- Sources: (App Marketing Live - Analytics & Retention, 2020-09);
  (Bad Reviews Are OKAY!!, 2024-04, short);
  (Apple Search Ads Best Practices, 2021-08);
  (The Comprehensive App Store Optimization Guide for 2023, 2023-07);
  (App Store Optimization AMA for 2025, 2024-11);
  (How to Get Your First Subscribers: Advice for Indie Developers, 2024-11);
  (How to Make Your App Idea a Success in 2025, 2025-04);
  (Data-Driven App Monetization Strategies for 2025, 2025-05);
  (The Greatest App Growth Hack in the World, 2025-06);
  (How to 3X Your App Store Ratings, 2025-09);
  (App Store Optimization: The Proven ASO Framework for 2026, 2026-02).

### 6. Keep the average at 4.0 or above, aim for 4.5

- Freshness: Current
- Evidence: about 25 videos, 2017-05 to 2026-04.
- Why: below 4 stars is a psychological barrier and conversion drops sharply.
  Below about 3.5, people stop downloading. Buyers of apps want 4+.
- How:
  - Bands used on the channel: 3.2 bad, 4.1 to 4.2 good, 4.5+ top tier.
  - If you sit in the 3s, make "get to 4.0" the goal of prompts and replies.
  - Caveat: once around 4 stars, count can matter more than a few tenths.
    Steve has profitable clients rated 2 to 2.5, but a 2.3 app ranked only
    because it spent $10k to $20k a month on ads.
  - When under 4, check which channel the unhappy raters came from
    (paid users rating badly is wasted spend) and which countries.
- Sources: (Optimizing and Managing App Store Reviews, 2021-05);
  (App Store Optimization for Apps Ready to Scale (Part 3/4), 2021-09);
  (Marketing Budget Allocation for Mobile Apps (Part 2 with Customlytics), 2022-05);
  (Indie Success Stories of 2022, 2022-12);
  (ASO + App Growth for 2023, 2023-03);
  (Unlocking Early Stage Mobile App Growth, 2023-06);
  (Stop Burning Cash: Tips to Optimize Your Paid Marketing Budget, 2024-03);
  (Advanced UA Analytics for Exponential App Growth, 2024-08);
  (The Million-Dollar Exit Strategy for App Founders, 2025-08);
  (Most Apps Get Freemium Wrong: Here's the Right Way, 2026-02);
  (How to Build an App Studio by Buying Apps [The Wall Street Playbook], 2026-04).

### 7. Recover a bad rating in this order

- Freshness: Current
- Evidence: about 15 videos, 2020-01 to 2026-09.
- Why: a low score keeps hurting after the cause is gone. Fresh ratings at
  good moments outweigh old ones. Zinio went from 2.1 to 4.5 stars; Miracle
  Morning went from 4.3 to 4.9 within a month of switching on the prompt.
- How:
  1. Pause ASO and paid work if the rating is very low (1.5 to 3 stars).
  2. Read the 1 and 2 star reviews and find the real cause (rule 8).
  3. Fix it and ship.
  4. Reply to each affected reviewer: say it is fixed, invite them to update (rule 9).
  5. Turn on or move the system prompt to a win moment (rule 1) to add fresh ratings.
  6. Only reset the iOS summary rating if you have few ratings (rule 19).
- Sources: (Creative App Engagement Strategies with Zinio's Mirela Cialai, 2020-01);
  (Indie Success Stories of 2022, 2022-12);
  (Unlocking Early Stage Mobile App Growth, 2023-06);
  (How to Transform ANY Business into a Profitable APP Business, 2024-07);
  (7 New App Store Optimization Tactics to Use in 2025, 2025-04);
  (How to Build an App Studio by Buying Apps [The Wall Street Playbook], 2026-04);
  (Live App Teardowns: App Growth Optimization, 2026-09).

### 8. Read your reviews as product research

- Freshness: Current
- Evidence: about 30 videos, 2020-06 to 2026-07.
- Why: reviews are often the only channel to your whole user base. Releasing
  again without fixing reported problems tells users you are not listening.
- How:
  - Sort by most critical and most helpful. Group complaints by theme.
  - Act on patterns, ignore one-offs (slow loading once, a single rant).
  - Check reviews before every release; put recurring complaints first.
  - Fix crashes and data loss first. Never losing user data earned Wave 4.9 stars.
  - STRETCHIT read "not for beginners", filmed beginner classes, and those reviews stopped.
  - Also mine reviews for why people pay and for test ideas. Using review words
    in screenshots and paywalls belongs to the product-page and paywall files.
- Sources: (KPI for Mobile Apps LIVE with Steve P. Young & Chuka Ikokwu, 2020-06);
  (How to Increase Mobile Retention & Revenue, 2020-12);
  (Optimizing and Managing App Store Reviews, 2021-05);
  (From Bootstrapped to Millions with STRETCHIT Founder, 2024-06);
  (Bootstrapping an AI App to $2M ARR, 2024-08);
  (How We DOUBLED Trial Conversions with This Simple Paywall A/B Test (14-Day Case Study), 2025-05);
  (How U-Haul Saved $3M By Adding This One Simple Feature, 2026-06);
  (The Mobile App Ad Revenue Strategy Top Publishers Use in 2026, 2026-06);
  (The $17B Shift: Why Direct-to-Consumer is Reshaping the App Economy, 2026-07).

### 9. Reply to reviews like a person, and ask for an update after a fix

- Freshness: Current (reply rules checked with Apple and Google, 2026-11-18)
- Evidence: about 25 videos, 2017-11 to 2026-11.
- Why: the reviewer gets notified and many raise their rating. Replies are
  public, so browsers see you maintain the app. Shane calls responsiveness his
  biggest form of advertising.
- How:
  - Priority: low-star reviews, long reviews, featured (top) reviews.
  - Fix the issue, then reply that it is fixed and invite an updated rating.
  - Be specific to the review. Never paste one canned line ten times.
  - Price complaints: reply politely. One host invites them to email and name a fair price.
  - Feature requests: say you are working on it, then ship it.
  - Founders answer every review and support email in the early years
    (STRETCHIT did it for about 2.5 years, never copy-pasting).
  - Platform rules: Apple bans personal info, spam and marketing in replies.
    Google bans promotion and soliciting, allows one reply per review (editable),
    and can suspend accounts that break reply rules.
  - Replying to positive reviews adds little (Customlytics, 2022).
- Sources: (How to Respond to App Store Reviews on iOS, 2019-03);
  (How to Respond to Reviews on Google Play Store, 2019-03);
  (Optimizing and Managing App Store Reviews, 2021-05);
  (Marketing Budget Allocation for Mobile Apps (Part 2 with Customlytics), 2022-05);
  (How to Grow an App to 7-Figures, 2022-06);
  (BetterSleep Founder on Bootstrapping An App to Over 60M Downloads, 2024-04);
  (From Bootstrapped to Millions with STRETCHIT Founder, 2024-06);
  (Ask Me Anything, 2024-06);
  (Grow Your App in 24 Hours with These Proven Google Play ASO Techniques, 2024-10);
  (From Weekend Project to $61K, 2026-11).

### 10. Give unhappy users a private channel in the app

- Freshness: Current
- Evidence: about 15 videos, 2019-02 to 2025-04.
- Why: feedback comes out either way. Without a channel it lands in public
  one-star reviews. Junk messages are better than bad reviews.
- How:
  - Live chat (Crisp has a free plan) or at least a contact form.
    One app put a WhatsApp link on its paywall.
  - A "Give feedback" button that books a call (21 Moves used Calendly and
    offered a Rubik's cube or Amazon gift card for the call).
  - Phone frustrated users, fix it, thank them.
  - AI support that answers fast heads off bad reviews.
  - Keep this channel separate from the review prompt. Do not route the
    prompt by sentiment (rule 26).
- Sources: (App Store Optimization for Apps Ready to Scale (Part 3/4), 2021-09);
  (App Development Features That Drive Growth, 2021-10);
  (Product Market Fit: The Simple Way to Find It, 2022-08);
  (Make Your App a Success With These Two Tools, 2022-09);
  (BetterSleep Founder on Bootstrapping An App to Over 60M Downloads, 2024-04);
  (5 Features You MUST HAVE In Your Minimum Viable Product (MVP), 2024-09);
  (Bootstrapping a Puzzle App to 10M+ Installs, 2025-03);
  (Copy This Product-Led Growth Strategy, 2025-04).

### 11. Never buy, swap or reward ratings

- Freshness: Current (as a "never" rule; checked with Apple and Google policy)
- Evidence: about 35 videos, 2019-06 to 2025-11. The channel reversed its own
  early black-hat advice (see rule 28).
- Why: stores detect and delete them. Apple has warned and banned developers.
  Apple removed over 143 million fraudulent ratings and reviews in 2024 and
  blocked about 195 million in 2025. Google treats incentivised ratings as a violation.
- How:
  - No rewards, discounts, coins, ad removal or better deals for a rating.
  - No contests or giveaways that require a review.
  - No review exchange sites or swap groups.
  - If users offer a good rating in return for free access, decline.
    STRETCHIT offers a discount or the free classes and asks only for honesty.
  - The risk grows once you have users and revenue to lose.
- Sources: (App Suspension: 10 Tips to NOT Get Your App Suspended, 2019-06);
  (iOS 15 Impact and Features, 2021-07);
  (Black Hat ASO 2022, 2022-05);
  (5 App Marketing Strategies That I Got WRONG, 2022-07);
  (Unlocking App Growth with AI: Your Ultimate Guide, 2023-08);
  (From Bootstrapped to Millions with STRETCHIT Founder, 2024-06);
  (How to Transform ANY Business into a Profitable APP Business, 2024-07);
  (Ask Me Anything With Steve P. Young, 2024-08);
  (Data-Driven App Monetization Strategies for 2025, 2025-05);
  (Black Hat App Growth Strategies You Don't Know (But Your Competitors Might Be Using), 2025-11).

### 12. Do not ask for ratings during a free or $0 promotion

- Freshness: Current (newest channel view, late 2025 to 2026)
- Evidence: about 8 videos, 2025-08 to 2026-02.
- Why: Apple flags a spike in downloads, $0 in-app purchases and reviews together.
  It removed all 100 reviews from one campaign in January 2026, removed about 100
  of 600 from another, and sent warning emails.
- How:
  - Run promotions with no review prompt for promo users.
  - Prompt only after a meaningful action, or on the third open.
  - Avoid any tactic that creates a sudden, unnatural ratings spike.
  - This replaces the old "free lifetime plus rating prompt" hack (rule 27).
- Sources: (App Marketing Done Right with Steve P. Young, 2025-08);
  (The Apple Controversy: Apps Gone Free & Indie App Santa Removal Explained, 2025-10);
  (Black Hat App Growth Strategies You Don't Know (But Your Competitors Might Be Using), 2025-11);
  (App Growth Roadmap: Which Marketing Channels Work at Each Stage, 2025-12);
  (App Growth Secrets for 2026 "They" Don't Want You to Know, 2026-01);
  (AppAdvice Shuts Down and The Future of Apps Gone Free Campaigns, 2026-02).

### 13. Track ratings per download, per country

- Freshness: Current
- Evidence: about 15 videos, 2023-01 to 2026-02.
- Why: rating counts alone hide whether your prompt works. Low counts often
  just mean low downloads.
- How:
  - Each month divide new ratings by downloads, per country.
  - About 1% is normal for early asks; 1% to 5% is a safe range; Steve's best case was 4.5%.
  - Engaged-only asking gives fewer: about 0.1% to 0.5%.
  - Or use downloads per rating (DPR, shown in Appfigures): single digits is
    excellent, 128 is terrible. Compare with keyword rivals.
  - Sanity check: 10,000 downloads should give about 100 ratings at 1%.
    100,000 downloads giving 10 ratings means the prompt is broken.
  - Copy rivals with a low DPR: install their app and note when and how they ask.
  - Ratings are per country on iOS (and on Google Play phones since 2021),
    so build ratings in each key market.
- Sources: (Unlock Multiple Revenue Streams with One App, 2023-01);
  (The Comprehensive App Store Optimization Guide for 2023, 2023-07);
  (Cracking the Code: App Store Optimization for Apps Struggling with Downloads, 2023-08);
  (App Store Optimization AMA for 2025, 2024-11);
  (Fall in Love with These App Marketing Strategies, 2025-02);
  (How to 3X Your App Store Ratings, 2025-09);
  (AppAdvice Shuts Down and The Future of Apps Gone Free Campaigns, 2026-02).

### 14. Expect complaints about paying, and design to reduce them

- Freshness: Current
- Evidence: about 12 videos, 2021-03 to 2026-08.
- Why: some people one-star any price. Android users in particular feel misled
  when a "free" download hits a paywall.
- How:
  - Do not cut prices because of a few price complaints. Reply politely.
  - After switching to a hard paywall, watch the rating weekly; soften it if
    ratings and rankings slip. Some hard-paywall apps still hold 4.8.
  - When converting an existing free app, consider the hard paywall for paid traffic only.
  - Keep the free tier generous enough to avoid "stingy" reviews (Penman).
  - Explain the trial before the paywall (trial timeline screens) to cut
    "it said free" reviews.
- Sources: (Indie iOS Developer Success Story - Water Tracker App, 2021-03);
  (How to Double Your App Revenue, 2021-07);
  (5 Key Metrics to a Consumer Subscription Service, 2022-11);
  ($250 to $1,000 a Month with Just 15 Downloads, 2023-02);
  (How to Run TikTok Ads With a Small Budget, 2024-05);
  (Black Hat App Growth Strategies You Don't Know (But Your Competitors Might Be Using), 2025-11);
  (Live App Growth Coaching: Scaling Apps in 2026, 2026-05);
  (We've Tested 100s of Paywalls. Here's What Actually Converts., 2026-08).

### 15. Ask after a commitment moment (purchase, trial start), with care

- Freshness: Check first
- Evidence: about 25 videos, 2022-07 to 2026-07.
- Why: someone who just started a trial or bought has decided they like the app.
  A client moved from a third-open prompt to straight after trial start:
  about 50 to 70 ratings a month at 4.3 became nearly 400 at 4.5.
- How:
  - Safest form: after a completed purchase or subscription, or after the
    user claims something they value.
  - Never after a user declines the paywall.
  - On Google Play, prefer a win moment over the paywall moment.
  - Watch for Apple pushback: late 2025 and early 2026 videos report Apple
    warnings about prompts placed straight after the paywall. A 2026-07 video
    still rates "after trial start" as a semi-aggressive option with good results.
- Sources: (ASO + App Growth for 2023, 2023-03);
  (Apple Search Ads 2023 Workshop, 2023-04);
  (How to Instantly 2X Your App Store Ratings, 2023-05);
  (How to Transform ANY Business into a Profitable APP Business, 2024-07);
  (Grow Your App in 24 Hours with These Proven Google Play ASO Techniques, 2024-10);
  (How to 3X Your App Store Ratings, 2025-09);
  (The Shortcut to Scale: The Distribution First Mindset, 2025-10);
  (AppAdvice Shuts Down and The Future of Apps Gone Free Campaigns, 2026-02);
  (App Marketing 101: How to Grow in a Crowded App Market, 2026-02);
  (The Paywall Strategy That Increased Conversions by 56%, 2026-07).

### 16. Onboarding asks for early volume: only with eyes open

- Freshness: Check first. Risky on a first submission; the channel's view is
  split between 2026-09 and 2026-11; Apple's HIG advises against it; check
  App Review's current stance before using it.
- Evidence: about 35 videos, 2022-12 to 2026-11. The channel has changed its
  mind several times.
- Why: asking in the first session catches every new user and gets about 1%
  of downloads to rate. But Apple's HIG says avoid onboarding, and the channel
  reports Apple deleting such ratings and rejecting some apps.
- How:
  - Keep it off the first submission of a new app (platform-policy 3 and 42).
  - If you use it, place it after a real aha inside onboarding, not on screen 2.
    ReciMe asks after the first recipe import; one viewer got 50 reviews from
    5,000 downloads this way without being flagged.
  - Never combine it with a free promotion (rule 12).
  - Once past about 100 ratings, move the ask to a win moment to lift the
    average (one app went from 4.5 towards 4.7).
  - It suits apps whose users already trust you (an Instagram audience).
- Timeline of the channel's view:
  - 2019 to 2022: never on first open.
  - 2022-12 to 2024: early and onboarding asks work; Genie asks on screen 2.
  - 2025-04: Apple removes ratings from people who rate then delete; switch at ~100.
  - 2025-12 to 2026-09: warnings and some rejections reported; 2026-09:
    Apple is starting to reject these asks, but they still work.
  - 2026-10: Apple is no longer rejecting them, and they work.
  - About 2026-11: Apple is starting to reject them, but some apps still get through.
- Sources: (Indie Success Stories of 2022, 2022-12);
  (This Growth Hack Generates 100's of REAL App Store Ratings for FREE, 2024-02);
  (Sustainable App Growth and AMA with Steve P. Young, 2025-04);
  (Niche AI App Teardown & Growth Coaching, 2025-07);
  (From The Big Bang Theory to App Founder, 2025-10);
  (App Growth Roadmap: Which Marketing Channels Work at Each Stage, 2025-12);
  (App Growth Secrets for 2026 "They" Don't Want You to Know, 2026-01);
  (How One Validated App Idea Turned Into a $70K/Month App, 2026-03);
  (How He Built an $800K ARR App Using Simple Strategies, 2026-09);
  (How to Save 90% of Your Ad Budget with AI UGC, 2026-10);
  (This GLP-Tracker App Makes $200K MRR (Copy Their Paywall), about 2026-11).

### 17. A social-proof screen before the prompt

- Freshness: Check first
- Evidence: about 10 videos, 2024-07 to 2026-07.
- Why: a screen with five stars, user count and real testimonials primes higher
  ratings (Cal AI pattern). Never put a one-star idea in the user's mind.
- How:
  - Five stars at the top, a "made for people like you" line, user count, two or
    three short reviews with photos, then the system prompt.
  - Friendly copy such as "Encourage us" or "help us grow" (untested by data).
  - Checks: Apple says you may use customer reviews in marketing only with the
    reviewer's permission. Google forbids overlays around the review card and any
    question before it. Keep it a content screen, never a question.
- Sources: ($400,000 in Sales in 7 Months on Upwork Using AI, 2024-07);
  (This Calorie Tracker App Makes $800,000 a Month (Cal AI), 2025-02);
  (This Simple App Makes $50K/Month - Here's How, 2025-05);
  (Niche AI App Teardown & Growth Coaching, 2025-07);
  (How to 3X Your App Store Ratings, 2025-09);
  (The Paywall Strategy That Increased Conversions by 56%, 2026-07).

### 18. Seed your first ratings from real people, slowly

- Freshness: Check first
- Evidence: about 25 videos, 2017-08 to 2026-03.
- Why: a listing with zero or one rating converts badly. But Apple is now
  deleting some friends-and-family reviews (2025-11 report).
- How:
  - Ask genuine contacts in your main market to install, actually use, then rate.
    Ratings without a real install lack version data and get removed.
  - Email existing users if you only have a handful of ratings.
  - Personal LinkedIn messages converted about 10% (vs about 1% for an onboarding prompt).
  - Ask beta testers and community members on launch day.
  - When someone praises you in a message, reply with the review link.
  - Ask for an honest review, never for five stars. Avoid coordinated bursts.
- Sources: (Coaching Call About Outside the Box ASO Tips, 2017-08);
  (How to Make An App Using An Online Community, 2021-08);
  (Black Hat ASO 2022, 2022-05);
  (How to Launch an App in 2023 - Live Coaching Call, 2022-10);
  (Ex-Lyft Designer's Secrets to Data-Driven App Design, 2024-10);
  (Breaking Through A Competitive App Category, 2024-12);
  (Black Hat App Growth Strategies You Don't Know (But Your Competitors Might Be Using), 2025-11);
  (How One Validated App Idea Turned Into a $70K/Month App, 2026-03).

### 19. Reset the iOS rating only when the count is small

- Freshness: Current (checked with Apple HIG and Play Console help)
- Evidence: about 6 videos, 2021-05 to 2026-09.
- Why: a reset drops you to zero, which can put people off. With few ratings
  you rebuild fast.
- How:
  - iOS: reset the summary rating when you release a new version. Written
    reviews stay visible.
  - Reset if you have under about 100, or a few hundred at most, after an
    outage or a bad launch. With thousands, keep them and recover (rule 7).
  - Google Play has no reset, so test hard before an Android launch.
    Google's public rating leans on recent ratings, so fixes do show over time.
- Sources: (Optimizing and Managing App Store Reviews, 2021-05);
  (How to Launch an App in 2023 - Live Coaching Call, 2022-10);
  (Indie Success Stories of 2022, 2022-12);
  (Live App Teardowns: App Growth Optimization, 2026-09).

### 20. Report fake, abusive or false reviews

- Freshness: Current
- Evidence: about 6 videos, 2021-05 to 2025-11.
- Why: Apple removed a one-star review claiming the app damaged a phone once
  it was reported. Competitor one-star attacks happen, more in tier 2 and 3 markets.
- How:
  - Use Report a Concern in App Store Connect, or the Play Console equivalent.
  - Say why it is fake or false. Reply calmly in public. Never retaliate.
- Sources: (Optimizing and Managing App Store Reviews, 2021-05);
  (App Store Optimization for Apps Ready to Scale (Part 3/4), 2021-09);
  (6-Figure Exit Within 12 Months, 2024-03);
  ((Part 2/3 - 6 Figure App Exit) Little Known App Growth Strategies for Indie Developers, 2024-04);
  (Black Hat App Growth Strategies You Don't Know (But Your Competitors Might Be Using), 2025-11).

### 21. Ask clearly when you want a written review

- Freshness: Current (deep link checked in Apple docs)
- Evidence: about 6 videos, 2023-04 to 2026-03.
- Why: the system prompt mostly collects stars. Written reviews give detail and
  feed Apple's AI review summaries. Most people only write when very happy or angry.
- How:
  - Say "leave a review" or "write a review", not "leave a comment".
  - Append ?action=write-review to your App Store URL to open the write screen.
    Use it in email blasts, a settings link, or a "Rate us" button.
  - Expect fewer completions than a plain star prompt.
- Sources: (Apple Search Ads 2023 Workshop, 2023-04);
  (How to Transform ANY Business into a Profitable APP Business, 2024-07);
  (Bootstrapping an AI App to $2M ARR, 2024-08);
  (This AI Photo Editing App Makes $500K a Month, 2026-02);
  (How One Validated App Idea Turned Into a $70K/Month App, 2026-03);
  (This Self-Improvement App Might Kill MasterClass: RiseGuide Review (2026), 2026-03).

### 22. Treat ratings as a ranking and conversion signal, not a keyword lever

- Freshness: Current
- Evidence: about 20 videos, 2023-07 to 2026-02.
- Why: on the App Store, recent ratings (about the last 30 days) help decide
  ranks, and more ratings lift conversion on every channel. But Steve has also
  outranked apps with more ratings, so ratings help you hold a spot more than win one.
- How:
  - Push rating volume while scaling paid ads; it lifted extra search traffic.
  - Keep review quality high: Apple's AI summaries sit on the product page
    and shape conversion. App Store reviews are not indexed for search.
  - Do not rely on keywords in reviews (rule 29).
  - Google Play replies: one 2024 guest says naturally mentioning a target
    keyword in some replies still helps. Unproven, and Google bans promotional
    replies. Treat as Check first.
- Sources: (The Comprehensive App Store Optimization Guide for 2023, 2023-07);
  (Building a Super App to Over $2B in Sales, 2023-10);
  (Simplify & Grow Your In-App Subscriptions, 2023-11);
  (Decoding Google Play ASO & UAC: Insider Secrets Revealed!, 2024-04);
  (Meta Ads Unlocked: How to Make Facebook Your Primary Growth Channel, 2024-07);
  (7 New App Store Optimization Tactics to Use in 2025, 2025-04);
  (The Greatest App Growth Hack in the World, 2025-06);
  (App Store Optimization: The Proven ASO Framework for 2026, 2026-02).

### 23. Automate review replies with AI, but supervise it

- Freshness: Current (App Store Connect API checked)
- Evidence: about 5 videos, 2023-07 to 2025-01.
- Why: it handled about 90% of replies, in any language, with no daily work.
  Left alone it promised refunds to every unhappy user.
- How:
  - A scheduled job pulls new reviews from the App Store Connect API, drafts a
    reply with an LLM, and posts it through the review responses endpoint.
    Some ASO tools now do this built in.
  - Test the prompt on 100+ real reviews: positive, negative, English and not.
  - Tell it to promise improvement and support, never refunds.
  - Spot-check every 2 to 3 days and fix bad replies by hand.
  - Apple and Google reply rules still apply (rule 9).
- Sources: (App Store Optimization Made Easy with ChatGPT, 2023-07);
  (Unlocking App Growth with AI: Your Ultimate Guide, 2023-08);
  (Boost Your ASO with AI: ChatGPT, Reviews, and Revenue Tracking, 2023-10);
  (Unlock Your App Growth with AI & Inclusive Marketing, 2025-01).

### 24. Test prompt timing without shipping a new build

- Freshness: Check first (tool names are 2020 to 2023)
- Evidence: about 5 videos, 2020-01 to 2026-01.
- Why: timing is the biggest lever, and release cycles slow testing. Moving a
  client's ask to a behaviour-triggered moment lifted the average from 4.5 to 4.7.
- How:
  - Map the system prompt to a deep link your CRM can fire (Braze, Leanplum, CleverTap).
  - Or control the trigger with remote config so you can switch it off.
  - Split users into segments with different timings; scale the winners.
    Zinio tested about 20 segments over about 5 months, then kept the top 3.
- Sources: (Creative App Engagement Strategies with Zinio's Mirela Cialai, 2020-01);
  (Marketing Budget Allocation for Mobile Apps (Part 2 with Customlytics), 2022-05);
  (All Your App Marketing Questions Answered, 2023-10);
  (BetterSleep Founder on Bootstrapping An App to Over 60M Downloads, 2024-04);
  (App Growth Secrets for 2026 "They" Don't Want You to Know, 2026-01).

### 25. Head off "scam" reviews from refund requests

- Freshness: Check first
- Evidence: 1 video, 2023-12, plus Apple guideline 5.6.4.
- Why: most users do not know only Apple can refund. A damaging review costs
  more than the refund. Apple also counts negative reviews and excessive refund
  requests as signs of low quality.
- How:
  - Keep a template email explaining how to request a refund from Apple.
  - The guest refunded refused cases himself via PayPal and added a one-year
    promo code to pass to a friend. In-app purchase promo codes ended on
    26 March 2026; use offer codes instead.
- Sources: (Indie App Mastery: From Side Project to Full-Time Freedom, 2023-12).

### 26. Dead: gate the prompt by sentiment ("Would you rate us 5 stars?")

- Freshness: Dead
- Old advice: ask "do you love us?" or a 1 to 5 score first; happy users get the
  store prompt, unhappy users get a feedback form. Zinio beat nine years of
  five-star ratings in one month with it.
- Why dead: Google's in-app review rules ban any question before the card,
  including "Do you like the app?" and "Would you rate this app 5 stars".
  Apple's guidelines list "filtered" feedback as manipulation that can get you
  expelled. The channel itself flagged the risk in 2023-10 and 2024-01, yet still
  mentioned it in 2025-08, 2025-11 and 2026-03.
- Use instead: rule 1 timing plus rule 10's separate feedback channel.
- Sources: (Creative App Engagement Strategies with Zinio's Mirela Cialai, 2020-01);
  (Optimizing and Managing App Store Reviews, 2021-05);
  (Marketing Budget Allocation for Mobile Apps (Part 2 with Customlytics), 2022-05);
  (All Your App Marketing Questions Answered, 2023-10);
  (Your App Growth Questions Answered, 2024-01);
  (The App Growth Strategy Behind LightX's 50M+ Installs, 2025-08);
  (This Self-Improvement App Might Kill MasterClass: RiseGuide Review (2026), 2026-03).

### 27. Dead: free lifetime promo plus a rating prompt

- Freshness: Dead
- Old advice (2023-07 to 2025-09): make the lifetime plan free for two days,
  get 5 US ratings so AppAdvice accepts you, list on AppAdvice or Indie App Santa,
  and show the rating prompt straight after the user claims it. It produced
  100 to 1,800 new ratings per campaign. A 2025-08 video also suggested it to
  bury an early one-star review.
- Why dead: from 2025-10 the channel says drop the rating ask from promos because
  Apple warns developers and removes the ratings (rule 12). AppAdvice (Apps Gone
  Free) shut down on 23 January 2026.
- Sources: (The Comprehensive App Store Optimization Guide for 2023, 2023-07);
  (This Growth Hack Generates 100's of REAL App Store Ratings for FREE, 2024-02);
  (Data-Driven App Monetization Strategies for 2025, 2025-05);
  (App Marketing Done Right with Steve P. Young, 2025-08);
  (How to 3X Your App Store Ratings, 2025-09);
  (AppAdvice Shuts Down and The Future of Apps Gone Free Campaigns, 2026-02).

### 28. Dead: bought, swapped or rewarded reviews to seed a listing

- Freshness: Dead
- Old advice: buy keyword-rich reviews after an organic spike (2017), buy 100+
  ratings to lift keywords (2018 test: up 9 to 14 places), review exchange groups
  on Reddit or Facebook (2023-03, 2025-01), a $100 giveaway that needs a review
  screenshot to enter (2020-09), paying for 5 US ratings (2024-07).
- Why dead: the channel now says never (rule 11). Apple and Google policies ban
  it, and Apple removes or blocks well over 100 million fake ratings a year.
- Sources: (4 Dirty Little Secrets of App Store Optimization (ASO), 2017-05);
  (ASO Beginner's Guide, 2017-08);
  (How App Store Reviews Impact Keyword Rankings, 2018-02);
  (Side Hustle App Marketing Strategies, 2020-09);
  (Pre-Launch Strategies That Generated 1M Downloads, 2023-03);
  (Insights From Running $20M in Rewarded User Acquisition Campaigns, 2024-07);
  (From Zero to 5-Figure Exit With One ASO Change, 2025-01).

### 29. Dead: keywords in reviews or replies to lift App Store rankings

- Freshness: Dead
- Old advice: encourage reviews (and write replies) containing target keywords.
  In 2015 one keyword review moved an app from 16 to 4.
- Why dead: the channel found it faded from 2018, and 2023 tests did little.
  A 2025-04 video says App Store reviews are not indexed for search. Apple bans
  marketing in replies. (Google Play replies: see rule 22, Check first.)
- Sources: (App Store Optimization Factors (ASO), 2016-01);
  (How App Store Reviews Impact Rankings, 2018-09);
  (App Store Optimization A/B Testing, 2020-08);
  (Mobile Paywall Personalization & Optimization, 2022-06);
  (Unveiling App Store Optimization (ASO) Secrets and Navigating Ethical Strategies, 2023-09);
  (7 New App Store Optimization Tactics to Use in 2025, 2025-04).

### 30. Dead: organise helpful votes to bury a bad review

- Freshness: Dead
- Old advice: have friends long-press good reviews and mark them Helpful, and
  mark the bad one Not Helpful, because reviews sort by most helpful.
- Why dead: the channel itself calls it gaming the algorithm. Apple guideline
  5.6.3 bans manipulating any part of the store experience, reviews included.
  Recover with rules 7 and 9 instead.
- Sources: (Optimizing and Managing App Store Reviews, 2021-05);
  (How to Sell Your App and Score an EXIT, 2021-12);
  (All Your ASO Questions Answered, 2024-01);
  (Affordable way to get rid of bad reviews: What Apple Doesn't Want You To Know!, 2024-03);
  (Black Hat App Growth Strategies You Don't Know (But Your Competitors Might Be Using), 2025-11).

### 31. Dead: ask after every update because ratings reset per version

- Freshness: Dead
- Old advice: push loyal users for a review after each release, and delay
  updates to protect your rating.
- Why dead: since iOS 11 (2017) ratings carry over; reset is optional (rule 19).
  Custom push-to-store asks also lose to the system prompt (rule 2).
- Sources: (Advanced App Store Optimization (ASO) Strategies to Double Your Downloads, 2016-10);
  (The Biggest App Store Optimization Changes in iOS 11, 2017-07).

### 32. Dead: "Google Play shows reviews worldwide, so one market is enough"

- Freshness: Dead
- Old advice: iOS ratings are per country but Google Play pools them globally,
  so cheap-country installs build Play social proof.
- Why dead: Google said in August 2021 that phone users would see ratings from
  their own country from November 2021, and device-type ratings from 2022.
- Sources: (App Store Optimization Live with Steve P. Young, 2020-08);
  (App Retention Strategies From The Miracle Morning App, 2023-10).

---

## 2. Benchmarks and numbers

Channel figures are anecdotes from the hosts and guests, not audited data.

### How many users rate

- About 1% of downloads rate when asked early (many videos, 2023-01 to 2025-11).
- 1% to 4% leave a rating; 95% to 99% decline (Your App Growth Questions Answered, 2024-01).
- 1% to 5% of organic downloads is a safe ratings ratio (Fall in Love with These App Marketing Strategies, 2025-02).
- Best case after a post-trial prompt: 4.5% of downloads (How to 3X Your App Store Ratings, 2025-09).
- Engaged-only asking: about 0.1% to 0.5%, so 10 to 50 reviews per 10,000 downloads (AppAdvice Shuts Down..., 2026-02).
- 50 reviews from 5,000 downloads with an ask after the onboarding aha (App Growth Roadmap..., 2025-12).
- Car Snap: 5 reviews from about 3,000 downloads (Niche AI App Teardown & Growth Coaching, 2025-07).
- Imaginary: about 4,000 reviews from 200,000 downloads at 4.7 (How to Increase In-App Purchase Conversion Rates, 2019-08).
- Direct LinkedIn asks: about 10% vs about 1% for a prompt (Ex-Lyft Designer's Secrets..., 2024-10).
- DPR: single digits excellent, 128 terrible (The Comprehensive App Store Optimization Guide for 2023, 2023-07).

### Timing results

- Client, third open to after trial start: 50 to 70 ratings a month at 4.3 became nearly 400 at 4.5; 1% to 4.5% per download (How to 3X Your App Store Ratings, 2025-09).
- Similar post-trial client figures in other videos: 73 to 391 a month, 1.4% to about 3.3x (How to Instantly 2X Your App Store Ratings, 2023-05); 50 to about 400, 1.4% to 4.4%, average later settling at 4.3 to 4.4 (All Your ASO Questions Answered, 2024-01).
- NFC app, prompt after the onboarding paywall: five-star ratings 32 then 51 then 300+ a month; average 4.2 to 4.5+ (ASO + App Growth for 2023, 2023-03).
- Miracle Morning: no prompt for a year after an 18,000-download launch; prompt switched on, 4.3 to 4.9 in a month; trial-start prompt 4.5 to about 4.7 with 4x ratings (How to Transform ANY Business..., 2024-07).
- 21 Moves: about 10 reviews a week to about 50 to 55 five-star ratings a day; about 53,000 US ratings (Bootstrapping a Puzzle App to 10M+ Installs, 2025-03; Copy This Product-Led Growth Strategy, 2025-04).
- Free credits claimed then prompt: about 300 to about 600 reviews a month; 4.5 to 4.7 in a month (The Paywall Strategy That Increased Conversions by 56%, 2026-07).
- Behaviour-triggered ask: average 4.5 to 4.7 (App Growth Secrets for 2026..., 2026-01).
- Zinio: 2.1 to 4.5 (later about 4.8) stars; about 20 segments over about 5 months; more five-star ratings in one month than in nine years (Creative App Engagement Strategies with Zinio's Mirela Cialai, 2020-01; Is App Store Optimization (ASO) Dead?, 2020-02).
- Water Llama: animated, on-brand ask doubled ratings (Indie iOS Developer Success Story - Water Tracker App, 2021-03).
- Native prompt doubled client ratings (Is App Store Optimization (ASO) Dead?, 2020-02).

### Retention behind "second open"

- About 25% of first-time users return for a second open (several videos, 2022-02 to 2023-05).
- About 26% return on day 1, Adjust data (How to 3X Your App Store Ratings, 2025-09).
- AppsFlyer 2019: day 1 28%, day 7 10% Android and 11% iOS, day 30 about 4% to 4.5% (5 Beginner App Store Optimization Mistakes, 2020-07).

### Rating thresholds

- About two-thirds of users check the rating before installing; 3 stars can lose up to half of installs, 1 to 2 stars up to 90% (App Store Optimization for Apps Ready to Scale (Part 3/4), 2021-09).
- Below about 3.5 stars people stop downloading (Marketing Budget Allocation... Customlytics, 2022-05).
- 4.0 is the psychological floor (Stop Burning Cash..., 2024-03; Most Apps Get Freemium Wrong..., 2026-02).
- 3.2 bad, 4.1 to 4.2 good, 4.5+ top (ASO + App Growth for 2023, 2023-03).
- Target 4.2+, paid apps rate harsher (Simple Ways to Increase Your Mobile Game Retention & Revenue, 2021-06).
- Buyers want at least 4 stars (The Million-Dollar Exit Strategy for App Founders, 2025-08); about 4.5 before selling (7-Figure App Exit: How It Happened & What He Did Next, 2024-06).
- Google Play: keep above 4.0, ideally 4.5 (Optimizing and Managing App Store Reviews, 2021-05); 4.5+ and near-zero crashes for free featuring (How to Use Ads to Grow Apps, 2022-07).
- 2017 averages: Android top 240 per category 4.16; iOS top 150 3.81; 86% of Play ratings were 4 or 5 stars (Insights on the Future of App Marketing with John Koetsier, 2017-05).
- Counter-examples: a 1.5-star app ranked first in utilities; a 4.1 app still first for a keyword (The $7,500 App Store Optimization Framework, 2023-01). 4.2 from 3,400 ratings performs well (Indie Success Stories of 2022, 2022-12).

### Rating counts

- About 100 ratings to look credible and before paid ads (Common Mistakes That Apps Make While Considering Viral Flows, 2021-12; How to Get Your First Subscribers..., 2024-11; The Greatest App Growth Hack in the World, 2025-06).
- Ads perform better at 100 to 1,000 ratings than at 1 to 5 (App Store Optimization AMA for 2025, 2024-11).
- Milestones 100 then 1,000 (How to 3X Your App Store Ratings, 2025-09); about 1,000 to look established in search (6-Figure Exit Within 12 Months, 2024-03).
- 500 to 1,000 Apple reviews before the algorithm sends traffic (Ex-Lyft Designer's Secrets..., 2024-10).
- About 150 initial ratings for a new app (How to Instantly 2X Your App Store Ratings, 2023-05).
- Aim for about 5,000 ratings at scale (App Marketing Live - Analytics & Retention, 2020-09).
- App Store ranking weighs about the last 30 days of new ratings (The Comprehensive App Store Optimization Guide for 2023, 2023-07).
- Apps have made $1,000 with only 5 or 6 reviews (How to Make Your App Idea a Success in 2025, 2025-04).
- 1,000 reviews including 200 bad ones is fine; zero reviews means nobody finds you (Bad Reviews Are OKAY!!, 2024-04, short).

### Enforcement and removals

- Bought ratings: about 60% vanished from one client's console; most gone within about 6 months; a jump from 2.2 to 4.9 with no release draws attention (Black Hat ASO 2022, 2022-05).
- Apple removed 143 million+ fraudulent ratings and reviews in 2024 (quoted in Black Hat App Growth Strategies..., 2025-11; confirmed by Apple newsroom, May 2025).
- Apple blocked close to 195 million fraudulent ratings and reviews in 2025, out of 1.3 billion processed (Apple newsroom, May 2026).
- Promo campaign: 60,000 downloads, about 600 ratings, about 100 removed (App Growth Secrets for 2026..., 2026-01).
- All 100 reviews from one free campaign removed in January 2026 (AppAdvice Shuts Down..., 2026-02).

### Old promo results (tactic now Dead, figures for context only)

- $150 lifetime made free: about 12,000 downloads, 150 ratings (118 five-star, 14 one-star), 4.5 average, about $1,000 revenue (2023-07 to 2024-02 videos).
- AI note app: 106,000 downloads, 800 new ratings (200 US, 600 worldwide) at 4.8; $7,000 first month (2024-06 to 2025-10 videos).
- Same campaign elsewhere quoted as 1,800 new ratings (Do app advice campaigns work?, 2024-04).
- Links: about 700 new ratings; US count about 50 to about 200 (100K Downloads TWICE & $4K Revenue in 2 Months..., 2025-09).

### Platform limits (checked 2026-11-18)

- Apple system prompt: max 3 times in 365 days per user; if the user already
  rated, only for a new version and after 365 days (Apple StoreKit docs).
- Apple HIG: at least 1 to 2 weeks between asks.
- Google Play in-app review: undisclosed time-bound quota; calls within
  about a month may show nothing (Android developer docs).
- Google Play new ratings are held about 24 hours before going public (Play Console help).
- App Store review responses can take up to 24 hours to appear (App Store Connect help).

---

## 3. Tools

Status as of 2026-11-18 unless stated.

- Apple system review prompt: SKStoreReviewController (mentioned 2017-10 to 2024-07); now RequestReviewAction and AppStore.requestReview(in:) in StoreKit. Current.
- App Store write-review link: product URL plus ?action=write-review (2024-07). Documented by Apple. Current.
- Google Play In-App Review API (2022-05). Current.
- App Store Connect, Ratings and Reviews: reply, filter by most critical, Report a Concern, reset summary rating (2019-03, 2024-03). Current.
- Google Play Console, Reviews: replies, saved replies, Updated Ratings report (2019-03, 2020-08). Current.
- App Store Connect API: customer reviews and review responses endpoints, for automated replies (2023-08, 2023-10). Current.
- ChatGPT or OpenAI API: draft and auto-post review replies, analyse review themes (2023-07 to 2025-01). Current.
- AppFollow: one dashboard for both stores, auto-replies, tags, Slack, Freshdesk and Helpshift links, "average rating by reviews" metric (2017-11, 2019-03, 2021-05). Check first.
- Appfigures: DPR column, Keyword Inspector with new ratings per app (2023-07, 2023-08). Check first.
- Helpshift: in-app feedback SDK and feedback bot that rates resolved chats (2022-05 to 2022-09). Check first. Its rating-routing feature is review gating (rule 26).
- Braze, Leanplum, CleverTap: fire the review prompt by deep link from CRM messages (2022-05). Check first.
- Remote config: switch prompt placement without a release (2023-10). Current.
- Storyly: in-app stories used as a pre-prompt (2021-09). Check first; pre-question use is Dead.
- Crisp (free plan) and WhatsApp links: in-app chat to catch complaints (2024-09). Check first.
- Calendly: "give feedback" call booking (2025-03, 2025-04). Current.
- Android vitals: crash and ANR monitoring that protects Play ratings (2024-04). Current.
- AppsFlyer and Adjust retention benchmarks (2020-07, 2025-09). Check first for current figures.
- BetaTesting (about $50 to $60) and UserTesting: early feedback testers (2020-09). Check first.
- LinkedIn: personal review requests to your network (2024-10). Current, within rule 18 limits.
- Apple Ads (named Apple Search Ads until 14 April 2025): needs ratings to deliver well (2023-04 to 2026-10). Current.
- App Annie: review mining (2017 to 2021). Rebranded data.ai, now part of Sensor Tower (check first).
- AppAdvice / Apps Gone Free: deal listings needing 5 US ratings (2017 to 2025). Dead: shut down 23 January 2026.
- Indie App Santa: deal promotion site linked to App Masters (2024-11 to 2026-01). Usable for promos, but rating asks during promos are Dead (rule 12).
- Reddit r/iosapps and review-exchange groups (2023-03, 2025-01, 2025-09): exchanges are Dead (rule 28).
- BestReviewApp: paid review seller (2017-08). Dead.
- Mobile Action: ASO tool used in 2018 ranking tests (2018-09). Check first.
- Customlytics white paper on happy-moment flows (2022-05). Check first; its gating step is Dead.

---

## 4. Freshness

### Summary

- Current: 19 rules (1 to 14, 19 to 23).
- Check first: 6 rules (15 to 18, 24, 25). The Google Play reply keyword point inside rule 22 is also Check first.
- Dead: 7 rules (26 to 32).

### Platform checks (done 2026-11-18)

- Apple Human Interface Guidelines, Ratings and reviews (change log last entry
  12 Sep 2023): ask only after engagement; avoid first launch and onboarding;
  do not interrupt; 1 to 2 weeks between asks; prefer the system prompt, limited
  to 3 per app per 365 days; weigh resets carefully.
  Effect: backs rules 1 to 4 and 19. Contradicts onboarding asks, so rule 16 is Check first.
- Apple StoreKit RequestReviewAction docs: 3 per 365 days if not yet rated; if
  rated, only for a new version after 365 days; do not call from a button; a
  write-review link in settings is allowed. Backs rules 2 and 21.
- Apple App Review Guidelines (last updated 16 Oct 2026):
  - 5.6.1: use the provided API; custom review prompts disallowed; replies must
    not include personal info, spam or marketing.
  - 3.2.2(x): must not force users to rate or review to access the app.
  - Section 3 intro: paid, incentivised, filtered or fake feedback can lead to
    expulsion from the developer programme.
  - 5.6.3: manipulating reviews, charts or search is not permitted.
  - 5.6.4: negative reviews and excessive refund requests signal low quality.
  Effect: backs rules 9, 11, 25; makes rules 26, 28, 29, 30 Dead.
- Apple "Ratings, reviews, and responses" page: reset with a new version,
  written reviews stay; reviewers are notified of replies and can update;
  customer reviews may be used in marketing only with the reviewer's permission.
  Effect: backs rules 9 and 19; adds the permission check to rule 17.
- App Store Connect API: customer review and review response endpoints exist;
  responses can take up to 24 hours. Backs rule 23.
- Apple AI review summaries: launched with iOS 18.4 in March 2025, refreshed at
  least weekly (press coverage and Apple's machine learning blog, April 2025). Backs rule 22.
- Apple fraud reports: 143 million+ ratings and reviews removed in 2024 (May 2025);
  close to 195 million blocked in 2025 (May 2026). Backs rules 11 and 28.
- Apple Search Ads renamed Apple Ads on 14 April 2025. Older videos use the old name.
- In-app purchase promo codes: no new codes after 26 March 2026; offer codes
  replace them; app download promo codes remain. Updates rule 25.
- AppAdvice (Apps Gone Free) shut down 23 January 2026 (deal forum and Apple
  community reports; no official statement found). Backs rule 27.
- Google Play In-App Review API docs: ask after enough experience; no questions
  before or while showing the card (opinion or "rate 5 stars"); no overlays or
  changes to the card; undisclosed quota; never trigger from a button.
  Effect: backs rules 1, 2, 3; makes rule 26 Dead; adds checks to rule 17.
- Google Play Console help: public rating based on most recent ratings; ratings
  do not restart with new versions; one reply per review; users notified by push
  and email and can update; replies must not promote or solicit; breaches can
  suspend the account. Backs rules 9 and 19; keeps the Play reply keyword idea Check first.
- Google Play policy: incentivised ratings are a violation (example: a discount
  for a high rating). Backs rule 11.
- Google Android Developers blog, August 2021: ratings by country for phone users
  from November 2021, by device type from early 2022. Makes rule 32 Dead.

### Not verified (treat as channel reports only)

- Apple removing ratings left in onboarding by users who then delete the app (2025-04).
- Apple warnings about prompts placed straight after the paywall (2025-10, 2026-02).
- Apple rejecting or no longer rejecting onboarding asks (2026-09, 2026-10, about 2026-11).
- Google Play search filters that hide apps under 4.0 or 4.5 (2021-05).
- A minimum of 5 ratings before the App Store shows an average (2017-10).
- What decides featured reviews: helpful votes, length, latest version, developer reply (AppFollow research, 2021-05).

### Where the channel changed its mind

- Buying reviews: a black-hat option (2017 to 2020), then never (2021 onwards). Newest kept: rule 11.
- Keywords in reviews: worked (2015 to 2018), then faded (2018 to 2025). Newest kept: rule 29 Dead.
- First-session asks: never (2019 to 2022), then encouraged (2022-12 to 2025),
  then risky (late 2025 to 2026). Newest kept: rule 16 Check first.
- Post-paywall asks: the top tactic (2023 to 2025), then warnings (2025-10 to 2026-02),
  still listed as an option (2026-07). Newest kept: rule 15 Check first.
- Promo plus rating ask: the "greatest growth hack" (2023 to 2025-09), then
  drop the ask (2025-10 onwards). Newest kept: rule 12, old view rule 27 Dead.
- Sentiment gating: recommended (2019 to 2022), flagged as risky (2023-10, 2024-01),
  still mentioned (2025 to 2026). Platform rules decide it: rule 26 Dead.
- Count vs average: count matters more (2022 to 2023); from 2025-04, volume to
  about 100, then the average matters more. Both kept in rules 5 and 16.

---

## 5. Review checklist

Score each yes or no. Drawn only from Current or checked rules.

1. Does the app ask through the system prompt (StoreKit or Play In-App Review API), not a custom store redirect?
2. Is the ask fired right after a defined win moment (core action completed)?
3. Is the ask absent from first launch, the first screen, mid-task, and right after an ad, a declined paywall or an error?
4. Is there a fallback trigger on the second or third open, with at least 1 to 2 weeks between asks?
5. Is the ask free of any pre-question, sentiment gate, reward or discount?
6. Is the ask switched off for users arriving through a free or $0 promotion?
7. Is there an always-available in-app feedback or support channel, separate from the ask?
8. Is the average rating 4.0 or higher in each key country?
9. Does the main market have about 100 ratings or more before paid ads are scaled?
10. Are new ratings per download tracked monthly by country, at about 1% or better?
11. Are 1 and 2 star reviews read, grouped and fixed before each release?
12. Are critical reviews answered with specific, non-promotional replies that invite an updated rating after a fix?
13. Does any permanent "Rate us" button open the store review page rather than call the prompt API?
14. Are fake or false reviews reported, with no organised helpful-vote campaigns?
15. If there is a hard paywall, does onboarding explain the trial so users do not feel misled about "free"?
