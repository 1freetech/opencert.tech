{
  "wordpress_id": 40806,
  "title": "Espresso Reports 17-Second Bitcoin Quantum-Resistance Experiment, but Security Remains Unproven",
  "url": "https://bitcoinversus.tech/2026/12/05/espresso-pqsb-bitcoin-17-second-quantum-resistance-experiment-december-2026/",
  "date": "2026-12-05T10:34:44",
  "status": "publish",
  "featured_media": 40804,
  "cover": {
    "source": "https://commons.wikimedia.org/wiki/File:M3_Macbook_Pro_14_inch_Space_Grey_model.jpg",
    "author": "Kyu3a",
    "license": "CC BY-SA 4.0",
    "style": "licensed authentic photography",
    "dimensions": [
      1200,
      630
    ],
    "watermark": "not applied",
    "original_visual_inspection": "not independently retrieved; source metadata and uploaded image dimensions verified"
  },
  "sources": [
    "https://github.com/EspressoSystems/PQSB",
    "https://medium.com/@espressosys/the-first-practical-path-to-quantum-safe-bitcoin-1b07632c5bbc",
    "https://cointelegraph.com/news/espresso-clocks-average-quantum-resistant-bitcoin-test",
    "https://bitcoinmagazine.com/news/espresso-systems-quantum-safe-bitcoin-pqsb"
  ],
  "qa": {
    "words": 453,
    "internal_links": 4,
    "footer": 33935,
    "photo": 40805,
    "social": "Reddit 1yctpkv source content retrieved; interactive display untested",
    "youtube": "HjROUqO3bbM indexed metadata; direct page inaccessible; playback untested",
    "public_server": {
      "status": 200,
      "visibility": "public",
      "canonical": "https://bitcoinversus.tech/2026/12/05/espresso-pqsb-bitcoin-17-second-quantum-resistance-experiment-december-2026/",
      "og": "https://bitcoinversus.tech/wp-content/uploads/2026/12/espresso-pqsb-bitcoin-m3-cover.jpg",
      "missing_alt": 0
    },
    "desktop_mobile_visual": "not tested",
    "watermark": "open",
    "historical_multimedia_review": "standard embed blocks checked for previous ten Bitcoin posts; no exact URL reuse",
    "smartchart_review": "not completed",
    "lieTracker_review": "not completed",
    "dedup": "WordPress Espresso search and repository PQSB search returned no matches",
    "security": "experimental and disputed; no independent cryptographic verification; researcher benchmark attributed; no audit claimed"
  },
  "rotation": "Bitcoin-only override; no cursor writes performed"
}

<!-- wp:paragraph -->
<p>Espresso Systems disclosed experimental Bitcoin transaction research on December 4, 2026: its Practical Quantum Safe Bitcoin (PQSB) project reports an average puzzle-solving time of 17.1 seconds across five Apple M3 MacBook Pro trials. The <a href="https://github.com/EspressoSystems/PQSB">published implementation and benchmark records</a> also identify experimental transactions mined on Bitcoin mainnet under existing consensus rules. The result does not establish that Bitcoin is now quantum-safe.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The research addresses a specific problem: Bitcoin’s current scripting capabilities cannot directly verify general-purpose hash-based signatures over the spending transaction. Espresso proposes an indirect method using precommitted secrets and a computational search. Its <a href="https://medium.com/@espressosys/the-first-practical-path-to-quantum-safe-bitcoin-1b07632c5bbc">announcement</a> describes this as an interim approach rather than a replacement for native post-quantum signature support.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Two implementations, different security assumptions</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The 17.1-second laptop figure pertains to PQSB-legacy, with a claimed 124-bit classical forgery-resistance target. It measures the search component, not complete wallet setup, signature assembly or confirmation. Legacy transactions use nonstandard scripts and typically require direct submission to a cooperating miner. The repository records a legacy experiment in block 978,560.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>A separate SegWit implementation is designed to satisfy ordinary relay policy. The repository reports mainnet experiments at 80, 88 and 91 bits of classical forgery resistance, which are distinct from the laptop benchmark. <a href="https://cointelegraph.com/news/espresso-clocks-average-quantum-resistant-bitcoin-test">Cointelegraph reports</a> that an 88-bit experiment took 147 seconds of puzzle search on an RTX 5090. These security figures are the researchers’ estimates, not independently verified resistance to a practical quantum attack.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":40805,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/espresso-pqsb-rtx-5090.png?w=1024" alt="Side view of a Palit GeForce RTX 5090 graphics card" class="wp-image-40805" /><figcaption class="wp-element-caption">An RTX 5090 model, illustrative of the GPU class used in the research; not the actual test card. Photo: <a href="https://commons.wikimedia.org/wiki/File:Palit_GeForce_RTX_5090_Gamerock_20250530_HOF3992.png">PantheraLeo1359531</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>The announcement was shared with the Bitcoin community in this December 4 Reddit post. Its claims should be read alongside the limitations in the research repository:</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.reddit.com/r/Bitcoin/comments/1yctpkv/the_first_practical_path_to_quantumsafe_bitcoin/","type":"rich","providerNameSlug":"reddit","responsive":true} -->
<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
https://www.reddit.com/r/Bitcoin/comments/1yctpkv/the_first_practical_path_to_quantumsafe_bitcoin/
</div></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">A successful transaction is not a security audit</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>On December 5, Cointelegraph added criticism from developer Albert Renshaw, who argues that the construction may not withstand the assumed quantum attacker. His <a href="https://x.com/Valuable/status/2128962218729558108">published objection</a> concerns the protection of transactions during the period before confirmation. The claim requires further cryptographic analysis. Espresso itself describes the software as experimental and unaudited. Mainnet acceptance demonstrates compatibility with the tested spending rules, not immunity to forgery.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The following December 1 video provides broader context on the distinction between theoretical cryptanalysis and a demonstrated break of Bitcoin’s signature system. It predates the PQSB announcement.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=HjROUqO3bbM","type":"video","providerNameSlug":"youtube","responsive":true} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=HjROUqO3bbM
</div></figure>
<!-- /wp:embed -->

<!-- wp:paragraph -->
<p>BitcoinVersus.tech previously covered <a href="https://bitcoinversus.tech/2026/12/02/fireblocks-post-quantum-bitcoin-pqb-mara-slipstream-gpu-cost-december-2026/">Fireblocks’ earlier experimental approach</a>, <a href="https://bitcoinversus.tech/2026/12/05/bitcoin-developers-post-quantum-signature-proposals-january-2027/">the developers’ January 2027 proposal target</a>, <a href="https://bitcoinversus.tech/2026/12/05/early-bitcoin-mining-rewards-dormancy-december-2026/">early mining reward movements</a> and <a href="https://bitcoinversus.tech/2026/12/05/bitcoin-safe-241-psbt-previous-transaction-fee-verification/">wallet transaction verification</a>. PQSB adds evidence that existing scripts can support unusual experimental spending constructions, but its security assumptions and operational limitations must be resolved before treating it as a custody solution.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><small>Featured photograph: <a href="https://commons.wikimedia.org/wiki/File:M3_Macbook_Pro_14_inch_Space_Grey_model.jpg">M3 MacBook Pro</a>, Kyu3a, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>; cropped to 1200 × 630. Illustrative hardware photograph.</small></p>
<!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->