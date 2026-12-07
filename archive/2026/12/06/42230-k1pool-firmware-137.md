# K1Pool Releases ASIC Firmware 1.37 With Encrypted Stratum V2 and Mining Pause Controls

Published: 2026-12-06T20:09:48
WordPress: 42230
URL: https://bitcoinversus.tech/2026/12/06/k1pool-gminer-asic-firmware-137-stratum-v2-mining-pause-december-2026/
Cover: 42290, 1200×630 WebP, 139496 bytes.
Publication explicitly requested despite outstanding QA: three unverified social profile URLs, incomplete multimedia and responsive verification, full SmartChart review not confirmed. Rotation cursor unchanged pending full QA.

<!-- wp:social-links {"size":"has-small-icon-size","layout":{"type":"flex","justifyContent":"center"}} --><ul class="wp-block-social-links has-small-icon-size"><!-- wp:social-link {"url":"https://x.com/1BitcoinVersus","service":"x","label":"BitcoinVersus.tech on X"} /--><!-- wp:social-link {"url":"https://www.linkedin.com/company/bitcoin-versus/","service":"linkedin","label":"BitcoinVersus.tech on LinkedIn"} /--><!-- wp:social-link {"url":"https://www.instagram.com/bitcoinversus/","service":"instagram","label":"BitcoinVersus.tech on Instagram"} /--><!-- wp:social-link {"url":"https://www.youtube.com/channel/UCVeF1tTHYdtYarY3QHWwEyQ","service":"youtube","label":"BitcoinVersus.tech on YouTube"} /--></ul><!-- /wp:social-links -->

<!-- wp:paragraph -->
<p>K1Pool announced version 1.37 of its SHA-256 ASIC firmware on December 4, 2026: the combined changes in versions 1.36 and 1.37 introduce encrypted Stratum V2 connections, mining pause and resume controls, persistent event records and expanded temperature diagnostics. The <a href="https://k1pool.org/news">announcement</a> builds on the pool’s firmware collaboration with GMiner. <a href="https://asic.tools/en/news/k1pool-gminer-137-stratum-v2-pause-december4/">ASIC.tools reported</a> the release on December 5.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Protecting the miner-to-pool connection</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Bitcoin ASICs do more than calculate hashes. Their controllers receive mining jobs and submit shares to a pool, so the reliability and security of their network connection also affect operations. The <a href="https://stratumprotocol.org/specification/04-protocol-security/">Stratum V2 security specification</a> describes authenticated encryption that protects message integrity and confidentiality. An operator must still configure an appropriate endpoint and authenticate the intended pool.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Encrypted transport should not be confused with independent block-template construction. Stratum V2 includes multiple protocol functions, and the introduction of a secure connection alone does not establish that a particular firmware implements all of them. Nor does a software release demonstrate an increase in the silicon’s raw hashrate or energy efficiency.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":42283,"sizeSlug":"full","linkDestination":"none"} -->
<figure class="wp-block-image size-full"><img src="https://bitcoinversus.tech/wp-content/uploads/2026/12/k1pool-firmware-smartchart.png" alt="Logical schematic of pool, miner controller, hashboards, pause controls and event logging" class="wp-image-42283"/><figcaption class="wp-element-caption">SmartChart: conceptual control and telemetry relationships, not measured performance. Source: <a href="https://k1pool.org/news">K1Pool’s December 4 release</a>. <a href="https://bitcoinversus.tech/wp-content/uploads/2026/12/k1pool-firmware-smartchart.png">View full resolution</a>.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Pause and resume without a restart</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The new dashboard controls allow supported miners to suspend and resume hashing without a full system restart, according to the release coverage. This can simplify temporary interruptions for maintenance or demand management. However, a paused machine is not necessarily electrically isolated: its controller and cooling equipment may continue consuming electricity.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>A useful operational test compares pool-side accepted shares, local hashrate and measured input power before, during and after a pause. The difference between idle power and normal mining power establishes the actual load reduction. No particular power saving can be inferred from the announcement alone.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":42261,"sizeSlug":"full","linkDestination":"none"} -->
<figure class="wp-block-image size-full"><img src="https://bitcoinversus.tech/wp-content/uploads/2026/12/k1pool-article-542-3.webp" alt="Dashboard pause status, accepted pool work and electrical meter readings." class="wp-image-42261"/><figcaption class="wp-element-caption">Three independent measurements for assessing pause behavior. Credit: <a href="https://asic.tools/en/news/k1pool-gminer-137-stratum-v2-pause-december4/">ASIC.tools</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>; unmodified.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=NlGUB8cn_S8","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=NlGUB8cn_S8
</div><figcaption class="wp-element-caption">GMiner's June 2025 developer demonstration provides historical firmware context; it does not demonstrate version 1.37. <a href="https://www.youtube.com/watch?v=NlGUB8cn_S8">Watch on YouTube</a>.</figcaption></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Thermal diagnostics for BM1370 hardware</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The preceding version 1.36 introduced a persistent event journal and a diagnostic map for supported BM1370-equipped hashboards. The <a href="https://k1pool.org/asic-firmware">firmware documentation</a> describes how the map relates temperature readings to the physical arrangement of chips. It also warns that some early BM1370 revisions may produce unreliable readings.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The release builds on earlier development documented in <a href="https://bitcoinversus.tech/2026/09/27/k1pool-firmware-1-30-downclocks-individual-hot-asic-chips/">K1Pool’s individual-chip frequency controls</a>. Other firmware projects have addressed similar operational issues, including <a href="https://bitcoinversus.tech/2026/09/27/braiins-os-26-09-1-fixes-t5-sensor-mining-pauses/">Braiins OS sensor-related pauses</a>, <a href="https://bitcoinversus.tech/2026/10/09/luxos-whatsminer-m50s-m60-bt1968-fan-control-fixes/">LuxOS fan controls</a> and <a href="https://bitcoinversus.tech/2026/09/28/canaan-avalon-a16xp-300-ths-air-cooled-mining/">Canaan Avalon A16XP air-cooled hardware</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>For operators evaluating third-party firmware, the important questions are whether the exact miner and board revision are supported, what warranty implications apply, and whether accepted work and electrical measurements remain consistent during testing. A controlled trial on a compatible machine offers more useful evidence than a dashboard screenshot alone.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Version 1.37 therefore represents an improvement in the available control and communication features for compatible hardware. Whether those features translate into better fleet availability or lower operating expenditure depends on deployment conditions and independently measured performance.</p>
<!-- /wp:paragraph -->

<!-- wp:social-links {"size":"has-small-icon-size","layout":{"type":"flex","justifyContent":"center"}} --><ul class="wp-block-social-links has-small-icon-size"><!-- wp:social-link {"url":"https://x.com/1BitcoinVersus","service":"x","label":"BitcoinVersus.tech on X"} /--><!-- wp:social-link {"url":"https://www.linkedin.com/company/bitcoin-versus/","service":"linkedin","label":"BitcoinVersus.tech on LinkedIn"} /--><!-- wp:social-link {"url":"https://www.instagram.com/bitcoinversus/","service":"instagram","label":"BitcoinVersus.tech on Instagram"} /--><!-- wp:social-link {"url":"https://www.youtube.com/channel/UCVeF1tTHYdtYarY3QHWwEyQ","service":"youtube","label":"BitcoinVersus.tech on YouTube"} /--></ul><!-- /wp:social-links -->

<!-- wp:block {"ref":33935} /-->