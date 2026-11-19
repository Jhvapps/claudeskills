# Metrics and analytics

Scope: KPIs, funnels, cohorts, LTV, CAC, payback, ROAS,
attribution, MMPs, SKAN and AdAttributionKit, ATT,
dashboards and benchmarks.

Built from the App Masters channel:
- 1,240 items filed under "metrics" from 447 videos.
- About 440 related items filed under other topics
  (Meta ads, Apple Ads, paywalls, onboarding, retention).
- 509 videos in total, uploaded July 2014 to November 2026.
- Freshness checked on 18 November 2026.

How to read it:
- "Evidence" counts distinct videos that repeat the idea.
  Counts come from keyword matching, so treat them as approximate.
- "Last 2y" means uploads since November 2024.
- Sources are (video title, YYYY-MM). Emojis and hashtags
  are stripped from titles.
- Labels: Current, Check first, Dead. Full reasoning is in
  section 4.

---

## 1. The rules

### R1. Run the app as a funnel equation and fix the weakest step first
Label: Current.
Evidence: about 165 videos, 2014 to 2026, 50 in the last 2y.

Why:
- Revenue is traffic x conversion x value, minus churn.
- Fixing the weakest step moves revenue most.
- Small gains compound across steps.

How:
1. Write the equation: daily downloads x install-to-trial
   x trial-to-paid x average price or LTV, minus churn.
2. Fill it with your own numbers: store consoles for
   downloads, your subscription platform for trials and payers.
3. Compare each step with R2 and pick the biggest gap.
4. Change one lever, re-measure, then find the next
   bottleneck. It moves after each fix.
5. A 10% lift at every step adds about a third to revenue.
6. If downloads are tiny, fix distribution first: get to
   about 15 to 25 downloads a day before conversion work.
   About 100 a day can support a six-figure app.
7. Diagnose by stage: weak install-to-trial is mostly a
   marketing or problem-size issue. Weak trial-to-paid is
   mostly a product issue.

