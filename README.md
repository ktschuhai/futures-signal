# FUTURES SIGNAL 0.9

## What's new
- Carries forward the 0.8 watchlist management and ticker autocomplete.
- Updates the connection panel to SSI FastConnect V3.
- Clearly shows that SSI Market Data approval is pending; no live data is fabricated.
- Keeps local device storage and PWA update behavior.
- Backend health endpoints report `pending_provider_approval` until the SSI entitlement and protocol are confirmed.

## SSI connection status
The user has submitted a FastConnect V3 experience request. This build does **not** contain a working SSI connector yet. Implementation requires SSI to confirm:
1. Market Data entitlement for the user's account/application.
2. REST/WebSocket authentication and subscription protocol.
3. VN30F1M active contract symbol and index/stock subscription codes.
4. Permitted fields (including bid/ask, trades, volume, OI where applicable), data delay, quotas and usage terms.
5. Whether the service and required market-data rights are free.

After SSI replies, implement the connector in the backend using the official current documentation. Never place API Secret, password, OTP or PIN in the public static frontend or GitHub repository. Keep secrets in backend environment variables. Do not enable order/trading scopes.

## Deploy
Upload the contents of `FuturesSignal_MVP` to the existing GitHub repository and commit. Keep the existing repository and GitHub Pages URL. After deployment, hard-refresh with Ctrl+F5. Existing local browser storage is preserved; do not clear site data.

## Important limitations
- GitHub Pages serves a static frontend; it cannot securely hold API secrets or run a persistent WebSocket backend.
- The live connector will require a backend host reachable over HTTPS/WSS. A free hosting option can be evaluated after SSI confirms access and terms; no paid service is assumed.
- Desktop and iPhone local data remain device-specific unless a separate sync design is implemented.
- The application does not place orders and does not treat demo/manual snapshots as realtime market data.
