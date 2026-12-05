{
  "wordpress_id": 40695,
  "title": "Bitcoin-Safe 2.4.1 Adds Previous-Transaction Verification Before Calculating Fees",
  "url": "https://bitcoinversus.tech/2026/12/05/bitcoin-safe-241-psbt-previous-transaction-fee-verification/",
  "date": "2026-12-05T07:22:51",
  "status": "publish",
  "featured_media": 40694,
  "cover": {
    "style": "authentic licensed photography",
    "dimensions": [
      3232,
      2016
    ],
    "author": "Gage Skidmore",
    "license": "CC BY-SA 3.0",
    "source": "https://commons.wikimedia.org/wiki/File:Two_Trezor_One_hardware_wallets_and_a_5BTC_Casascius_physical_coin_by_Gage_Skidmore.jpg",
    "watermark": "not applied; local DNS resolution failed",
    "original_visual_inspection": true,
    "target_dimensions": "not 1200x630"
  },
  "sources": [
    "https://github.com/andreasgriffin/bitcoin-safe/releases/tag/2.4.1",
    "https://github.com/andreasgriffin/bitcoin-safe/releases/tag/2.4.0",
    "https://bips.dev/174/",
    "https://bitcoin-safe.org/en/"
  ],
  "qa": {
    "words": 496,
    "internal_links": 4,
    "footer": 33935,
    "video": "8n8lPfZZQPY; saved, playback untested",
    "social_embed": "not included; no verified relevant individual social post selected",
    "signed_out_access": "web fetch failed",
    "mobile_desktop_visual": "not tested",
    "historical_media_review": "incomplete",
    "smartchart_review": "incomplete; no chart created",
    "lieTracker_review": "incomplete"
  },
  "rotation": "Bitcoin-only editorial override; no cursor change"
}

<!-- wp:paragraph -->
<p>Bitcoin-Safe released <a href="https://github.com/andreasgriffin/bitcoin-safe/releases/tag/2.4.1">version 2.4.1</a> on December 2, introducing an additional transaction integrity check: the desktop wallet now verifies the inputs of a partially signed Bitcoin transaction against their full previous transactions before calculating fees. The security correction, credited to contributor tcp-raw, follows the November 29 release of version 2.4.0.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Bitcoin-Safe is an open-source wallet coordinator for hardware-based single-signature and multisignature storage. The latest change addresses a particularly important responsibility of wallet software: presenting accurate information about the transaction a user is being asked to authorize.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Why previous transactions matter</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Unlike a conventional account-based payment system, Bitcoin spends individual outputs from earlier transactions. Each input references a previous transaction identifier and an output index. The referenced output contains a value and the conditions for spending it.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>A Bitcoin transaction fee is the difference between the total value of the inputs and the combined value of its new outputs, including any change returned to the sender. An illustrative transaction spending 100,000 satoshis and creating outputs totaling 99,000 satoshis pays a fee of 1,000 satoshis. For that calculation to be meaningful, the wallet must establish the actual values of the referenced outputs.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The <a href="https://bips.dev/174/">BIP174 specification</a> defines the partially signed Bitcoin transaction format, or PSBT. It allows multiple software and hardware components to collaborate on a transaction without requiring them to share private keys. PSBT metadata can contain information about previous transactions, but a wallet must not treat unverified metadata as authoritative. Comparing the supplied data against the referenced transaction provides an additional integrity check.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">A broader cold-storage maintenance update</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The preceding <a href="https://github.com/andreasgriffin/bitcoin-safe/releases/tag/2.4.0">2.4.0 release</a> introduced a key-health plugin that records hardware-signer activity and supports message signing. The application can also import public wallet information and supported labels from Sparrow, Electrum, Wasabi, Specter Desktop and Ledger Live.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>These features are relevant to users managing multiple devices. A two-of-three multisignature wallet can authorize payments using any two of three designated signing keys. Periodic checks help identify unavailable signers before they are needed, but do not replace secure backups or recovery testing. The project demonstrates its existing multisignature workflow in the following video, originally published in May 2025:</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=8n8lPfZZQPY","type":"video","providerNameSlug":"youtube","responsive":true} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=8n8lPfZZQPY
</div></figure>
<!-- /wp:embed -->

<!-- wp:paragraph -->
<p>Other additions include combining transaction inputs from multiple wallets, exporting a wallet-and-signer overview for inheritance planning, and resuming interrupted compact-filter synchronization. These changes improve the management of existing wallets rather than changing Bitcoin’s consensus rules.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Related developments include <a href="https://bitcoinversus.tech/2026/12/02/passport-core-240-miniscript-taproot-message-signing-security-december-2026/">Passport Core’s Miniscript support</a>, <a href="https://bitcoinversus.tech/2026/11/22/liana-wallet-16-bitcoin-inheritance-taproot-bip138-security-2026/">Liana’s inheritance and backup improvements</a>, <a href="https://bitcoinversus.tech/2026/12/01/taprim-taproot-bitcoin-wallet-spending-policy-miniscript-november-2026/">Taprim’s experimental spending-policy analysis</a> and <a href="https://bitcoinversus.tech/2026/11/27/nucula-23-dollar-open-hardware-bitcoin-cashu-nfc-payment-terminal-2026/">Nucula’s open-hardware payment terminal</a>. Each addresses a different component of Bitcoin transaction management.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The December 2 release notes do not document confirmed financial losses or assign a vulnerability severity score. The verified development is a software-level fee-validation correction, not a change to Bitcoin’s cryptographic security. Users can consult the <a href="https://bitcoin-safe.org/en/">official project website</a> for supported signers and download instructions.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><small>Featured photograph: <a href="https://commons.wikimedia.org/wiki/File:Two_Trezor_One_hardware_wallets_and_a_5BTC_Casascius_physical_coin_by_Gage_Skidmore.jpg">Two Trezor One hardware wallets and a 5BTC Casascius physical coin</a>, Gage Skidmore, <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>. Illustrative historical photograph, not a depiction of the new software release.</small></p>
<!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->