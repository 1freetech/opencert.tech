{
  "wordpress_id": 40799,
  "title": "Core Lightning 26.12rc3 Fixes Channel Closing and Splice Stalls",
  "url": "https://bitcoinversus.tech/2026/12/05/core-lightning-2612rc3-channel-closing-splice-stalls-december-2026/",
  "date": "2026-12-05T10:31:50",
  "status": "publish",
  "featured_media": 40794,
  "cover": {
    "source": "https://commons.wikimedia.org/wiki/File:CSIRO_ScienceImage_2042_A_row_of_computer_servers_in_a_server_rack.jpg",
    "author": "CSIRO",
    "license": "CC BY 3.0",
    "style": "licensed professional photography",
    "dimensions": [
      1200,
      630
    ],
    "watermark": "not applied",
    "original_visual_inspection": true
  },
  "sources": [
    "https://github.com/ElementsProject/lightning/releases/tag/v26.12rc3",
    "https://bitcoinops.org/en/newsletters/2026/12/04/",
    "https://freedom.tech/posts/2026-12-02-core-lightning/",
    "https://njump.me/nevent1qqsgmacypc3wnfr7y52t7eu3uyeez4t8fxrtfc378k4gnn0f03az6mgzyzfzj3thn7fl6zeht8c32l3an73q707jf39c72702gx2eajf4amk6wfd57m"
  ],
  "qa": {
    "words": 475,
    "internal_links": 4,
    "footer": 33935,
    "photo": 40795,
    "social": "X 2126461150770631163 indexed announcement of preceding RC2, not RC3; direct retrieval unsuccessful. RC3 Nostr post indexed on official profile and linked in article.",
    "youtube": "_oaJc4ISzTE indexed title/description verified; historical chanbackup discussion; playback untested",
    "public_server": {
      "status": 200,
      "visibility": "public",
      "canonical": "https://bitcoinversus.tech/2026/12/05/core-lightning-2612rc3-channel-closing-splice-stalls-december-2026/",
      "og": "https://bitcoinversus.tech/wp-content/uploads/2026/12/core-lightning-rc3-infrastructure-cover.jpg",
      "missing_alt": 0
    },
    "desktop_mobile_visual": "not tested",
    "watermark": "open",
    "historical_multimedia_review": "Standard embed blocks checked for preceding ten posts 40760,40742,40731,40721,40705,40698,40695,40691,40684,40465 and RC2 story 38215. No exact URL reuse in inspected blocks.",
    "smartchart_review": "not completed; no quantitative chart needed",
    "lieTracker_review": "not completed",
    "dedup": "WordPress and repository exact RC3 search returned no matches; RC2 coverage explicitly distinguished"
  },
  "rotation": "Bitcoin-only override; no cursor writes performed"
}

<!-- wp:paragraph -->
<p>Core Lightning published its third 26.12 release candidate on December 2, 2026: the <a href="https://github.com/ElementsProject/lightning/releases/tag/v26.12rc3">signed pre-release</a> includes fixes for experimental cooperative channel closing and payment-channel stalls during splicing. Five contributors independently rebuilt the release files and signed the checksum manifest, according to the project. This is a test build, not the final production release.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The December 2 <a href="https://njump.me/nevent1qqsgmacypc3wnfr7y52t7eu3uyeez4t8fxrtfc378k4gnn0f03az6mgzyzfzj3thn7fl6zeht8c32l3an73q707jf39c72702gx2eajf4amk6wfd57m">Blockstream announcement on Nostr</a> encourages operators to report issues found on test nodes. Its November 27 announcement below concerns the preceding RC2 and provides context for the release cycle.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://x.com/Blockstream/status/2126461150770631163","type":"rich","providerNameSlug":"twitter","responsive":true} -->
<figure class="wp-block-embed is-type-rich is-provider-twitter wp-block-embed-twitter"><div class="wp-block-embed__wrapper">
https://x.com/Blockstream/status/2126461150770631163
</div></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Closing and modifying payment channels</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Lightning channels hold bitcoin in on-chain funding outputs while participants update their balances using off-chain transactions. Splicing changes the funding arrangement of an existing channel, such as adding or withdrawing capacity, without treating it as an entirely new payment relationship. During certain stages, the peers temporarily suspend updates to the channel. RC3 corrects a situation where a late announcement signature could stall that process.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The experimental simple-close mechanism also receives corrections. These cover balances smaller than a satoshi, validation of the counterparty’s signature and closing script, identification of closing transactions on-chain, and the fee comparison used for delayed broadcasting. Such details matter because a cooperative close must produce a transaction both parties can accept and Bitcoin can settle. The feature remains experimental.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":40795,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/core-lightning-raspberry-pi-node-hardware.jpg?w=1024" alt="Raspberry Pi 4 single-board computer" class="wp-image-40795" /><figcaption class="wp-element-caption">A Raspberry Pi 4, illustrative low-power node hardware; not the machine used to build RC3. Photo: <a href="https://commons.wikimedia.org/wiki/File:Raspberry_Pi_4_Computer.jpg">Libreravi</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Release integrity and operational testing</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Independent reproducible builds let different contributors compare the outputs generated from the same source code. Signed checksum manifests help operators establish that downloaded files match the published artifacts. They do not, by themselves, guarantee the absence of software defects. RC3 also changes test scheduling to reduce excessive memory pressure in address-sanitizer jobs and distributes integration tests according to their measured durations.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>A separate limitation concerns Validating Lightning Signer: the release omits its VLS Docker image because the project reports that a released VLS version cannot yet sign splices required by lightningd. Node operators relying on external signers should consult their compatibility documentation before testing.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The following historical engineering discussion explains Core Lightning’s channel-backup plugin. It is not a demonstration of RC3 or a substitute for the project’s current <a href="https://docs.corelightning.org/docs/backup">backup documentation</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=_oaJc4ISzTE","type":"video","providerNameSlug":"youtube","responsive":true} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=_oaJc4ISzTE
</div></figure>
<!-- /wp:embed -->

<!-- wp:paragraph -->
<p>This release follows our coverage of <a href="https://bitcoinversus.tech/2026/11/30/core-lightning-2612rc2-static-linux-builds-adaptive-payment-routing-november-2026/">RC2’s static Linux builds</a>, alongside <a href="https://bitcoinversus.tech/2026/12/05/eclair-0148-lightning-security-bitcoin-core-32-december-2026/">Eclair’s security updates</a>, <a href="https://bitcoinversus.tech/2026/12/01/bitcoin-lightning-development-kit-durable-monitor-state-urgent-recovery-fees-november-2026/">LDK’s durable channel monitoring</a> and <a href="https://bitcoinversus.tech/2026/12/01/lnd-historical-confirmations-channel-closure-persistence-november-2026/">LND’s confirmation tracking fixes</a>. Together, these changes illustrate the engineering effort required to keep Lightning payment state consistent across different implementations.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The December 4 <a href="https://bitcoinops.org/en/newsletters/2026/12/04/">Bitcoin Optech newsletter</a> also discusses the candidate. For now, the appropriate milestone is validation on test infrastructure; the project has not declared RC3 the stable 26.12 release.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><small>Featured photograph: <a href="https://commons.wikimedia.org/wiki/File:CSIRO_ScienceImage_2042_A_row_of_computer_servers_in_a_server_rack.jpg">A row of computer servers in a server rack</a>, CSIRO, <a href="https://creativecommons.org/licenses/by/3.0/">CC BY 3.0</a>, cropped to 1200 × 630. Illustrative computing infrastructure, not Core Lightning’s build facility.</small></p>
<!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->