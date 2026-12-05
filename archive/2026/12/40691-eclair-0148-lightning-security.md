{
  "wordpress_id": 40691,
  "title": "Eclair 0.14.8 Patches Lightning Node Security Flaws and Requires Bitcoin Core 32",
  "url": "https://bitcoinversus.tech/2026/12/05/eclair-0148-lightning-security-bitcoin-core-32-december-2026/",
  "date": "2026-12-05T07:19:04",
  "status": "publish",
  "featured_media": 40688,
  "cover": {
    "style": "licensed photography",
    "source": "https://commons.wikimedia.org/wiki/File:Bitcoin_on_Laptop_Keyboard.jpg",
    "author": "Satheesh Sankaran",
    "license": "CC BY 2.0",
    "source_dimensions": [
      3248,
      2166
    ],
    "uploaded_dimensions": [
      1024,
      683
    ],
    "approved_watermark": "not applied: local network DNS failure"
  },
  "qa": {
    "saved_content": true,
    "internal_links": 4,
    "youtube": "qvykVgiM5XA saved; playback untested",
    "footer": 33935,
    "public_visual_mobile_desktop": "not tested",
    "social": "searched; no directly relevant individual announcement found",
    "review_previous_ten": "incomplete",
    "smartchart_review": "incomplete; no chart required for qualitative story"
  },
  "rotation": "Bitcoin-only override; no cursor change"
}

<!-- wp:paragraph -->
<p>ACINQ released <a href="https://github.com/ACINQ/eclair/releases/tag/v0.14.8">Eclair 0.14.8</a> on December 3, two days after <a href="https://github.com/ACINQ/eclair/releases/tag/v0.14.7">version 0.14.7</a>: the latest Bitcoin Lightning Network node update corrects security-related software defects and raises the required Bitcoin Core version to the 32.x series. ACINQ recommends upgrading because hostile network participants could exploit some of the issues addressed by the releases.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>For operators, that dependency change matters just as much as the patch itself. Eclair handles payment channels, while Bitcoin Core provides the underlying blockchain view. Updating the Lightning service without first preparing its Bitcoin backend could leave the operator with an unsupported configuration. ACINQ says later Bitcoin Core versions may work but have not received extensive testing.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Payment channels have a software state as well as a blockchain state</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A Lightning payment channel is funded by a Bitcoin transaction. Subsequent payments alter the distribution of funds through signed commitments rather than requiring a new on-chain transaction for every payment. Routing nodes must track those commitments accurately, including conditional payments known as hashed timelock contracts, or HTLCs.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Splicing allows a channel’s capacity to change through an on-chain funding transaction while preserving the channel relationship. ACINQ demonstrated the practical benefit in its <a href="https://acinq.co/blog/phoenix-splicing-update">Phoenix splicing introduction</a>. The following earlier interview explains the architecture behind that functionality; it is not a recording of the December security announcement.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=qvykVgiM5XA","type":"video","providerNameSlug":"youtube","responsive":true} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=qvykVgiM5XA
</div></figure>
<!-- /wp:embed -->

<!-- wp:paragraph -->
<p>The December 1 update corrected channel-state handling during splicing, among other changes. According to <a href="https://bitcoinops.org/en/newsletters/2026/12/04/">Bitcoin Optech’s December 4 technical summary</a>, two of the fixes address unsafe interactions with remote channel peers and the retention of payment information associated with previous channel commitments. Other fixes address memory consumption and payment-relay accounting.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The December 3 <a href="https://github.com/ACINQ/eclair/blob/master/docs/release-notes/eclair-v0.14.8.md">release changelog</a> adds corrections to the post-restart HTLC cleanup process and to attribution-data decryption for long payment routes. These are implementation failures rather than demonstrated breaks in Bitcoin’s cryptographic primitives.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">The operational implications</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Lightning security depends on retaining sufficient information to enforce the correct channel balance if cooperative operation fails. A node that crashes or loses relevant state can face consequences beyond ordinary payment downtime. BitcoinVersus.tech has examined related problems in its coverage of <a href="https://bitcoinversus.tech/2026/12/01/bitcoin-lightning-development-kit-durable-monitor-state-urgent-recovery-fees-november-2026/">LDK’s durable channel monitoring</a> and <a href="https://bitcoinversus.tech/2026/12/01/lnd-historical-confirmations-channel-closure-persistence-november-2026/">LND’s confirmation tracking</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>This is also distinct from the <a href="https://bitcoinversus.tech/2026/11/21/eclair-lightning-batch-size-zero-memory-dos-fixed-0-14-1-2026/">earlier Eclair memory-exhaustion disclosure</a>. That vulnerability involved a different release and should not be confused with the December fixes. Our <a href="https://bitcoinversus.tech/2026/11/30/ride-the-lightning-01518-beta-bitcoin-node-session-security-november-2026/">Ride The Lightning security coverage</a> addresses another layer of the node software stack.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>ACINQ states that existing channels do not need to be closed for the upgrade. Operators should follow the official release instructions, including checking the release signature and confirming the Bitcoin backend is synchronized and supported before resuming normal Lightning operation. The announcement does not establish that funds were stolen in the wild.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The immediate significance is operational: Eclair operators have a security update to install and a backend compatibility requirement to satisfy. Neither release changes Bitcoin’s base-layer consensus rules.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><small>Featured photograph: <a href="https://commons.wikimedia.org/wiki/File:Bitcoin_on_Laptop_Keyboard.jpg">Bitcoin on Laptop Keyboard</a>, Satheesh Sankaran, <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>; resized by the hosting platform. Illustrative, not a photograph of an Eclair installation.</small></p>
<!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->