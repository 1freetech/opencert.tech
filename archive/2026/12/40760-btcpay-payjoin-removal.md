{
  "wordpress_id": 40760,
  "title": "BTCPay Server Removes Payjoin Support Over Duplicate-Payment Risk",
  "url": "https://bitcoinversus.tech/2026/12/05/btcpay-server-removes-payjoin-duplicate-payment-risk-december-2026/",
  "date": "2026-12-05T10:06:27",
  "status": "publish",
  "featured_media": 40758,
  "cover": {
    "source": "https://commons.wikimedia.org/wiki/File:De_Waag_Bitcoin.jpg",
    "author": "Targaryen",
    "license": "CC BY-SA 3.0",
    "style": "licensed authentic editorial photography",
    "dimensions": [
      1200,
      630
    ],
    "watermark": "not applied",
    "original_visual_inspection": true
  },
  "sources": [
    "https://github.com/btcpayserver/btcpayserver/pull/7899",
    "https://github.com/bitcoin/bips/pull/2383",
    "https://blog.btcpayserver.org/btcpay-server-1-0-4-0/",
    "https://docs.btcpayserver.org/Payjoin/",
    "https://www.nobsbitcoin.com/how-to-use-coinjoin-and-payjoin-with-btcpay-server/"
  ],
  "qa": {
    "words": 459,
    "internal_links": 4,
    "footer": 33935,
    "photo": 40759,
    "social": "1743663188296499359; historical post; exact URL independently linked by No Bullshit Bitcoin, direct X retrieval unsuccessful",
    "youtube": "-Wrqv6nSmAM; official historical tutorial metadata verified, playback untested",
    "public_server": {
      "status": 200,
      "visibility": "public",
      "canonical": "https://bitcoinversus.tech/2026/12/05/btcpay-server-removes-payjoin-duplicate-payment-risk-december-2026/",
      "og": "https://bitcoinversus.tech/wp-content/uploads/2026/12/btcpay-payjoin-removal-cover.jpg",
      "missing_alt": 0
    },
    "desktop_mobile_visual": "not tested",
    "watermark": "open",
    "historical_multimedia_review": "standard embed blocks reviewed in preceding 10 posts 40742,40731,40721,40705,40698,40695,40691,40684,40465,40187; no exact URL repetition",
    "smartchart_review": "not completed; no quantitative chart needed",
    "lieTracker_review": "not completed",
    "dedup": "WordPress Payjoin search and repository search; distinct event"
  },
  "rotation": "Bitcoin-only override; no cursor writes performed"
}

<!-- wp:paragraph -->
<p>BTCPay Server removed its Payjoin sending and receiving implementation from the development branch on December 3, 2026: maintainer Nicolas Dorier merged <a href="https://github.com/btcpayserver/btcpayserver/pull/7899">pull request #7899</a> after identifying difficult payment-accounting edge cases. On December 4, <a href="https://github.com/bitcoin/bips/pull/2383">a separate merged change</a> removed BTCPay Server from the implementation list in BIP78. The changes do not disable ordinary Bitcoin payments or alter the network’s consensus rules.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The project originally introduced Payjoin support in <a href="https://blog.btcpayserver.org/btcpay-server-1-0-4-0/">version 1.0.4.0 in April 2020</a>. This week’s decision concerns the application’s implementation, not the existence of the broader protocol. A merge into the development branch is also distinct from deployment to every merchant’s installed server.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Why a privacy feature creates an accounting challenge</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>In a conventional on-chain payment, a customer funds a transaction and sends an output to the merchant. Payjoin allows the recipient to contribute an input to the same transaction. This weakens the common blockchain-analysis assumption that all inputs in one transaction belong to the same owner. It does not provide a guarantee of anonymity.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The earlier BTCPay implementation coordinated this process using the first Payjoin protocol, BIP78. Its <a href="https://docs.btcpayserver.org/Payjoin/">historical user guide</a> explains the workflow. The following official 2020 demonstration is included as archival context, not as current setup instructions:</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=-Wrqv6nSmAM","type":"video","providerNameSlug":"youtube","responsive":true} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=-Wrqv6nSmAM
</div></figure>
<!-- /wp:embed -->

<!-- wp:paragraph -->
<p>Dorier explained that a customer might interpret a delayed payment as unsuccessful and initiate another one. The original fallback transaction could then be published later, producing an unintended duplicate. He concluded that maintaining a safe solution would require additional complexity.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":40759,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/btcpay-payjoin-bitcoin-pos-historical.jpg?w=768" alt="A Bitcoin point-of-sale terminal displaying a completed payment." class="wp-image-40759" /><figcaption class="wp-element-caption">Historical Bitcoin point-of-sale terminal, October 2016; not identified as a BTCPay Server installation. Photo: <a href="https://commons.wikimedia.org/wiki/File:Bitcoin_Point_Of_Sale.jpg">Martijnw</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Upgrade implications for merchants</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The merged change eliminates Payjoin checkout and wallet controls, the server endpoint and related Greenfield API properties. Its database migration also removes stored Payjoin locks and scheduled fallback transactions. Merchants using the old functionality should reconcile unresolved payments before deploying a build containing the migration and consult the release notes for their installed version.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The decision also reflects a change in client compatibility. Bull Bitcoin moved to Payjoin v2, whereas the removed implementation used v1. BitcoinVersus.tech previously reported on <a href="https://bitcoinversus.tech/2026/11/07/bull-bitcoin-payjoin-default-onchain-buy-sell-trading-utxo-consolidation-2026/">Bull Bitcoin’s default Payjoin trading workflow</a>, which is separate from BTCPay’s removed integration.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>For historical perspective, developer Uncle Rockstar shared a BTCPay privacy demonstration in January 2024, as documented by <a href="https://www.nobsbitcoin.com/how-to-use-coinjoin-and-payjoin-with-btcpay-server/">No Bullshit Bitcoin</a>. The original post below predates this week’s removal:</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://twitter.com/r0ckstardev/status/1743663188296499359","type":"rich","providerNameSlug":"twitter","responsive":true} -->
<figure class="wp-block-embed is-type-rich is-provider-twitter wp-block-embed-twitter"><div class="wp-block-embed__wrapper">
https://twitter.com/r0ckstardev/status/1743663188296499359
</div></figure>
<!-- /wp:embed -->

<!-- wp:paragraph -->
<p>Other recent engineering coverage includes <a href="https://bitcoinversus.tech/2026/11/27/nucula-23-dollar-open-hardware-bitcoin-cashu-nfc-payment-terminal-2026/">Nucula’s payment terminal</a>, <a href="https://bitcoinversus.tech/2026/11/22/bitcoin-spscand-silent-payments-electrum-private-scanner-2026/">silent payment scanning</a> and <a href="https://bitcoinversus.tech/2026/12/05/bitcoin-safe-241-psbt-previous-transaction-fee-verification/">Bitcoin-Safe’s transaction verification changes</a>. The BTCPay decision illustrates the engineering tradeoff between additional privacy functionality and maintaining dependable merchant payment state. Payjoin remains available in other implementations.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><small>Featured photograph: <a href="https://commons.wikimedia.org/wiki/File:De_Waag_Bitcoin.jpg">De Waag Bitcoin</a>, Targaryen, April 2013, <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>; cropped to 1200 × 630. Historical merchant acceptance photograph, not an image of the current software change.</small></p>
<!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->