Sources:
- (He Built 46+ Apps. Then He Did This to Get to $10K MRR., 2026-11)
- (This Founder Shows How He Multiple $1M+ ARR Products, 2026-03)
- (Fall in Love with These App Marketing Strategies, 2025-02)
- (Breaking the Money Taboo: Real Talk on App Store Revenue, 2024-08)
- (App Monetization Masterclass, 2023-05)
- (3X Your App Valuation With These Tiny Optimizations, 2023-01)
- (What's a Good Trial Conversion Rate? (The App Marketing Sales Funnel), 2022-04)

### R2. Benchmark every funnel step against apps with your business model
Label: Current.
Evidence: about 106 videos, 2020 to 2026, 37 in the last 2y.

Why:
- It shows which step is broken before you rebuild anything.

How:
1. Install to trial: 5 to 10% is normal, 10%+ is great,
   20%+ is rare. A hard paywall should clear 10%.
2. Trial to paid: 30 to 40% is normal. Under 30% points
   at the product. 50 to 60% is the best seen.
3. Install to paid: about 2% average. RevenueCat's iOS
   median is 2.6% by day 35. 5% is top tier. Niche
   hard-paywall apps reach 10 to 20%.
4. Before Meta ads, hit at least 5 to 10% install-to-trial,
   over 30% trial-to-paid and 2% install-to-paid.
5. Read the two trial rates together. Freemium apps start
   fewer trials but convert more of them.
6. Split by traffic source before you call the paywall
   broken. Warm organic traffic converts better than cold ads.
7. Expect buying to happen early: 60 to 80% of buyers buy
   during onboarding, most on day one.
8. Keep testing to add 0.2 to 1 point of install-to-paid
   each month.

Sources:
- (Before You Spend $1 on Meta Ads, Watch This, 2026-10)
- (B2B Strategies for a B2C App, 2026-09)
- (App Development AMA: Everything You Need to Know About Growth, 2026-08)
- (How He 3X’d Install-to-Paid in a Niche Fitness App Category, 2026-05)
- (Subscription App Growth Is Getting Brutal (RevenueCat Data Explained), 2026-03)
- (From The Big Bang Theory to App Founder, 2025-10)
- (Ask Me Anything, 2024-06)
- (Try These A/B Tests to Increase Your Subscriptions (APS SF 2023), 2023-10)

### R3. Work out break-even from revenue per install and set your bid ceiling from it
Label: Current.
Evidence: about 61 videos, 2017 to 2026, 18 in the last 2y.

Why:
- The most you can pay per install, trial or subscriber
  comes straight from what each one earns.

How:
1. Revenue per install (RPI) = proceeds after store fees
   / installs, for the same period.
2. Build a break-even sheet: revenue per download, per trial
   and per subscriber. Example: $0.90, $9.50 and $26.50, so
   Meta trials under about $8 are profitable.
3. Turn cost per trial into true CAC: cost per trial divided
   by trial-to-paid. Example: $50 / 25% = $200.
4. Set CPI and CPA targets at or below RPI. For Apple Ads Max
   Conversions, start the target CPA at break-even RPI, or
   $3 to $4 if you are new.
5. Do not scale paid until RPI is about $3 or more (2026
   view). Below that, fix onboarding, pricing or ASO first.
6. Check category RPI before you build. Health and fitness,
   education and business are high. Photo and video is about
   $1.52, shopping about $0.58.
7. If bootstrapped, use RPI rather than a long LTV.

Sources:
- (From Weekend Project to $61K, 2026-11)
- (Copy Our $85,000/Month Apple Ads Strategy, 2026-06)
- (ASO-First Vibe Coding - Stop Building Apps Nobody Buys, 2026-06)
- (The App Distribution & Monetization Trends in 2026, 2026-05)
- (App Marketing Beyond ASO (Live Coaching Call), 2025-11)
- (Fall in Love with These App Marketing Strategies, 2025-02)
- (Grow Your App with Community-Led Social Media, 2025-02)
- (How to Calculate & Increase Lifetime Value, 2022-09)

Old view: $1 per download was enough to buy users. Dead (D2).

### R4. Set a payback window you can fund and a ROAS rule per channel
Label: Current.
Evidence: about 87 videos, 2017 to 2026, 40 in the last 2y.

Why:
- Profit on paper is not enough. You must survive until
  spend comes back, and returns fall as you scale.

How:
1. Pick the window from your cash. Example rule: every $1
   must return $1.20 within three months (120% ROAS at day
   90) before you scale a keyword or campaign.
2. Start a new channel near break-even (100% ROAS). Treat
   early losses as paid research, with a deadline: one month
   to show a path to payback within a year.
3. Keep scaling while each $1 returns more than $1. Stop the
   moment it does not. Mature channels should return 2 to 3x.
4. Track each campaign's break-even day: the day cumulative
   LTV per user crosses CPI.
5. Use month-zero or day-one ROAS as the leading signal.
   With a 7-day trial, read day-8 ROAS.
6. Manage to net payback per cohort, including creative and
   other direct costs, not to CAC alone.
7. Annual plans hide the truth until first renewal. Write
   down renewal assumptions and revisit them.
8. Check payback as well as LTV:CAC. A 5x ratio with a
   5-year payback cannot be funded. Accept about 1:1 while
   scaling and aim for 2 to 3x long term if bootstrapped.
9. Decide first whether you are a cash-flow business or a
   venture-scale one. Only the second can run at a loss.
10. Scale in steps and watch where CAC breaks. More spend
    raises CPI.

Sources:
- (How a Full-Time Teacher Built a Nearly $1M App Business, 2026-10)
- (How He Built an $800K ARR App Using Simple Strategies, 2026-09)
- ($140K MRR Niche Dating App in Just 6 Months, 2026-08)
- (This Founder Shows How He Multiple $1M+ ARR Products, 2026-03)
- (How a Solo Founder Built a $30K/Month App with 5.2M Installs, 2026-01)
- (This Guy Made $1M ARR Using No-Code Tools, 2025-09)
- (Advanced UA Analytics for Exponential App Growth, 2024-08)
- (Stop Burning Cash: Tips to Optimize Your Paid Marketing Budget, 2024-03)
- (7-Figure App Exit: A Guide to Selling Your App, 2023-05)
- (5 Key Metrics to a Consumer Subscription Service, 2022-11)

### R5. Never trust one platform's numbers: cross-check, then judge on blended totals
Label: Current.
Evidence: about 69 videos, 2014 to 2026, 18 in the last 2y.

Why:
- Ad platforms under- or over-report.
- Paid ads also lift organic search and brand installs that
  no dashboard credits.

How:
1. Each month, compare each platform's claimed installs with
   App Store Connect downloads by source type and app referrer.
2. Use your own backend or subscription platform as the
   revenue truth. Measure trial-to-paid there, not in Meta.
3. Run the top-level test weekly: total marketing spend
   against total revenue (blended CAC and blended CPI).
4. Count the organic and branded search lift while paid runs.
5. Never mix metrics from different sources in one sum.
   Compare CPAs only when windows match (a 28-day view is not
   a 12-hour click).
6. An "App Store search" spike may really be a social post.
   Check before you credit ASO.
7. Expect the gap to vary: Meta reported only 40 to 60% of
   real installs in 2024 and 2025 cases. A 2026 setup on the
   Meta SDK showed a 15 to 20% gap.

Sources:
- (How He Built an $800K ARR App Using Simple Strategies, 2026-09)
- (Live App Growth Coaching: Scaling Apps in 2026, 2026-05)
- (If You’re Running Paid App Ads, You NEED to Watch This, 2025-12)
- (App Marketing Beyond ASO (Live Coaching Call), 2025-11)
- (App Marketing On A Budget: My Proven $0 To $10k Strategy (2025), 2025-08)
- (Profitable Meta Ads with a $1,200 Monthly Budget, 2025-01)
- (Meta Ads Unlocked: How to Make Facebook Your Primary Growth Channel, 2024-07)
- (To Increase App Subscriptions You Need to Look At This Data with Lior Barak, 2019-10)

### R6. Match your attribution stack to your stage
Label: Current.
Evidence: about 91 videos, 2019 to 2026, 23 in the last 2y.

Why:
- MMPs cost money and set-up time. With one or two channels,
  platform SDKs and store data answer the question.

How:
1. Add one paid channel at a time and use that platform's
   own tracking: Meta SDK for Meta, Firebase for Google Ads,
   Apple Ads attribution passed into RevenueCat or Adapty.
2. Use App Store Connect, custom product pages and your
   subscription platform for the rest.
3. Add an MMP when you run several networks, need Android
   coverage or web plus app, or spend reaches roughly $10k
   to $15k a month. AppsFlyer was the 2025 pick.
4. Choose an MMP for reporting depth and support, not price.
   Avoid long contracts until install volume is steady.
5. Track core events in the MMP (registration, trial start,
   purchase) and send them back to the ad networks.
6. An MMP will not fix attribution alone. Standardise links
   and naming first (R21).

Sources:
- (How He Built an $800K ARR App Using Simple Strategies, 2026-09)
- (App Development AMA: Everything You Need to Know About Growth, 2026-08)
- (Copy Our $85,000/Month Apple Ads Strategy, 2026-06)
- (App Growth Roadmap: Which Marketing Channels Work at Each Stage, 2025-12)
- (This Founder Bootstrapped to $200K/month in a Competitive Market, 2025-10)
- (App Marketing Done Right with Steve P. Young, 2025-08)
- (Lessons From Spending $20M on Ads, 2024-01)
- (How to Build A Marketing Infrastructure That Scales Your Business Rapidly, 2022-10)

Old view: install an MMP before any paid spend. Dead (D1).

### R7. Instrument analytics before you drive any traffic
Label: Current.
Evidence: about 81 videos, 2014 to 2026, 13 in the last 2y.

Why:
- Without events you cannot see where users drop.
- History you did not record is gone for good.

How:
1. Write an event plan while you design: every onboarding
   screen, paywall view, key button (views versus taps), aha
   event, trial start and purchase, with properties.
2. Ship V1 with a product analytics tool (Firebase is free to
   start; Mixpanel, Amplitude or PostHog) and a subscription
   platform (RevenueCat or Adapty).
3. Keep events the same on iOS and Android. Reuse one event
   with properties instead of many near-duplicates.
4. Check raw event logs or debug views before you trust a
   dashboard.
5. Add session recordings (PostHog, Microsoft Clarity,
   Smartlook) and watch some every day.
6. Keep 12 to 24 months of data. Buyers ask for it at exit.

Sources:
- (How SocialAI Became a Viral Phenomenon, 2024-11)
- (5 Features You MUST HAVE In Your Minimum Viable Product (MVP), 2024-09)
- ($400,000 in Sales in 7 Months on Upwork Using AI, 2024-07)
- ((Part 3/3 - 6 Figure App Exit) Strategies to sell your cash-generating app, 2024-05)
- (Unlocking Early Stage Mobile App Growth, 2023-06)
- (The Mobile Growth Stack, 2022-11)
- (Flurry: The Key Metrics You Should Be Tracking in Your Mobile App, 2014-07)

### R8. Read LTV by install cohort as a cumulative curve
Label: Current.
Evidence: about 75 videos, 2014 to 2026, 20 in the last 2y.

Why:
- Aggregate churn and blended LTV hide whether new cohorts
  are getting better or worse.

How:
1. Group users by install date (day, week or month). Their
   revenue only ever adds to that cohort.
2. Plot cumulative revenue per user at D1, D7 and D30, then
   D60, D90, D180 and D365.
3. Pick the read-out day by how fast users churn.
   Subscription apps can read D1, D3 and D7.
4. Project long-term LTV from early points, for example a
   power curve fitted to 30 days. Cut the projection where
   the curve flattens. Stay conservative.
5. Turn the projection into early targets. One example: 21%
   of D365 LTV by D7 and 36% by D30.
6. Wait for at least 500, ideally 1,000 users per cohort
   before you project.
7. In RevenueCat, set the LTV window to how long you can wait
   (30 days first, then 12 to 24 months).
8. Compare monthly cohorts to find what changed. Judge price
   tests on 6 to 12 months of cohort revenue.

Sources:
- (Are You Ignoring These RevenueCat Features? (Stop Losing Money), 2026-08)
- (How to Build an App Studio by Buying Apps [The Wall Street Playbook], 2026-04)
- (How He Scaled a Social App to $100K MRR & a 7-Figure Exit, 2025-03)
- (Profitable Meta Ads with a $1,200 Monthly Budget, 2025-01)
- (Advanced UA Analytics for Exponential App Growth, 2024-08)
- (How to Calculate & Increase Lifetime Value, 2022-09)
- (How to Project LTV, Downloads & Cash Flow, 2020-08)
- (How to Calculate Mobile Lifetime Value (LTV) Without a Lifetime of Data, 2019-08)

### R9. Benchmark against the right peers and read the methodology
Label: Current.
Evidence: named benchmark sources in about 26 videos,
2015 to 2026, 15 in the last 2y.

Why:
- A benchmark only helps if the apps behind it share your
  model, category, country and traffic.

How:
1. RevenueCat State of Subscription Apps: funnel, RPI and
   renewal by category. Read how each metric is defined.
   The 2026 edition covers about 115,000 apps and leaves out
   the smallest earners.
2. AppsFlyer Benchmarks (free): D1, D7 and D30 retention, CPI
   by category and media type, iOS versus Android spend,
   country mix and IPM. Updated quarterly.
3. App Store Connect peer group benchmarks: retention and
   conversion. Since March 2026 they include download-to-paid
   and proceeds per download.
4. Compare hard paywall with hard paywall, freemium with
   freemium.
5. If you are at or above benchmark, put the effort into
   more downloads instead.
6. Also compare with your own past. A long trend beats one
   snapshot.
7. Expect a power law: the top apps grow fast and the median
   barely moves.

Sources:
- (Before You Spend $1 on Meta Ads, Watch This, 2026-10)
- (Subscription App Growth Is Getting Brutal (RevenueCat Data Explained), 2026-03)
- (The Experiments That Made Hily a 40M+ User App, 2026-01)
- (Bookmark This Tool To See How Are Ads & Apps Compare, 2025-10)
- (7 New App Store Optimization Tactics to Use in 2025, 2025-04)
- (The Dark Secret Behind a 7-Figure EXIT!, 2024-04)
- (Copy This $6M App Monetization Strategy, 2023-06)

### R10. Track retention, renewals and new versus renewal revenue
Label: Current.
Evidence: about 131 videos mention retention, renewal or
churn, 2014 to 2026, 28 in the last 2y.

Why:
- Retention is the lagging proof of product fit.
- Renewals make cohorts stack up.
- New revenue shows whether growth is still arriving.

How:
1. Watch D1, D7 and D30 against your category. Games should
   also watch D90 and D180.
2. For subscriptions, track active subscriptions, renewal
   rate and trial cancellations. Annual renewal of about 23%
   is typical, 40% a good target, 50 to 60% strong.
3. Split revenue by transaction type. Keep new revenue
   growing faster than renewals, and new activations above
   churn (at least 1:1).
4. A high renewal share is a sign of a product worth scaling.
5. Model monthly plans on short lives (about 3 to 3.5
   months) until your own data says otherwise.
6. Measure free-promotion users as their own cohort. They
   retain worse than organic users.
7. For non-games, lean on MAU over DAU. DAU/MAU is an early
   fit signal while retention catches up.

Sources:
- (Are You Ignoring These RevenueCat Features? (Stop Losing Money), 2026-08)
- (56% More Trials With This One Change, 2026-06)
- (App Monetization: Paywalls, Pricing & Revenue Growth Strategies, 2026-02)
- (The Growth Formula Nobody Talks About: Retention + ARPU Beats Acquisition, 2025-10)
- (From Bootstrapped to Millions with STRETCHIT Founder, 2024-06)
- (How to Reduce Churn & Increase Customer Retention, 2023-09)
- (7-Figure App Exit: A Guide to Selling Your App, 2023-05)
- (How to Sell Your Subscription App, 2023-04)

### R11. Ask "How did you hear about us?" in onboarding
Label: Current.
Evidence: 23 videos, 2020 to 2026, 17 in the last 2y.

Why:
- Free attribution that also catches word of mouth,
  creators, podcasts and AI assistants that SDKs miss.

How:
1. Ask it before registration, or as the last optional
   question before the paywall. Not after the paywall.
2. List your real channels (App Store search, each social
   platform, a friend, TV, podcast, a professional). Shuffle
   the order. Allow optional free text.
3. Store answers as user properties and compare conversion
   by answer.
4. Use answers as a check on ad data, not as exact truth.

Sources:
- (He Built 46+ Apps. Then He Did This to Get to $10K MRR., 2026-11)
- (From Weekend Project to $61K, 2026-11)
- (The Paywall Strategy That Increased Conversions by 56%, 2026-07)
- (MAU Vegas 2026 Debrief: AI, Growth & What Actually Worked, 2026-05)
- (This Sleep Sounds App Makes $800K a Month (Copy Their Onboarding), 2026-04)
- (App Growth Secrets for 2026 “They” Don’t Want You to Know, 2026-01)
- (App Marketing Beyond ASO (Live Coaching Call), 2025-11)
- (Profitable Meta Ads with a $1,200 Monthly Budget, 2025-01)

Old placement after the paywall: Dead (D5).

### R12. Measure incrementality, not only attributed installs
Label: Current.
Evidence: about 44 videos, 2014 to 2026, 12 in the last 2y.

Why:
- Last-touch attribution misses halo effects and credits
  installs that would have happened anyway.

How:
1. Record a baseline before any campaign. Switch on one
   network at a time and credit the lift to it.
2. Now and then pause paid, or leave the app unchanged for a
   while, to see the true organic baseline.
3. Creators: compare daily organic installs with the same
   weekdays in a 1 to 3 month pre-period. Get all posts live
   within 1 to 3 days so the lift shows. Hold other drivers
   steady. Or test in a quiet, low-traffic country.
4. Match hourly download spikes to each post to learn which
   creators and formats work.
5. With many channels, add incrementality tools and media mix
   modelling for the big picture. Treat MMM as advice. It
   lags by months.

Sources:
- (Why Your Influencer Campaigns Aren't Profitable (And How to Fix It), date unknown)
- (From Weekend Project to $61K, 2026-11)
- (Cal AI’s Co-Founder Shares His App Growth Secrets, 2026-09)
- (If You’re Running Paid App Ads, You NEED to Watch This, 2025-12)
- (From $500 Budgets to 6-Figure Wins: Influencer Marketing for Apps, 2025-06)
- (Insights From Running $20M in Rewarded User Acquisition Campaigns, 2024-07)
- (Lessons From Spending $20M on Ads, 2024-01)
- (What is Marketing Mix Modeling (MMM), 2023-02)
- (Influencer Marketing Tips and Tricks, 2022-02)

### R13. Keep a short KPI list, automate alerts, review on a set rhythm
Label: Current.
Evidence: about 72 videos, 2014 to 2026, 19 in the last 2y.

Why:
- Too many metrics hide the one that broke.
- Daily noise (weekday swings, seasons) misleads.

How:
1. Keep a short list: installs, paywall view rate,
   install-to-trial, trial-to-paid, install-to-paid, RPI,
   spend, revenue. Subscriber count makes a good headline.
   Pick one North Star and its drivers.
2. Send yourself a daily automated email of key rates. One
   caught trial starts falling from 13% to 6% straight away.
3. Daily for actions, weekly to review, monthly to dig.
   Judge installs week over week, not day to day.
4. Mark release dates on the dashboard. Keep a dated change
   journal and roll back anything that hurts.
5. Pull 6 to 12 months to see seasonality. January lifts
   health and fitness. February dips. Exams and holidays move
   education apps.
6. Cut any metric that drives no decision.

Sources:
- (Apple’s 2025 App of The Year, 2026-07)
- (The Simplified App Analytics Tool Every Indie Dev Needs, 2026-03)
- (How She Scaled to 7M+ Installs on Google Play as an Indie Developer, 2025-07)
- (Profitable Meta Ads with a $1,200 Monthly Budget, 2025-01)
- (Lessons Learned from 12 Million Downloads as Indie App Publisher, 2023-07)
- (The ULTIMATE Mobile App Sales Funnel, 2023-01)
- (App Store Connect: iOS Conversion Analysis, 2022-04)
- (To Increase App Subscriptions You Need to Look At This Data with Lior Barak, 2019-10)

### R14. Segment revenue and conversion by country, plan, channel and user answers
Label: Current.
Evidence: about 60 videos, 2014 to 2026, 20 in the last 2y.

Why:
- Averages hide winning markets, plans and audiences.

How:
1. Split revenue by country. Unexpected sales in Kenya led
   one app to local ASO and Apple Ads. Compare RPI by country.
2. Split by product or plan to see what really earns.
3. Split by channel. Weak product metrics can be a
   wrong-audience problem.
4. Log every onboarding answer and match it to trial and
   purchase. Aim ads at the best segment.
5. Check device and day of week too. iPad users can be worth
   more per download.
6. Watch CAC and LTV per segment as paid pushes past your
   ideal customer.

Sources:
- (Are You Ignoring These RevenueCat Features? (Stop Losing Money), 2026-08)
- (Apple’s 2025 App of The Year, 2026-07)
- (The Simplified App Analytics Tool Every Indie Dev Needs, 2026-03)
- (This Founder Shows How He Multiple $1M+ ARR Products, 2026-03)
- (The Path to $100,000 ARR - What Flopped with Paid Ads, 2025-08)
- (The App Growth Strategy Behind LightX’s 50M+ Installs, 2025-08)
- (AI-Powered Subscription Growth, 2025-04)
- ($1.4M on Just iPad?! (Blue Ocean of the App Business), 2024-07)

### R15. Tie revenue to each Apple Ads keyword and each channel
Label: Current (note the September 2026 Apple Ads change).
Evidence: about 43 videos, 2019 to 2026, 15 in the last 2y.

Why:
- Apple Ads reports taps and installs, not subscribers or
  revenue per keyword.

How:
1. Pass Apple Ads attribution into RevenueCat or Adapty and
   read revenue by campaign, ad group and keyword.
2. For daily keyword ROI, join Apple Ads API reports with the
   subscription export. A small script does it, or pay an MMP.
3. No MMP: point each campaign or ad group at its own custom
   product page (a copy of the default page). Read downloads
   and proceeds per page in App Store Connect.
4. Use the same page-per-source trick for other channels and
   affiliates.
5. Optimise keywords on cost per trial or subscriber, not
   CPI. Keywords 50 to 60% above average CPA can still earn
   more.
6. From 1 September 2026, Apple gives no attribution to ad
   groups that use age or gender targeting. Avoid those
   settings where you need keyword revenue.

Sources:
- (Are You Ignoring These RevenueCat Features? (Stop Losing Money), 2026-08)
- (Copy Our $85,000/Month Apple Ads Strategy, 2026-06)
- (App Monetization: Paywalls, Pricing & Revenue Growth Strategies, 2026-02)
- (How a Solo Founder Built a $30K/Month App with 5.2M Installs, 2026-01)
- (App Store Optimization AMA for 2025, 2024-11)
- (Lessons From Spending $20M on Ads, 2024-01)
- (All Your App Marketing Questions Answered, 2023-10)
- (Proven Apple Search Ads Strategies, 2022-09)

### R16. Size tests by users per variant, change one thing, judge on revenue
Label: Current.
Evidence: about 42 videos, 2020 to 2026, 13 in the last 2y.

Why:
- Small samples and early peeks create false winners.
- A test that wins on trial starts can lose money.

How:
1. Use a sample size or MDE calculator. Run until it says,
   often 1 to 4 weeks and at least 14 days for paywalls.
2. Rough floors from the channel: about 400 to 600 users per
   variant, and about 500 users a day before full A/B
   testing. Below that, copy proven patterns.
3. Change one variable per test. Split 50/50. Run an A/A test
   first to learn your noise.
4. Do not peek daily or act on low-volume early lifts. A 40%
   lift at zero confidence is no result.
5. Judge on revenue, LTV or day-one ARPU, not taps or trial
   starts. Revisit test cohorts 6 to 12 months later.
6. Test where most users are: sign-up, paywall, home screen.
   Roll new features to about 10% of users first.

Sources:
- (How a Full-Time Teacher Built a Nearly $1M App Business, 2026-10)
- (How He Built an $800K ARR App Using Simple Strategies, 2026-09)
- (Data-Driven App Monetization Strategies for 2025, 2025-05)
- (How We DOUBLED Trial Conversions with This Simple Paywall A/B Test (14-Day Case Study), 2025-05)
- (The Billion-Dollar App Monetization Strategy, 2025-05)
- (How to A/B Test App Icons on iOS, 2025-04)
- (AI-Powered Subscription Growth, 2025-04)
- (A/B Testing Explained: What to Test First and Data Requirements, 2023-07)
- (Do This If Your App Retention Sucks, 2020-12)

### R17. Push first open to paywall view towards 100%
Label: Current.
Evidence: about 26 videos, 2022 to 2026, 7 in the last 2y.

Why:
- Users who never see the paywall cannot buy. It is the
  cheapest conversion gain there is.

How:
1. Log a paywall view event on every display. Divide by
   first opens.
2. Target close to 100% (one coach aims for about 99%). Show
   the paywall inside onboarding.
3. Re-check after every build. One release halved paywall
   views from 80% to 40%.
4. Then work on paywall conversion and close-button win-back.

Sources:
- (How He 3X’d Install-to-Paid in a Niche Fitness App Category, 2026-05)
- (Expert Guide on When and How to Scale Your App!, 2024-12)
- (5 Features You MUST HAVE In Your Minimum Viable Product (MVP), 2024-09)
- ($400,000 in Sales in 7 Months on Upwork Using AI, 2024-07)
- (Ask Me Anything, 2024-06)
- (A/B Testing Explained: What to Test First and Data Requirements, 2023-07)
- (Early Stage Growth Strategies That Led to 2M+ Users, 2022-12)
- (App Marketing & Monetization: Live Coaching Call, 2022-08)

### R18. iOS privacy: show the ATT prompt early, keep SKAN or AdAttributionKit schemas simple
Label: Check first.
Evidence: about 48 videos, 2020 to 2026, 12 in the last 2y.

Why:
- Most iOS users decline tracking, so paid measurement relies
  on aggregated postbacks with delays and privacy thresholds.

How:
1. If you advertise, include the ATT prompt. Show it early in
   onboarding, ideally the first screen, never after the
   paywall. Measure the opt-in rate and test placement.
2. Expect roughly 25 to 40% opt-in. Under 10% happens. One
   2026 app got 50 to 60% with an early prompt.
3. Map fine conversion values to the funnel: install,
   registration, paywall view, checkout, then revenue tiers
   with annual highest. Set tier thresholds to catch other
   currencies.
4. Use the most frequent meaningful event as the coarse value
   until you have about 100 installs and 10 purchases a day,
   then switch to purchase.
5. Get the key signals into the first postback, so key events
   should happen in the first 24 to 48 hours.
6. Budget for thresholds: about 88 installs a day per Meta
   campaign for event optimisation. Below that, test
   creatives in AEM or on Android, then move winners.
7. Wait 48 to 72 hours for postbacks and at least 7 days
   before judging a test.
8. Let an MMP decode SKAN unless you have a data engineer.
9. Separate visibility loss (measurement) from signal loss
   (targeting). They need different fixes.

Conflict on the channel: one 2025 video moved ATT out of
onboarding for a 12 to 13% gain (The Growth Formula Nobody
Talks About, 2025-10). Three later 2026 videos put it first.

Sources:
- (Cal AI’s Co-Founder Shares His App Growth Secrets, 2026-09)
- (How He Built an $800K ARR App Using Simple Strategies, 2026-09)
- (How He 3X’d Install-to-Paid in a Niche Fitness App Category, 2026-05)
- (This Sleep Sounds App Makes $800K a Month (Copy Their Onboarding), 2026-04)
- (How One Validated App Idea Turned Into a $70K/Month App, 2026-03)
- (Mastering Meta Ads 2024: A 10-Step Blueprint for App Install Success, 2024-03)
- (Lessons From Spending $20M on Ads, 2024-01)
- (Apple App Tracking Transparency: What Is It & How to Adapt, 2023-08)
- (How to Build A Marketing Infrastructure That Scales Your Business Rapidly, 2022-10)

### R19. Treat third-party revenue and download estimates as rough
Label: Current.
Evidence: about 45 videos, 2016 to 2026, 11 in the last 2y.

Why:
- Estimates miss web revenue, show gross not proceeds, and
  are weak for small apps.

How:
1. Check two or three tools (Sensor Tower, Appfigures,
   AppMagic). Take the consensus. Use the third as tie-break.
2. Trust them more above about $50k to $100k a month. For
   small apps, try Mobile Action.
3. Remember they show gross revenue. Your own figure is
   proceeds.
4. Big estimated revenue does not prove an app or channel is
   profitable.
5. Use them for relative comparisons: seasonality, country
   mix, category RPI, competitor SDK stacks.

Sources:
- (This GLP-Tracker App Makes $200K MRR (Copy Their Paywall), date unknown)
- (This Sleep Sounds App Makes $800K a Month (Copy Their Onboarding), 2026-04)
- (This AI Photo Editing App Makes $500K a Month, 2026-02)
- (App Growth Secrets for 2026 “They” Don’t Want You to Know, 2026-01)
- (App Marketing Beyond ASO (Live Coaching Call), 2025-11)
- (Master Meta Ads to Scale Your App, 2025-02)
- (Best ASO Tool for Accurate Download & Revenue Data, 2024-08)
- (How to Do Competitor Analysis, 2022-03)

### R20. Measure web-to-app journeys end to end
Label: Current (check US link-out rules before relying on fees).
Evidence: about 35 videos, 2020 to 2026, 21 in the last 2y.

Why:
- Web funnels give user-level attribution and payment data
  that the stores keep from you.

How:
1. Put full UTM tags on every ad and funnel link.
2. Install the pixel plus Conversions API. Send funnel events
   to Meta from the web funnel, not from the app.
3. Hand each buyer into the app with a per-user deep link.
   Switch on pixel and attribution sharing for your web store.
4. Test and track the journey with and without the app
   installed.
5. Judge web funnels on full-funnel ROAS. Use step benchmarks
   only as proxies.
6. Keep chargebacks under about 1.5% of users.
7. When you run web, app and CTV, use one cross-platform view.

Sources:
- (The Secrets to Web2App Growth (And the Risks Nobody Talks About), 2026-10)
- (The Web2App Playbook: Scale Your App Without App Store Limits, 2026-07)
- (The $17B Shift: Why Direct-to-Consumer is Reshaping the App Economy, 2026-07)
- (MAU Vegas 2026 Debrief: AI, Growth & What Actually Worked, 2026-05)
- (Web-to-App Strategy: How Brands Lose Millions Without Deep Linking (Fix Your App Conversions), 2026-03)
- (The Beginner's Guide to Meta Ads for Web2App Campaigns (Part 1/2), 2025-09)
- (The Playbook to Profitable Web-to-App Funnels, 2025-06)
- (Apple Just Reformed Its Payment Policy for App Developers: Here’s What You Can Do Now, 2025-05)
- (Rapid Revenue Growth Through Web2App Funnels, 2024-09)

### R21. Give every channel, placement and partner its own tracked link
Label: Current.
Evidence: about 36 videos, 2014 to 2026, 10 in the last 2y.

Why:
- Without separate links you cannot see which source drives
  installs and revenue.

How:
1. Make a link per channel, placement, creator and creative,
   with UTM-style fields: channel, medium, partner, creative.
2. Use an MMP link (AppsFlyer OneLink) or a cheaper deep-link
   tool (Airbridge). Pick one that opens the app without an
   interstitial and can use your own domain.
3. For affiliates, pair the link with a coupon code and
   cross-check in the app. Tie creator links to the account.
4. No MMP: give each partner a custom product page or an App
   Store Connect campaign link.
5. For web-to-app, use a separate landing page or QR code per
   ad network.
6. Standardise naming before your third partner. Test every
   link before launch.

Sources:
- (How One Validated App Idea Turned Into a $70K/Month App, 2026-03)
- (App Marketing Done Right with Steve P. Young, 2025-08)
- (Grow Your App With These Simple Referral Tricks, 2025-05)
- (Sustainable App Growth and AMA with Steve P. Young, 2025-04)
- (The Best Alternative to Firebase Dynamic Links, 2025-02)
- (How to Build A Marketing Infrastructure That Scales Your Business Rapidly, 2022-10)
- (Influencer Marketing for Mobile App Downloads as an Indie Dev, 2021-02)

Firebase Dynamic Links as the tool: Dead (D7).

### R22. Define the aha moment and track activation and feature adoption
Label: Current.
Evidence: about 18 videos, 2019 to 2026, 4 in the last 2y.

Why:
- The early action that predicts a loyal or paying user is
  your main onboarding and retention lever.

How:
1. Find what retained or paying users all did early (one
   workout, two sessions, following a few accounts).
2. Log it as an event. Measure first open to aha. One team
   targets 90%+. Another aims for 30% from registration.
3. Measure each step of the core loop.
4. Track adoption of every new feature. Check usage before
   you remove one.

Sources:
- (From Weekend Project to $61K, 2026-11)
- (The MBA for App Startup Founders, 2025-05)
- (Profitable Meta Ads with a $1,200 Monthly Budget, 2025-01)
- (Track These 4 Events to Increase Your App's Revenue, 2025-01)
- (How SocialAI Became a Viral Phenomenon, 2024-11)
- (7-Figure App Exit: 2 Secrets to Acquisition & Engagement (Part 1), 2024-05)
- (The Mobile Growth Stack, 2022-11)
- (Data Analytics for Growth Marketing, 2021-03)

### R23. Model cash flow separately and calculate on proceeds
Label: Current (check payout terms for your stores).
Evidence: about 24 videos, 2017 to 2026, 8 in the last 2y.

Why:
- Profitable apps still go broke when store payouts lag the
  ad bills.

How:
1. Use proceeds (after the 15 to 30% store fee and VAT), not
   sales, for RPI and ROAS. The gap is 15 to 30%.
2. Model cash week by week before you scale. Store payouts
   lag 30 to 60 days or more.
3. Check you can fund the payback period. Revenue-advance
   services (RevenueCat, Adapty and others) can bridge it.
4. Spread annual revenue across the year for cost ratios.
   Report MRR apart from total monthly revenue.

Sources:
- (From Weekend Project to $61K, 2026-11)
- (Profitable Apps Going Broke? Here's Why, 2026-06)
- (How One Validated App Idea Turned Into a $70K/Month App, 2026-03)
- (This Founder Bootstrapped to $200K/month in a Competitive Market, 2025-10)
- (Bootstrapping an AI App to $2M ARR, 2024-08)
- (Early Stage Growth Strategies That Led to 2M+ Users, 2022-12)
- (How to Fund Your App Growth, 2022-10)
- (How to Project LTV, Downloads & Cash Flow, 2020-08)

### R24. Judge growth on paying users and revenue, not downloads or views
Label: Current (timeless).
Evidence: about 20 videos, 2018 to 2026.

Why:
- Downloads and views are cheap to buy and say nothing about
  value.

How:
1. Ask anyone who reports views for conversions, payback and
   ROAS.
2. Report revenue and payer count beside installs. A falling
   conversion rate is fine if revenue and payers rise.
3. Treat installs as a way to find payers. Profile current
   payers and buy more users like them.

Sources:
- (From Weekend Project to $61K, 2026-11)
- (This Guy Made $1M ARR Using No-Code Tools, 2025-09)
- (Advanced UA Analytics for Exponential App Growth, 2024-08)
- (Lessons Learned from 12 Million Downloads as Indie App Publisher, 2023-07)
- (Which Pricing Strategy Increased Sales by 65%, 2021-08)
- (How to Increase Mobile Retention & Revenue, 2020-12)

### R25. Read store conversion as page view to download, and by traffic source
Label: Check first.
Evidence: about 10 videos, 2019 to 2026, 2 in the last 2y.

Why:
- App Store Connect's headline rate is based on impressions
  and mixes search with browse. Channel mix changes what
  "good" looks like.

How:
1. Track impressions, product page views and first-time
   downloads by source and country.
2. Page view to download: about 60 to 80% for free apps,
   30 to 50% for niche paid apps. Impression to download is
   about 5 to 10%.
3. Read it against your main channel. A Meta-driven app can
   show 20 to 30%; a big organic app far less.
4. For search-led apps, keyword rank matters more than page
   conversion.
5. Measure ASO changes on App Store search downloads, before
   versus after, but rule out social spikes first.

Sources:
- (App Development AMA: Everything You Need to Know About Growth, 2026-08)
- (New Monetization Model That Turns Churned Users into Revenue, 2025-12)
- (App Builder for Coaches, 2022-12)
- (How to Increase Organic Downloads, 2022-10)
- (Acquiring Apps as a Growth Strategy, 2021-08)
- (A/B Testing to Increase App Downloads, 2021-01)
- (Marketing for Game Devs | App Masters Live with Steve P. Young, 2020-05)

### R26. Watch your organic versus paid mix
Label: Check first.
Evidence: about 10 videos, 2020 to 2026, 4 in the last 2y.

How:
1. Track organic share over time. Under 30% organic means you
   depend on paid. 30 to 70% is a healthy range.
2. Targets on the channel vary: 50/50 in a 2026 example,
   20% paid / 80% organic in 2024 examples.
3. Do not let one paid source dominate new users.

Sources:
- (How He Built an $800K ARR App Using Simple Strategies, 2026-09)
- (The Dark Secret Behind a 7-Figure EXIT!, 2024-04)
- (How SEO Helped Cupla Get Its First 100 Users, 2024-03)
- (The Features That Bring Users Back Everyday, 2024-02)
- (How to Fund App Growth The Smart Way, 2020-11)

### R27. Set an ad-fraud policy and use your MMP's fraud tools
Label: Check first.
Evidence: 4 videos, 2017 to 2025, 1 in the last 2y.

How:
1. Assume some paid installs are fake. Rely on your MMP's
   fraud detection.
2. Decide per partner: block, monitor and claim refunds, or
   allow.
3. Do not use shorter attribution windows as your main defence.
4. Check for bots in in-app behaviour, not just at install.

Sources:
- (MAU Vegas 2025 Debrief: Growth, AI & Lessons Learned, 2025-05)
- (How to Build A Marketing Infrastructure That Scales Your Business Rapidly, 2022-10)
- (Mobile Ad Fraud Bots & Inefficient Marketing Campaigns, 2019-07)
- (Insights on the Future of App Marketing with John Koetsier, 2017-05)

### R28. Point an AI assistant at your own exported data
Label: Current.
Evidence: about 5 videos, 2024 to 2026, 4 in the last 2y.

How:
1. Connect analytics, session recordings and heatmaps to an
   AI agent and ask where users drop and what to cut.
2. Store cancellation reasons and have AI rank them every one
   to two weeks.
3. Upload CSV exports (activity, attribution, creatives) for
   funnel analysis.
4. AI-written scripts can join ad and subscription exports
   (see R15).

Sources:
- (AI and Growth in Regulated Markets, 2026-10)
- (How a Solo Founder Built a $30K/Month App with 5.2M Installs, 2026-01)
- (How He Scaled His App Portfolio to $868K ARR (as a Solo Founder), 2025-10)
- (Using ChatGPT to Drive Data-Backed Marketing and Product Innovation, 2024-02)

---

## 2. Benchmarks and numbers

Every figure is as quoted on the channel, with its date.
Figures from guests are for their apps unless marked as an
industry source.

### Funnel conversion
- Install to trial 5 to 10% good, 10%+ great, 20%+ rare;
  9.4% iOS vs 2.7% Android; 32% trial to paid.
  (From The Big Bang Theory to App Founder, 2025-10)
- Minimums before Meta: 5 to 10% install to trial (10%+ on a
  hard paywall), over 30% trial to paid, 2%+ install to paid;
  worked example 1,000 x 7% x 30% = 21 payers (2.1%).
  (Before You Spend $1 on Meta Ads, Watch This, 2026-10)
- RevenueCat industry data: 2.6% median iOS download to paid
  by day 35; about 33% median iOS trial to paid.
  (Before You Spend $1 on Meta Ads, Watch This, 2026-10)
- Start trial 10 to 20%, best about 20%; trial to paid 30 to
  40%, one niche app 60%.
  (App Development AMA: Everything You Need to Know About Growth, 2026-08)
- Trial start 5 to 10% good, 10%+ great, 20%+ rare; trial to
  paid 30 to 40%; niche fitness app 60%+ on a 7-day trial.
  (Are You Ignoring These RevenueCat Features? (Stop Losing Money), 2026-08)
- Install to paid about 2% average, host's apps 6 to 7%,
  niche hard paywalls up to 20%.
  (B2B Strategies for a B2C App, 2026-09)
- Mature utility app: about 6% impression to install, about
  6% install to purchase (5% first paywall, 1% after close).
  (How He Built an $800K ARR App Using Simple Strategies, 2026-09)
- Install to paid 2.6% to 7.21% in about 8 months (62% paywall
  view on the way); app average 2 to 3%.
  (How He 3X’d Install-to-Paid in a Niche Fitness App Category, 2026-05)
- Install to paid 2.25% to 6.8% in 6 months.
  (3X’d Install-to-Paid Conversion in 6 Months, 2026-05)
- 4.2% install to paid called strong.
  (The Simplified App Analytics Tool Every Indie Dev Needs, 2026-03)
- 2 to 3% average download to paid; 5% top tier.
  (Most Apps Get Freemium Wrong: Here’s the Right Way, 2026-02)
- SEO-led app: about 4% click to download, about 10% download
  to purchase. Niche app: 100 installs a day, 13% trial
  start, 35% trial to paid, $8k to $10k a month.
  (He Built 46+ Apps. Then He Did This to Get to $10K MRR., 2026-11)
- Organic video: 3 to 7 downloads per 1,000 views, 75%+ reach
  the paywall, 10%+ of those subscribe.
  (Cal AI’s Co-Founder Shares His App Growth Secrets, 2026-09)
- Install to trial 17% organic vs 11% Apple Ads.
  (This Dev Made $5K MRR Look Easy (Copy This ASO-First Strategy), 2026-08)
- Top decile trial start rate 20%, three times the median;
  top decile trial conversion only twice the median.
  (Grow Your App Revenue with This Proven Subscription Framework, 2025-12)
- Registration to trial about 20% before starting Meta;
  one app 27% registration to trial, 57% trial to paid;
  25% trial start is near the top.
  (Profitable Meta Ads with a $1,200 Monthly Budget, 2025-01)
- 5%+ trial start, 30%+ trial to paid, about 2% install to paid.
  (How to Get Your First Subscribers: Advice for Indie Developers, 2024-11)
- Install to trial 5 to 10% average, 10 to 20% strong, 20%+
  excellent, best 25%; trial to paid 30 to 40%, best 50 to 60%.
  (Ask Me Anything, 2024-06)
- Install to paid 2 to 3% average, 5% good, 10% excellent.
  (Rapid Revenue Growth Through Web2App Funnels, 2024-09)
- App signups convert up to 20 to 25%; ecommerce 0.5 to 2%.
  (The MBA for App Startup Founders, 2025-05)
- No trial: single digits; with trial 5 to 10%; hard trial
  gate 20 to 40% download to subscriber.
  (How to Optimize Your Subscription Apps, 2021-01)
- Trial to paid about 20% means a product problem; 30 to 35%
  means focus on marketing.
  (Uncover the Secret to STOPPING Scope Creep!, 2023-03)
- 3 to 5% install to paid average; strong segments 8 to 15%.
  (Mobile Paywall Personalization & Optimization, 2022-06)
- Paywall close win-back usually 0.1 to 0.2%; early tests
  about 10%.
  (Most Apps Get Freemium Wrong: Here’s the Right Way, 2026-02)

### When users buy
- 98% of purchases on download day.
  (How One Validated App Idea Turned Into a $70K/Month App, 2026-03)
- 82% of trials start the same day; 24% day-one retention;
  about a third of annual buyers cancel in month one
  (RevenueCat 2025 data).
  (The Growth Formula Nobody Talks About: Retention + ARPU Beats Acquisition, 2025-10)
- About 60% of subscriptions on day 0.
  (Bootstrapping an AI App to $2M ARR, 2024-08)
- 63% of subscriptions during onboarding.
  ($400,000 in Sales in 7 Months on Upwork Using AI, 2024-07)
- 60 to 80% of buyers buy during onboarding.
  (Try These A/B Tests to Increase Your Subscriptions (APS SF 2023), 2023-10)
- 61 to 80% of purchases in onboarding.
  (Proven App Monetization Strategies Backed by Data, 2023-03)
- 69% buy on day 1, about 80% before day 4.
  (How to Grow an App to 7-Figures, 2022-06)

### Activation and onboarding
- First open to win moment target 90%+; one app reached 95%.
  (The Mobile Growth Stack, 2022-11)
- Share reaching the aha moment: about 25% in some apps, 54%
  in the guest's.
  (Track These 4 Events to Increase Your App's Revenue, 2025-01)
- Registration to aha target about 30%, up from 12%.
  (Profitable Meta Ads with a $1,200 Monthly Budget, 2025-01)
- One-tap sign-up completion target 80%+ (range 50 to 90%+).
  (A/B Testing Explained: What to Test First and Data Requirements, 2023-07)
- Sign-up rate below 50% signals an onboarding problem.
  (In-App Events for iOS App Store, 2021-12)
- About a third of installs never open the app.
  (Ex-Lyft Designer’s Secrets to Data-Driven App Design, 2024-10)
- Paid search keywords: about 85% of downloads open the app.
  (Apple Search Ads Best Practices, 2021-08)
- Install to registration completion 88%.
  (Profitable Meta Ads with a $1,200 Monthly Budget, 2025-01)
- Paywall views 30 to 40% raised to 89%.
  ($400,000 in Sales in 7 Months on Upwork Using AI, 2024-07)
- A build dropped paywall views from 80% to 40%.
  (Expert Guide on When and How to Scale Your App!, 2024-12)

### Store page conversion
- About 10% organic conversion for apps above $500k a month.
  (App Development AMA: Everything You Need to Know About Growth, 2026-08)
- A Meta-driven app at 20 to 30%; a $500k a month organic app
  much lower.
  (New Monetization Model That Turns Churned Users into Revenue, 2025-12)
- Page view to install about 70%.
  (App Builder for Coaches, 2022-12)
- App Store Connect conversion 2 to 6%.
  (How to Increase Organic Downloads, 2022-10)
- Impression to download 5 to 10%; page view to download 70%+.
  (Acquiring Apps as a Growth Strategy, 2021-08)
- Page view to download 60 to 70%; about 60% of downloads
  from search.
  (A/B Testing to Increase App Downloads, 2021-01)
- Free apps 70 to 90%; niche paid apps 30 to 50%.
  (App Store Optimization Live with Steve P. Young, 2020-08)
- Target 70 to 80%; under 70% is a problem.
  (Marketing for Game Devs | App Masters Live with Steve P. Young, 2020-05)

### Retention and renewal
- Average app loses 77% of DAU within 3 days; D30 about 4%.
  (56% More Trials With This One Change, 2026-06)
- About 4% average D30 on iOS.
  (App Monetization: Paywalls, Pricing & Revenue Growth Strategies, 2026-02)
- D1 about 26% globally.
  (Easy Trick to Keep Users Coming Back to Your App, 2025-07)
- App Store Connect peers: D1 23%, D7 7%, D28 4%, about $20
  proceeds per paying user.
  (Copy This $6M App Monetization Strategy, 2023-06)
- About 23% of yearly subscribers renew into year two.
  (From Bootstrapped to Millions with STRETCHIT Founder, 2024-06)
- 23% typical annual figure; 50 to 60% strong.
  (Simplify & Grow Your In-App Subscriptions, 2023-11)
- 23% annual renewal; target 40%.
  (How to Reduce Churn & Increase Customer Retention, 2023-09)
- Year one over 50%, top tier 70 to 80%, year two about 90%.
  (How to Sell Your Subscription App, 2023-04)
- 75% of revenue from renewals ($15k of $20k) is a strong sign.
  (How to Sell Your Subscription App, 2023-04)
- Monthly subscribers stay about 3.5 months.
  (Copy The Paywall Strategy of This $7M Intermittent Fasting App, 2023-12)
- 80 to 90% of subscribers churn by month 3.
  (Mobile Paywall Personalization & Optimization, 2022-06)
- 60 to 70% of trials cancel.
  (Subscription Optimization & Pricing Strategy, 2023-05)
- Typical lifetimes: yearly about 2.5 years, monthly about 3
  months.
  (UX Design Mistakes You Need to Avoid, 2021-04)
- AI apps earn 41% more per payer but churn 30% faster.
  (Subscription App Growth Is Getting Brutal (RevenueCat Data Explained), 2026-03)
- D7 20 to 30% organic vs about 10% for free-promo users.
  (Your App Growth Questions Answered, 2024-01)
- D1 28%, D7 10 to 11%, D30 4 to 4.5% (AppsFlyer study).
  (5 Beginner App Store Optimization Mistakes, 2020-07)
- Daily-use app D1 50 to 70%; game D1 30 to 50%, D7 20 to 30%.
  (App Idea to Minimum Viable Product | App Masters Live with Steve P. Young, 2020-05)
- Social app D1 should be 70%+.
  (How to Increase Mobile Retention & Revenue, 2020-12)
- About 80% never return for a second session; 50% uninstall
  ratio is not alarming.
  (App Marketing Live & Update on My Apps, 2021-03)
- Many big apps lose about 99.5% of users after session one.
  (Data Analytics for Growth Marketing, 2021-03)

### Revenue per install and LTV
- RPI at least $3 before scaling ads; about one month payback.
  (From Weekend Project to $61K, 2026-11)
- $3+ LTV per install around month 11 before Meta.
  (Before You Spend $1 on Meta Ads, Watch This, 2026-10)
- $3 RPI floor for paid; photo and video about $1.52, media
  and entertainment about $0.65, shopping about $0.58
  (RevenueCat data).
  (ASO-First Vibe Coding - Stop Building Apps Nobody Buys, 2026-06)
- Utility RPI about $1; need $3+, ideally $6.
  (App Development AMA: Everything You Need to Know About Growth, 2026-08)
- Health and fitness RPI about $3 at day 14, $4 at day 60.
  (App Ideas That People Are Already Searching For (Steal This Strategy), 2026-08)
- About $3 per install within 30 days; little change at 12
  to 24 months.
  (Are You Ignoring These RevenueCat Features? (Stop Losing Money), 2026-08)
- LTV month 2 $1.73; month 11 supports about $3 CPI; safe
  target $1. Funnel sheet: $40 yearly, $14 per trial, $1.20
  to $1.40 Apple Ads CPI.
  (The App Distribution & Monetization Trends in 2026, 2026-05)
- RPI $6 vs target CPI $3.
  (The App Distribution & Monetization Trends in 2026, 2026-05)
- AI apps above $0.63 RPI at 60 days; overall median $0.31.
  (Data-Driven App Monetization Strategies for 2025, 2025-05)
- Break-even sheet: $0.90 per download, $9.50 per trial,
  $26.50 per subscriber; trials under about $8 profitable.
  (Fall in Love with These App Marketing Strategies, 2025-02)
- True CAC: $30k spend, 618 trials, $50 per trial, 25%
  conversion, $200 per payer.
  (Grow Your App with Community-Led Social Media, 2025-02)
- $10 per trial at 25% trial to paid = $40 per payer.
  (How He Scaled a Social App to $100K MRR & a 7-Figure Exit, 2025-03)
- Ladder: about $2M a month on about 100k downloads.
  (App Marketing Beyond ASO (Live Coaching Call), 2025-11)
- iPad $5 vs iPhone $3.31 revenue per download.
  ($1.4M on Just iPad?! (Blue Ocean of the App Business), 2024-07)
- Week-0 RPD $0.52 vs $0.81 with live events; week 1 $0.13.
  (The Dark Secret Behind a 7-Figure EXIT!, 2024-04)
- $30 a year at 3% conversion needs CPI under $0.90.
  (The Anatomy of a High-Performing UGC Ad, 2024-04)
- Meditation about $3 RPD.
  (Lessons From 100M Downloads, 2023-09)
- $0.19 new revenue per download; 0.85 proceeds multiplier.
  (App Store Connect: iOS Conversion Analysis, 2022-04)
- CPI $1.20, break-even day 33, LTV $1.97 at day 104.
  (How to Calculate & Increase Lifetime Value, 2022-09)
- Organic LTV D7 $0.71, D30 $1.22, D365 $3.32; payback
  targets 21% D7, 36% D30, 57% D90, 75% D180.
  (How to Calculate Mobile Lifetime Value (LTV) Without a Lifetime of Data, 2019-08)
- 95% of LTV by day 208; CPI break-even about day 38.
  (How to Finance Your App’s Growth with Martin Macmillan, 2017-06)
- 450 downloads per paying subscriber.
  (Growth Channels for a Niche App, 2017-11)

### Payback and ROAS
- $1 of spend must return $1.20 within 3 months per keyword.
  (How a Solo Founder Built a $30K/Month App with 5.2M Installs, 2026-01)
- CAC about $1.50, $4 to $5 back in 30 days, $4 per $1 in
  about 8 days.
  (How a Full-Time Teacher Built a Nearly $1M App Business, 2026-10)
- Keep channels at 2 to 3x ROAS; 50/50 organic and paid.
  (How He Built an $800K ARR App Using Simple Strategies, 2026-09)
- Start near 100% ROAS rather than demanding 200%.
  ($140K MRR Niche Dating App in Just 6 Months, 2026-08)
- Expect 2 to 3 months of losses on paid social; one app at
  $20k a day positive ROAS after that.
  (Do This Before Running ANY Paid Social Media Marketing, 2026-09)
- $160 CAC, $70 net a month, 50% month-one churn: break-even
  in month 3 to 4.
  (App Development AMA: Everything You Need to Know About Growth, 2026-08)
- Runway model: $10k budget, $3k a week, ROAS 120 to 167%.
  (Profitable Apps Going Broke? Here's Why, 2026-06)
- $6,000 LTV supports up to $3,000 CAC.
  (This Founder Shows How He Multiple $1M+ ARR Products, 2026-03)
- Web2app: 100% day-one ROAS, 50% added month two, 25% month
  three.
  (Copy This Meta Ads Strategy to Scale Your Web2App Campaigns (Part 2/2), 2025-10)
- ROAS floors slide from 85% to 67% to 50% without discipline.
  (This Guy Made $1M ARR Using No-Code Tools, 2025-09)
- $2k spend to $4k to $8k revenue = 200% ROAS.
  (App Marketing On A Budget: My Proven $0 To $10k Strategy (2025), 2025-08)
- Net return after Apple's cut ranged -23% to +24.5%.
  (The Path to $100,000 ARR - What Flopped with Paid Ads, 2025-08)
- $35 a month, $70 CAC, 21% monthly churn: payback month 3.
  (Fall in Love with These App Marketing Strategies, 2025-02)
- Rewarded UA: 100% ROAS by D21 to 24 vs D30 for Meta and
  Google.
  (Insights From Running $20M in Rewarded User Acquisition Campaigns, 2024-07)
- Payback 2 to 3 months up to 12+; $1M spend brings about
  $600k back the same month.
  (From Bootstrapped to Millions with STRETCHIT Founder, 2024-06)
- New channel: one-month test, payback under 12 months.
  (Stop Burning Cash: Tips to Optimize Your Paid Marketing Budget, 2024-03)
- Marketing should return at least 30% more than it costs.
  (How to Scale ANY App to $1M a Month, 2023-11)
- 5x LTV with a 5-year payback is not good enough.
  (7-Figure App Exit: A Guide to Selling Your App, 2023-05)
- LTV:CAC 1:1 in scale mode, 2 to 3x long term.
  (5 Key Metrics to a Consumer Subscription Service, 2022-11)
- Hyper-casual break-even 2 to 5 days; social casino about a
  year; $1 to $1.50 in 90 to 120 days.
  (How to Project LTV, Downloads & Cash Flow, 2020-08)
- Top hypercasual games pay back in 7 to 14 days.
  (Mobile Game Marketing LIVE with Steve P. Young & Joseph Kim of GameMakers, 2020-05)

### Costs: CPI, CPM, CTR
- Generative AI CPI about $5.32 iOS vs $0.54 Android; social
  and search over 62% of spend; US over 70% of paid installs;
  IPM over 30 signals intent (AppsFlyer Benchmarks).
  (Bookmark This Tool To See How Are Ads & Apps Compare, 2025-10)
- Creator plan: 0.25 to 0.75% view to install; $50 CPM;
  about $20 CPI.
  (From $500 Budgets to 6-Figure Wins: Influencer Marketing for Apps, 2025-06)
- Meta CPI $2.50 to $6.80 reported, real under $4.
  (7 Favorite App Growth Case Studies of 2024 (And What You Can Learn From Them), 2025-01)
- CPI ranges from $0.05 to $8; no universal benchmark.
  (User Acquisition Playbook for Million Dollar Apps, 2022-05)
- Hyper-casual CPI $3 to $6; mid-core $20 to $25.
  (Mastering Facebook Ads Targeting: Micro-Targeting and User-Level Precision, 2023-08)
- CTR 1 to 4%; CPC under $1.
  (Ad Creatives That Convert: Lessons From Millions in Spend, 2024-02)
- Non-gaming CPM $9.16, CPC $0.98, CTR about 2.7%; US CPM
  about $11.88 (SocialPeta).
  (The Ad Creatives Driving Huge Growth at Low CPIs, 2022-07)
- AdMob mediation CTR about 4% typical.
  (Increase AdMob Revenue Without Additional SDKs, 2023-11)
- Push CTR above 5% is good.
  (App Monetization Masterclass, 2023-05)
- $1 CPI Google Play vs $5 Apple Ads, but Apple Ads users
  about 10x likelier to stay.
  (How to Build A Marketing Infrastructure That Scales Your Business Rapidly, 2022-10)

### Attribution gaps and iOS privacy
- Meta SDK vs App Store Connect: 15 to 20% gap.
  (How He Built an $800K ARR App Using Simple Strategies, 2026-09)
- Meta reported about 60% of real installs; $2.50 reported vs
  $1.50 to $2 real CPI.
  (App Marketing Done Right with Steve P. Young, 2025-08)
- Meta reported about 40% fewer results than the backend;
  $7 claimed vs about $2 real CPI.
  (Profitable Meta Ads with a $1,200 Monthly Budget, 2025-01)
- SKAN under-reports Meta by 40%+; AEM by 10 to 20%.
  (Copy This Meta Ads Campaign Setup for App Installs, 2024-09)
- MMP vs Google: 10 to 15% gap on Android, up to 100% on iOS.
  (An Ex-Googler’s Guide to Google UAC for iOS, 2024-08)
- About 30% gap between MMP and ad network after iOS 14.
  (App Development Pitfalls - How to NOT Waste Your Money, 2021-10)
- About 30% of Apple Ads installs showed as organic before
  AdServices; about 95% of web-to-app installs unattributed
  on Google iOS campaigns.
  (The Anatomy Of A High Converting Mobile App, 2021-09)
- ATT opt-in 50 to 60% with an early prompt.
  (Cal AI’s Co-Founder Shares His App Growth Secrets, 2026-09)
- ATT opt-in under 10%; 90%+ of Meta data via SKAN at small
  budgets.
  (How One Validated App Idea Turned Into a $70K/Month App, 2026-03)
- 98% denied, about half after moving the prompt to first open.
  ($400,000 in Sales in 7 Months on Upwork Using AI, 2024-07)
- ATT opt-in 25 to 40%, sometimes 10 to 15%.
  (Mastering Holistic App Marketing: User Acquisition, ASO, Monetization, and the Impact of ATT, 2023-06)
- About 75% decline ATT; about 20% of SKAN data withheld.
  (Mobile User Acquisition: How to Get Started and What You Need, 2023-01)
- Meta event optimisation needs about 88 installs a day per
  campaign; postbacks arrive in 48 to 72 hours.
  (Mastering Meta Ads 2024: A 10-Step Blueprint for App Install Success, 2024-03)
- About 30 installs per ad set per day; null rate 10 to 20%.
  (Mastering Facebook Ads Targeting: Micro-Targeting and User-Level Precision, 2023-08)
- iOS Meta: at least $500 to $700 a day for reliable SKAN data.
  (Master Meta Ads to Scale Your App, 2025-02)
- SKAN campaign about 90% day-one ROAS; about $1,000 a day to
  test on SKAN; 100+ installs and about 10 purchases a day to
  switch coarse value to purchase.
  (How He 3X’d Install-to-Paid in a Niche Fitness App Category, 2026-05)
- Influencer discount codes used by only 10 to 20% of buyers.
  (This Founder Shows How He Multiple $1M+ ARR Products, 2026-03)
- One TikTok post drove about 4,000 installs, shown as App
  Store search.
  (Ask Me Anything, 2024-06)
- Content marketing: about 70% captured by links, apply a
  multiplier for the rest.
  (How to Grow Your App Through Content Marketing, 2021-11)
- Web-to-app campaigns grew 64% in 2024 (AppsFlyer).
  (Grow Your App with Community-Led Social Media, 2025-02)
- 30 to 50% of downloads or revenue said to come via web to
  app (quoted estimate).
  (Master Meta Ads to Scale Your App, 2025-02)

### Volume and test thresholds
- 15 to 25 downloads a day before conversion work.
  (Breaking the Money Taboo: Real Talk on App Store Revenue, 2024-08)
- 15 to 20 downloads a day minimum before paywall work.
  (Simplest Way to Build 6-Figure App Business, 2023-05)
- 30 to 50 downloads a day, then work the funnel in order.
  (7 New App Store Optimization Tactics to Use in 2025, 2025-04)
- About 100 downloads a day can make a six-figure business.
  (Fall in Love with These App Marketing Strategies, 2025-02)
- About 500 users a day before A/B tests; 400 users per
  variant per onboarding test.
  (How He Scaled a Social App to $100K MRR & a 7-Figure Exit, 2025-03)
- About 500 samples for about 95% confidence (viewer estimate).
  (Data-Driven App Monetization Strategies for 2025, 2025-05)
- Tests often need 1 to 4 weeks.
  (AI-Powered Subscription Growth, 2025-04)
- 14 days per paywall test.
  (How We DOUBLED Trial Conversions with This Simple Paywall A/B Test (14-Day Case Study), 2025-05)
- About 600 users minimum per experiment; run A/A first.
  (Do This If Your App Retention Sucks, 2020-12)
- 500 users minimum, ideally 1,000, per cohort.
  (How to Project LTV, Downloads & Cash Flow, 2020-08)
- About 50 similar cohort curves to project from day one;
  about 1,000 users per audience hypothesis.
  (Advanced UA Analytics for Exponential App Growth, 2024-08)
- 40% icon lift at zero confidence: ignore it.
  (How to A/B Test App Icons on iOS, 2025-04)
- Give keyword changes 2 weeks and 30 to 50 downloads.
  (App Development Pitfalls - How to Make an App That Does NOT Suck, 2020-09)
- About $100 a day of traffic to see patterns in days.
  (How to Find Product Market Fit Using Simple Surveys, 2022-01)
- At least $20 a day; $2 to $5 a day is too little.
  (App Store Optimization Deep Dives, 2020-11)

### Revenue milestones and market shape
- About 17% of apps reach $1,000 a month (RevenueCat).
  (App Marketing 101: How to Grow in a Crowded App Market, 2026-02)
- Milestones: $1k, then $5k, then $10k a month.
  (ASO-First Vibe Coding - Stop Building Apps Nobody Buys, 2026-06)
- Growth by percentile: top 10% +306%, top 25% +80%, median
  +5.3%, bottom 25% -33%, bottom 10% -50% or worse. Report
  covers about 115,000 apps and $16bn.
  (Subscription App Growth Is Getting Brutal (RevenueCat Data Explained), 2026-03)
- Apps launched 2025 or later take about 3% of subscription
  revenue; pre-2020 apps 69%.
  (ASO-First Vibe Coding - Stop Building Apps Nobody Buys, 2026-06)
- One month: $56k total, about $34k new, $22k to $23k renewals.
  (Are You Ignoring These RevenueCat Features? (Stop Losing Money), 2026-08)

### Third-party estimate accuracy
- Accurate above about $50k to $100k a month; weaker below.
  (App Growth Secrets for 2026 “They” Don’t Want You to Know, 2026-01)
- $600k vs $800k a month and 200k vs 600k downloads across tools.
  (This Sleep Sounds App Makes $800K a Month (Copy Their Onboarding), 2026-04)
- $300k vs $500k a month across tools.
  (This AI Photo Editing App Makes $500K a Month, 2026-02)
- Mobile Action good under about $5k to $15k; cross-check at
  about $50k; Sensor Tower reliable at $100k+.
  (Best ASO Tool for Accurate Download & Revenue Data, 2024-08)
- Sensor Tower shows small apps only as under $5,000.
  (How to Do Competitor Analysis, 2022-03)
- Estimates about 70% of real downloads.
  (How to Find App Downloads for Your Competitors (or Any App), 2018-05)

### Cash flow
- Payouts lag 30 to 60 days; about 20% lost to store cut and VAT.
  (How One Validated App Idea Turned Into a $70K/Month App, 2026-03)
- Payout delay 45 days or more; about 30% gap between sales
  and proceeds.
  (Profitable Apps Going Broke? Here's Why, 2026-06)
- 15 to 22% gap between sales and proceeds.
  (Early Stage Growth Strategies That Led to 2M+ Users, 2022-12)
- Apple pays up to about 67 days after spend; Google about
  net 15, average about 30 days.
  (How to Project LTV, Downloads & Cash Flow, 2020-08)
- $100k spent over 60 days, first iOS payout on day 67.
  (How to Fund Your App Growth, 2022-10)
- Store and ad network cash arrives 60 to 90 days after spend.
  (How to Calculate Return On Ad Spend (ROAS), 2019-10)

### Web funnels
- About 50% drop on the first screen, 20 to 30% finish the
  quiz, 4 to 8% paywall conversion (up to 10 to 12%), about
  2% overall.
  (The Beginner's Guide to Meta Ads for Web2App Campaigns (Part 1/2), 2025-09)
- About $0.22 revenue per visitor, about $21 7-day LTV,
  profitable cohorts from about $27.
  (The Playbook to Profitable Web-to-App Funnels, 2025-06)
- Web paywall average 6% (range 2 to 15%).
  (The Anatomy of a High-Converting Paywall, 2025-07)
- Web CPM up to 2x but ROI can double; about 30% reach the
  paywall.
  (Rapid Revenue Growth Through Web2App Funnels, 2024-09)
- App users convert 3x and view 4.2x more products than
  mobile web; about 20% lower cart abandonment.
  (Web-to-App Strategy: How Brands Lose Millions Without Deep Linking (Fix Your App Conversions), 2026-03)
- Chargebacks under 1.5% of users.
  (The Secrets to Web2App Growth (And the Risks Nobody Talks About), 2026-10)
- Abandoned funnel emails recover about 10%, 20% at most.
  (Copy Headway’s $100M+ Web2App Funnel Strategy (That Converts Like Crazy), 2025-12)

### Channel mix and stack costs
- 0 to 30% organic means paid-dependent; 30 to 70% is good.
  (The Dark Secret Behind a 7-Figure EXIT!, 2024-04)
- Long-term mix 20% paid / 80% organic.
  (How SEO Helped Cupla Get Its First 100 Users, 2024-03)
- Full MMP at about $15k to $20k a month of spend.
  (How to Build A Marketing Infrastructure That Scales Your Business Rapidly, 2022-10)
- Minimum measurement setup under $10k a month of spend.
  (Lessons From Spending $20M on Ads, 2024-01)
- Deep-link tool about $200 a month; opens in under 3s vs 6s.
  (The Best Alternative to Firebase Dynamic Links, 2025-02)
- Assume about 15% of paid installs are fraudulent; about a
  quarter of networks above 20% (2017 study).
  (Insights on the Future of App Marketing with John Koetsier, 2017-05)

---

## 3. Tools

Dates show the first and last mention in the metrics material.
Status notes come from the web checks in section 4.

### Subscription analytics and paywall testing
- RevenueCat (2020 to 2026): source of truth for trials,
  revenue, LTV per install, cohorts, country and plan splits,
  Apple Ads keyword revenue, Experiments for paywall tests.
  Free to $2.5k monthly tracked revenue, then 1%.
- Adapty (2022 to 2026): same jobs as RevenueCat; LTV per
  install, Apple Ads data.
- Superwall (2022 to 2026): remote paywalls and price tests.
- Qonversion, Apphud, Purchasely (2023 to 2024): alternatives.
- RevenueCat State of Subscription Apps (2023 to 2026): the
  main subscription benchmark report.

### Product analytics and session replay
- Firebase Analytics (2020 to 2026): free starting point,
  events, A/B Testing, Remote Config, Crashlytics.
- Mixpanel (2020 to 2026): funnels, cohorts, daily email
  alerts. Free plan now 1M events a month.
- Amplitude (2020 to 2026): funnels, segments, experiments.
- PostHog (2024 to 2026): events, feature flags, A/B tests,
  surveys, session replay in one tool.
- Microsoft Clarity (2024 to 2026): free recordings, heatmaps.
- Smartlook (2024): session recording, 3,000 free sessions.
- Google Analytics 4 and Google Tag Manager (2018 to 2026):
  website and funnel events, imported as Google Ads conversions.
- Cloudflare Web Analytics (2026): free, shows AI assistant
  referral traffic by user agent.
- Google Search Console (2024 to 2026): branded search lift.

### Attribution and deep links
- AppsFlyer (2017 to 2026): MMP, OneLink, fraud tools, free
  Benchmarks site. Zero plan: 12k free conversions first year.
- Adjust (2018 to 2026): MMP, SKAN conversion value mapping.
- Singular (2020 to 2025): MMP, ROI Index of ad networks.
- Branch (2018 to 2026): deep links and attribution.
- Airbridge (2023 to 2025): MMP and cheaper deep links,
  Firebase Dynamic Links migration.
- Tenjin (2023 to 2025): MMP with hosted data warehouse.
- Kochava (2020 to 2024): MMP, listed as an option.
- Meta SDK, Aggregated Event Measurement, Conversions API
  (2020 to 2026): Meta attribution without an MMP.
- SKAdNetwork and AdAttributionKit (2020 to 2026): Apple's
  privacy attribution. AdAttributionKit is the successor.
- AdServices (2021 to 2026): Apple Ads attribution API.
- App Store Connect campaign links and custom product pages
  (2020 to 2026): free per-source tracking on iOS.
- Google Play Console acquisition reports and UTM links
  (2019 to 2026): Android source and keyword data.

### Store data and market intelligence
- App Store Connect (2017 to 2026): downloads by source type,
  app referrer, proceeds, subscription events, peer group
  benchmarks. Overhauled March 2026 with 100+ new metrics.
- Google Play Console (2019 to 2026): acquisition, retention,
  peer groups, store listing experiments.
- Sensor Tower (2018 to 2026): competitor downloads and
  revenue. Now owns data.ai (formerly App Annie).
- Appfigures, AppMagic (2022 to 2026): cross-check estimates,
  country revenue, RPI by category.
- Mobile Action (2016 to 2024): estimates for small apps.
- SimilarWeb (2025): competitor web traffic and SDK stacks.
  Unreliable for App Store links.
- AppsFlyer Benchmarks (2020 to 2025): retention, CPI, IPM by
  category.
- App Signals (2026): the host's own lightweight App Store
  Connect dashboard (disclosed as his product).

### Modelling, warehousing and reporting
- Google Sheets (2018 to 2026): break-even sheets, LTV power
  curves, funnel models.
- Pollen VC calculators (2017 to 2022): LTV, payback and cash
  flow models.
- Snowflake, Tableau, Looker, Amazon QuickSight, Snowplow,
  Supabase (2020 to 2025): warehouse and BI once data grows.
- ChatGPT, Gemini, Claude, Codex (2024 to 2026): analyse
  exports, rank cancellation reasons, write joining scripts.

### Web-to-app
- Web2Wave, FunnelFox (2024 to 2025): web funnel analytics.
- Stripe, Paddle (2025 to 2026): web payments and data.

### Retired or renamed (do not set up new)
- Firebase Dynamic Links: shut down 25 August 2025.
- Facebook Analytics: shut down 30 June 2021.
- Flurry: retired by Yahoo in 2024.
- App Annie / data.ai: acquired by Sensor Tower, March 2024.
- iAd attribution: returns no data since 7 February 2023.
- Apple Search Ads: renamed Apple Ads on 14 April 2025.
- TUNE (named 2017): not seen in recent videos; not checked.

---

## 4. Freshness

Web checks run on 18 November 2026. Apple and Google pages
were preferred; where only secondary sources were found, that
is stated.

### Labels for every rule
- R1 funnel equation: Current. Repeated in 2026.
- R2 funnel benchmarks: Current. Same bands in 2024 to 2026.
- R3 RPI break-even: Current. The bar rose from $1 to $3.
- R4 payback and ROAS rule: Current.
- R5 cross-check and blended view: Current.
- R6 stage-based attribution stack: Current.
- R7 analytics before traffic: Current. Timeless.
- R8 cohort LTV curves: Current.
- R9 peer benchmarks: Current. Strengthened by the March 2026
  App Store Connect peer benchmarks.
- R10 retention and renewals: Current.
- R11 "How did you hear about us?": Current.
- R12 incrementality: Current.
- R13 short KPI list and cadence: Current.
- R14 segmentation: Current.
- R15 Apple Ads keyword revenue: Current, with the September
  2026 attribution change noted in the rule.
- R16 test sizing: Current.
- R17 paywall view near 100%: Current.
- R18 ATT and SKAN or AdAttributionKit: Check first. Policy
  and frameworks keep moving.
- R19 third-party estimates: Current. Tool names changed.
- R20 web-to-app measurement: Current. US link-out fees are
  still in court.
- R21 tracked links per source: Current.
- R22 aha moment and activation: Current.
- R23 cash flow on proceeds: Current. Check your own payout
  terms.
- R24 revenue over vanity metrics: Current. Timeless.
- R25 store conversion by page view and source: Check first.
  Mostly 2019 to 2022 and App Store Connect metrics changed in
  March 2026.
- R26 organic versus paid mix: Check first. Targets differ
  across videos.
- R27 ad-fraud policy: Check first. Few, mostly older videos.
- R28 AI on your own data: Current.

### Dead (with reason)
- D1. "Install an MMP before any paid spend" (2021 to 2023
  videos). Newer videos (2024 to 2026) say start with one
  channel and its own SDK, and add an MMP when channels
  multiply. Kept view: R6.
- D2. "$1 revenue per download is enough to buy users" and
  "$1 CPI is a good benchmark" (2018 to 2023). 2026 videos set
  a $3 RPI floor and quote CPIs of $2 to $5. Kept view: R3.
- D3. "Treat SKAN as the main iOS source of truth for Meta"
  (2023 to 2024). A September 2026 video says use the Meta SDK,
  avoid SKAN where you can, and sanity-check against App Store
  Connect. Vendor docs say Meta app campaigns can now run
  without configuring SKAN events. SKAN still matters for
  cross-network views (R18).
- D4. "Decide whether to show the ATT prompt at all" (2021).
  Every newer video says show it if you advertise. Kept view:
  R18.
- D5. "Ask how users heard about you after the paywall"
  (2023). Newer videos put it before registration or as the
  last question before the paywall. Kept view: R11.
- D6. "Keep iAd attribution for users below iOS 14.3" (2021).
  Apple's iAd attribution API returns no data after 7 February
  2023. Use AdServices.
- D7. Firebase Dynamic Links for referral and creator tracking
  (2021 to 2022). Google shut the service on 25 August 2025.
  Use universal links, App Links or a deep-link vendor.
- D8. Facebook Analytics as a free starter tool (2019 to
  2021). Shut down 30 June 2021.
- D9. Flurry as the analytics SDK (2014). Retired by Yahoo in
  2024.
- D10. App Annie for your own and competitor data (2016 to
  2021). App Annie became data.ai and was bought by Sensor
  Tower in March 2024.
- D11. "Prepare for Google's Privacy Sandbox on Android"
  (2023 to 2024). Google announced on 17 October 2025 that it
  is retiring most Privacy Sandbox APIs on Chrome and Android,
  including Attribution Reporting, Topics and SDK Runtime.
- D12. Free-tier figures: RevenueCat free to about $10k MTR
  (2022) and Mixpanel free to about 100k users (2022).
  RevenueCat is now free to $2.5k MTR; Mixpanel's free plan
  is 1M events a month.
- D13. ATT forecast that opt-in would fall to about 15% once
  every app asked (2021). Later videos quote 25 to 40%, and
  industry figures put it near 35 to 38% in 2025 to 2026.

### What the web checks found
- App Tracking Transparency (since 2021): still required to
  track across other companies' apps and sites. Opt-in about
  35% in Q2 2025 and 38% in Q1 2026 (Adjust, via secondary
  sources). An alternative EU prompt with iOS 27.2 was
  reported for late 2026; not confirmed on Apple's site in
  this check. Supports R18.
- SKAdNetwork and AdAttributionKit: Apple's developer docs
  describe interoperability. Ad network IDs work across both
  and one impression wins each conversion. AdAttributionKit
  arrived with iOS 17.4 and grew at WWDC 2025. No SKAN
  deprecation date is announced. R18 should cover both.
- Apple Search Ads became Apple Ads on 14 April 2025, after
  Apple said Apple Ads would register with AdAttributionKit.
- Apple Ads attribution (AdServices) changes from 1 September
  2026: timestamps on all claims; no attribution for ad groups
  using age or gender targeting (Apple changelog, MMP
  bulletins). Added to R15.
- App Store Connect analytics, March 2026: 100+ new metrics,
  In-App Purchase and subscription data, peer group benchmarks
  for download-to-paid conversion and proceeds per download,
  and (per secondary coverage) cohorts by download date and
  source. Supports R8, R9, R13. Older manual Sales and Trends
  exports (2022) still work but are less needed.
- US external purchase links after the 30 April 2025 ruling:
  the Ninth Circuit largely upheld the injunction in December
  2025 and left room for a reasonable fee; the stay was
  reversed in April 2026; the fee was still unsettled as of
  about May 2026. Check before you build fee maths into R20.
- Meta AEM: vendor docs say app campaigns no longer need SKAN
  event setup and more events are available; sources conflict
  on how AEM uses SKAN data. Treat the 88-installs and 72-hour
  guidance in R18 as Check first.
- Google Privacy Sandbox: most APIs retired on 17 October
  2025 (D11).
- Firebase Dynamic Links: shut 25 August 2025 (D7).
- data.ai: acquired by Sensor Tower on 18 March 2024 (D10).
- Facebook Analytics: closed 30 June 2021 (D8).
- Flurry: retired in 2024 (D9).
- Pricing: RevenueCat free to $2.5k MTR then 1%; Mixpanel
  free to 1M monthly events; AppsFlyer Zero gives 12k free
  conversions in year one (D12).
- Not separately checked: custom product page limits,
  product page optimisation and in-app events. 2026 videos
  still use custom product pages for attribution (R15).

---

## 5. Review checklist

Score each yes or no. Drawn only from Current rules.

1. Is there a written funnel equation (downloads x
   install-to-trial x trial-to-paid x price or LTV) with the
   weakest step named? (R1)
2. Are install-to-trial, trial-to-paid and install-to-paid
   tracked and compared with benchmarks for the same business
   model, about 5 to 10%, 30 to 40% and 2%? (R2, R9)
3. Does first open to paywall view sit close to 100%, or is
   the gap explained? (R17)
4. Is revenue per install known from proceeds, and is every
   CPI or CPA target at or below it? (R3, R23)
5. Is there a written payback rule (for example $1 back as
   $1.20 within 3 months) applied to each channel or keyword?
   (R4)
6. Were analytics events live for every onboarding screen,
   the paywall view, the aha event and purchases before paid
   traffic started? (R7, R22)
7. Are ad platform numbers cross-checked monthly against App
   Store Connect sources and own revenue data, with paid
   judged on blended spend versus revenue? (R5)
8. Does the attribution stack fit the stage: platform SDK for
   one or two channels, an MMP once channels multiply or spend
   passes about $10k to $15k a month? (R6)
9. Does onboarding ask "How did you hear about us?" before the
   paywall and store the answer? (R11)
10. Is LTV tracked per install cohort as a cumulative curve
    with early read-outs (D0 or D1, D7, D30)? (R8)
11. Are D1, D7 and D30 retention and annual renewal compared
    with the category, and is new revenue split from renewals?
    (R10)
12. Are A/B tests sized by users per variant, limited to one
    change, and judged on revenue or LTV? (R16)
13. Does every channel, creator and Apple Ads ad group have
    its own tracked link or custom product page tied to
    revenue? (R15, R21)
14. Is there a short KPI view with a daily alert, release
    dates marked and a weekly review? (R13)
15. Is revenue segmented by country, plan and acquisition
    source? (R14)
