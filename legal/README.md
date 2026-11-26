# Legal templates

> These are starting templates, not legal advice. Laws differ by country and change.
> Have them checked if an app handles payments, accounts, health data or children's data,
> or when you start earning seriously.

| File | Use for |
|---|---|
| `privacy-policy-template.md` | General apps (Warranty Vault, Stand Up, launcher, audiobook player…) |
| `privacy-policy-kids-template.md` | Apps aimed at children (Little Play Hub, ColorPop) |
| `terms-of-service-template.md` | Apps with purchases, subscriptions or user accounts |

The hosted versions in `docs/privacy/` are built from these templates. Keep them in sync.

## How to adapt a policy for an app

1. List every SDK in the app (`pubspec.yaml` / Unity packages): ads, analytics, crash
   reporting, billing, Firebase, RevenueCat, etc.
2. For each one, note what it collects (each SDK publishes this, usually in a
   "Google Play Data safety" page).
3. Delete the sections in the template that don't apply; keep the ones that do.
4. Make the **Data safety form** in Play Console say exactly the same thing.
5. Update the "Last updated" date whenever you change it.

## Placeholders to fill

- `[CONTACT EMAIL]`: a public support address
- `[LEGAL NAME]`: the name of the person or company responsible (for a personal Play
  account, Google already shows your legal name on the store)
- `[COUNTRY]`: where you're based
