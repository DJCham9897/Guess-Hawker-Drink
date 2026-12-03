# Guess the Hawker Drink 猜猜小贩中心饮料

A quick, cute phone game for a Singapore–China cultural-exchange station.
Each phone shows a drink order in Singlish, such as "Teh halia", so nobody has
to hear it over a noisy room. The Game Master can still call it out for fun.
Each player taps the ingredients on their own phone and submits. A drink scores 1 point
only when every ingredient is exactly right. After 12 drinks the phone shows a
big final score on a little "receipt" for the Game Master.

- **One file:** `index.html` holds the whole game, including CSS, JavaScript and
  all the drawings. It makes no network requests, stores nothing on the phone and
  keeps working with no connection once it has loaded.
- **Works in:** iPhone Safari, Android Chrome and the WeChat in-app browser. It
  also works when opened straight from a file (see "Tablet backup").
- **Reverse mode:** shows a drink's ingredients so players can shout its name.

**Live link:** https://djcham9897.github.io/Guess-Hawker-Drink/
(GitHub Pages. The github.io host opened fine in WeChat from mainland China in
Nov 2026; retest closer to the trip.)
**QR code for that link:** [`qr/hawker-drink-qr.png`](qr/hawker-drink-qr.png), black on white with
high error correction. It points straight at the link, with no URL shortener.

## Running the station

1. Open the game on the Game Master's laptop.
2. Tap **Game Master: show the QR code**, or add `#qr` to the address. A big QR code of
   the page's own address appears.
3. Players scan it with WeChat or their camera and tap **Start**.
4. Each phone shows the drink to make, for example "Drink 4 of 12" with
   **Teh halia** and its picture on an order ticket. Calling it out is optional; players who
   can't hear just read it. The Chinese name and meaning appear after Submit.
5. At the end, players show their final score. **Restart** resets a phone for the
   next group.

When the game is opened straight from a file (for example from the offline kit
in `Games/`), the QR link is hidden, because phones can't reach a file on your
laptop. Use the hosted link or the offline mode below instead.

## Offline mode (no internet at the venue)

A QR code only holds a link, so the phones still have to fetch the page from
somewhere. Without internet, the laptop can serve the page over a local Wi-Fi:

1. Put the laptop and the players' phones on the same Wi-Fi. A phone hotspot or
   a pocket router works; campus Wi-Fi often blocks phone-to-laptop traffic.
2. In this folder, run (needs Python 3.7 or newer):

   ```bash
   python3 serve.py
   ```

   It prints the players' address and opens the QR screen in your browser.
   Allow Python through the firewall if your laptop asks.
3. On the QR screen, open **No internet here? Show a Wi-Fi QR code** and type the
   Wi-Fi name and password. Players scan code 1 with their **camera** to join the
   Wi-Fi, then code 2 to play.
4. If an Android phone won't load the page, turn off its mobile data for a
   moment. Some Android phones ignore a Wi-Fi network that has no internet.

## Tablet backup

- **Android tablet:** copy `index.html` onto it and open it with Chrome, for
  example from the Files app with "Open with" and then Chrome.
- **iPad or iPhone:** the Files app preview does **not** run JavaScript, so the
  game won't start there. Open the file in Microsoft Edge for iOS or an app with
  a built-in browser, or just use the hosted link before going offline.

## Editing drinks

Open `index.html` in any text editor. The `DRINKS` list is at the top of the first
`<script>`:

```js
{
  name: "Teh halia", zh: "姜茶（加炼奶）", art: "tehHalia",
  answers: [["tea", "ginger", "condensed"]],
  note: "Halia is Malay for ginger.",
  noteZh: "halia 是马来语的“姜”。"
},
```

- **`answers`:** lists every accepted set of ingredient ids, so a drink can have
  more than one. For example, Bandung accepts condensed **or** evaporated milk.
- **Ingredient ids:**
  - base: `coffee`, `tea`, `milo`, `soya`, `sugarcane`, `rose`, `barley`,
    `grassjelly`, `lime`, `ginger`
  - milk: `condensed`, `evaporated`
  - sugar: `sugar`, `lesssugar`, `moresugar`
  - extras: `ice`, `strong`, `weak`, `milopowder`
- **Button labels:** each ingredient has `sg` (the Singlish word, shown big) and
  `zh` (Singapore Chinese, shown small), for example `sg: "Siew dai", zh: "少甜"`.
  Group headings use the same two fields.
- **Pick-one groups:** the sugar levels go together (a phone can't pick Got sugar
  有糖 and Siew dai 少甜 at once), and so do Gao 厚 and Po 薄 (`strong`, `weak`).
- **Order:** the drinks are played in list order, and the list can be any length.
- **Typos:** if an id is mistyped, a red banner at the top of the page names the
  problem.

## Testing on your phone

On a laptop, in this folder, run `python3 serve.py` (or
`python3 -m http.server 8000`). Then open the printed `http://…:8000/` address on
a phone that's on the same Wi-Fi. To try it in WeChat, send the link to yourself
in 文件传输助手 (File Transfer) and open it there.

Before the trip, also test the real hosted link from mainland China, by scanning
it with WeChat. Many common free hosts are blocked or slow there.

## Credits

- **Illustrations:** original drawings made for this game.
- **Logo lettering:** outlines from Nunito Black and ZCOOL KuaiLe (SIL Open Font License 1.1).
- **QR encoder:** adapted from Project Nayuki's QR Code generator library (MIT License).
  The licence text is in `index.html`.
