# Google Play Console checklist

Rules change. Check the linked Google help pages before relying on any number here.
Last reviewed: November 2026.

## 1. Account setup (once)

- [ ] Account type chosen: **Personal** or **Organization** (an organization account needs a
      D-U-N-S number).
- [ ] Developer name: **UHK Studios**. It can differ from your legal name and can be
      changed later (changes are reviewed).
- [ ] Legal name and address come from the linked Google Payments profile and must be
      verified before publishing.
- [ ] For a personal account, Google Play shows your **legal name, country and developer
      email** on your developer page. Your full address is shown if you sell anything
      (paid apps or in-app purchases).
- [ ] Contact email and phone verified.
- [ ] Developer email set (public, e.g. `[SUPPORT EMAIL]`).
- [ ] Website set: `https://khamosh132.github.io/company-info/`.
- [ ] Payments profile + merchant account set up if any app will have purchases or a
      subscription.

Help: [Required information to create a Play Console developer account](https://support.google.com/googleplay/android-developer/answer/13628312)

## 2. The 12-tester rule (personal accounts)

Personal accounts created after 13 November 2023 must run a **closed test** with
**at least 12 testers who stay opted in for 14 days in a row** before they can apply
for production access.

Tips:
- [ ] Line up 12+ testers **before** starting (family, friends, colleagues, tester
      communities). Ask for 15–20 in case some drop out.
- [ ] Testers need a Google account, must accept the opt-in link **and** install the app.
- [ ] Tell testers not to leave the test before day 14.
- [ ] Ship a solid build on day 1. Push real updates during the test, not tiny ones.
- [ ] Keep notes of feedback. The production-access form asks what testers found and
      what you changed.
- [ ] Use the **internal testing** track for your own quick checks. It doesn't count
      toward the 14 days.

Help: [App testing requirements for new personal developer accounts](https://support.google.com/googleplay/android-developer/answer/14151465)

## 3. Developer page (optional, after the first app is live)

You need at least one published app to create a developer page.

- [ ] Developer icon: 512×512 32-bit PNG → `brand/icons/play-developer-icon-512.png`
- [ ] Header image: 4096×2304, JPG or 24-bit PNG **without** transparency →
      `store/graphics/play-developer-header-4096x2304.jpg`
- [ ] Short promotional text → see `developer-profile.md`
- [ ] Featured app chosen

Help: [Create or update your developer profile](https://support.google.com/googleplay/android-developer/answer/9873827)

## 4. Every app, before the first release

**App content** (Policy → App content):
- [ ] Privacy policy URL (see `legal/` and the GitHub Pages site)
- [ ] App access (give reviewers a test login if anything is behind a sign-in)
- [ ] Ads: does the app show ads? Yes/No
- [ ] Content rating questionnaire
- [ ] Target audience and content (age groups)
- [ ] Data safety form (must match the privacy policy and what the app's SDKs collect)
- [ ] Government app / financial features / health declarations if they apply
- [ ] News app declaration (usually No)

**Store listing:**
- [ ] App name (max 30 characters)
- [ ] Short description (max 80 characters)
- [ ] Full description (max 4000 characters)
- [ ] App icon: 512×512, 32-bit PNG, square (Google rounds the corners itself, so no
      rounded frame or drop shadow in the artwork)
- [ ] Feature graphic: 1024×500
- [ ] Phone screenshots: at least 2 (more for tablets if supported)
- [ ] Category and tags
- [ ] Contact email, website, privacy policy link

**Release:**
- [ ] App signed with Play App Signing (keep the **upload key** backed up somewhere safe,
      never in a public repo)
- [ ] Target API level meets Google's current requirement (check before each release)
- [ ] Package name final (it can never change after the first upload)
- [ ] Version code bumped for every upload

## 5. Kids apps (ages under 13: Little Play Hub, ColorPop Kids mode)

If the target audience includes children, the app falls under Google Play's
**Families policy**:

- [ ] Choose the target age groups honestly (e.g. "Ages 5 and under").
- [ ] Ads only through SDKs that are **Families self-certified**; no personalised ads
      for children.
- [ ] No collection of personal info from children without what the law requires
      (COPPA in the US, GDPR in the EU, other local laws).
- [ ] Purchases and external links sit behind a **parent gate**.
- [ ] Use `legal/privacy-policy-kids-template.md`.

Help: search "Google Play Families policy" in the Play Console Help Center for the
current rules and the list of self-certified ad SDKs.

## 6. Ongoing

- [ ] Reply to reviews (use a friendly, consistent signature: "— UHK Studios")
- [ ] Watch Android vitals (crashes, ANRs)
- [ ] Re-check the target API level deadline every year
- [ ] Keep each app's Data safety form updated when you add an SDK
