# Verizon and Samsung Run Cell-Site Routing and Radio Software on Shared Servers

WordPress ID: 48926
Status: publish (WordPress readback)
URL: https://bitcoinversus.tech/2026/12/11/verizon-samsung-commercial-vran-edge-servers-december-2026/
Featured media: 48479
Excerpt: Verizon and Samsung activated commercial sites where Xeon 6 servers can run radio processing and cell-site routing on shared hardware.

QA: official Samsung and independent trade reporting corroborate the news. WordPress saved content contains separate photo, Reddit and YouTube embeds; LinkedIn story embed removed. Public URL retrieval failed in external web tool; actual playback, mobile layout, exact watermark visual comparison and full SmartChart catalog review remain unverified. Rotation not advanced.

## Final saved Gutenberg source

<!-- wp:social-links {"size":"has-small-icon-size","layout":{"type":"flex","justifyContent":"center"}} --><ul class="wp-block-social-links has-small-icon-size"><!-- wp:social-link {"url":"https://x.com/1BitcoinVersus","service":"x","label":"BitcoinVersus.tech on X"} /--><!-- wp:social-link {"url":"https://www.linkedin.com/company/bitcoin-versus/","service":"linkedin","label":"BitcoinVersus.tech on LinkedIn"} /--><!-- wp:social-link {"url":"https://www.facebook.com/122175482126649990","service":"facebook","label":"BitcoinVersus.tech on Facebook"} /--><!-- wp:social-link {"url":"https://www.instagram.com/bitcoinversus.tech/","service":"instagram","label":"BitcoinVersus.tech on Instagram"} /--><!-- wp:social-link {"url":"https://www.youtube.com/channel/UCVeF1tTHYdtYarY3QHWwEyQ","service":"youtube","label":"BitcoinVersus.tech on YouTube"} /--></ul><!-- /wp:social-links -->

<!-- wp:paragraph -->
<p>Verizon and Samsung <a href="https://news.samsung.com/global/verizon-and-samsung-launch-sites-with-next-generation-vran">announced on December 10</a> that commercial cell sites are operating with Samsung’s virtualized radio access network on Intel Xeon 6 processors. The deployment runs on HPE ProLiant Gen12 servers with a Wind River cloud platform. At those sites, the same compute platform can run the software that processes radio traffic and the software that routes it away from the site. The companies did not say how many sites went live or where they are located.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">What moves onto the server</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The radio access network, or RAN, connects phones to the operator’s wider network. Virtualizing the RAN moves some signal processing and scheduling into software on servers. It does not replace the antennas or radio hardware. A virtualized cell-site router handles a different job: forwarding packets between the cell site and the transport network. Running the two together can reduce the need for separate boxes, but it also makes the server’s resource limits and availability matter to both workloads.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":48922,"sizeSlug":"full","linkDestination":"none"} -->
<figure class="wp-block-image size-full"><img src="https://bitcoinversus.tech/wp-content/uploads/2026/12/verizon-samsung-vran-photo.webp" alt="Historic Verizon mobile cellular trailer, antenna mast and generator in San Francisco." class="wp-image-48922"/><figcaption class="wp-element-caption"><em>A temporary Verizon cell site in San Francisco in 2012, not one of the December rollout locations. <a href="https://commons.wikimedia.org/wiki/File:Mobile_Cellular_Site.jpg">Jnavas2 / Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>; resized and branded in a separate border under the same license.</em></figcaption></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>A shared host has to keep the radio schedule predictable while the router moves traffic. Radio software has short deadlines; a delay during a busy period can degrade service even when average processor utilization looks manageable. Operators therefore need to check how the system behaves under load and how it recovers when a shared host fails. The design is related to the software split in <a href="https://bitcoinversus.tech/2026/10/10/open-source-5g-satellite-ocudu-26-10/">open-source 5G radio stacks</a>, but virtualization alone does not establish that components from any vendor can be swapped in.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=p1pQKEmv55g","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=p1pQKEmv55g
</div><figcaption class="wp-element-caption"><em>Samsung Networks’ earlier MWC demonstration provides background on vRAN and Xeon 6. It does not show the December activation. <a href="https://www.youtube.com/watch?v=p1pQKEmv55g">Watch the original.</a></em></figcaption></figure>
<!-- /wp:embed -->

<!-- wp:paragraph -->
<p>The transition from two servers to one at higher-capacity sites is also described in <a href="https://www.fierce-network.com/wireless/verizon-and-samsung-light-next-generation-vran">Fierce Network's December 10 reporting</a>. Earlier discussion of the same architecture focused on whether general-purpose processors could replace dedicated baseband computing equipment.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.reddit.com/r/amd_fundamentals/comments/1qsqs1g/intel_and_samsung_add_to_pressure_on_purposebuilt/","type":"rich","providerNameSlug":"reddit","responsive":true} -->
<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
https://www.reddit.com/r/amd_fundamentals/comments/1qsqs1g/intel_and_samsung_add_to_pressure_on_purposebuilt/
</div><figcaption class="wp-element-caption"><em>February 2026 community discussion of Samsung and Intel's earlier single-server vRAN milestone; historical context rather than evidence of December's rollout. <a href="https://www.reddit.com/r/amd_fundamentals/comments/1qsqs1g/intel_and_samsung_add_to_pressure_on_purposebuilt/">Read the discussion.</a></em></figcaption></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">What the capacity and efficiency figures measure</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Samsung and Verizon reported 2.5 times the cell capacity and 1.75 times the performance per watt versus a fourth-generation Xeon baseline in Verizon’s live network. The configuration put frequency-division duplex cells, which use separate frequencies for sending and receiving, and time-division duplex cells, which alternate between sending and receiving on shared spectrum, on one server. The companies say the latter configuration used nine Massive MIMO radios. Massive MIMO uses many antenna elements to handle multiple signal paths.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The figures describe a company-reported comparison, not a prediction that a phone will download 2.5 times faster or that a whole site will use 43 percent less electricity. The announcement does not publish enough detail about traffic, measurement periods or which equipment was counted in the power measurement to make either inference. Likewise, the capacity result is not directly comparable with the <a href="https://bitcoinversus.tech/2026/10/05/networking-nokia-ai-ran-20-percent-spectral-efficiency/">spectral-efficiency figure Nokia reported in a separate trial</a>: capacity describes the traffic a configuration can support, while spectral efficiency normalizes data rate by the bandwidth used.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The December activation follows a <a href="https://news.samsung.com/global/samsung-achieves-another-industry-first-virtualized-ran-milestone-accelerating-ai-native-6g-ready-networks">previous call on the newer platform</a>. It is also separate from <a href="https://bitcoinversus.tech/2026/10/15/verizon-ericsson-outdoor-6g-field-call/">Verizon and Ericsson’s outdoor 6G research call</a> and <a href="https://bitcoinversus.tech/2026/11/08/deepsig-ocudu-ai-ran-dgx-spark-brooklyn-6g-summit-2026/">DeepSig’s radio-processing demonstration</a>. Samsung describes field trials in which software predicts which transmission settings are likely to work under current radio conditions. Better predictions could mean fewer failed transmissions and fewer retries. The announcement does not say whether each newly activated site runs those AI features or how much processor time they need during peak traffic. The next useful comparison would measure busy-hour traffic, full-site power and recovery time against a matched site with separate equipment.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><em>Cover: contextual archival server infrastructure, BalticServers.com / <a href="https://commons.wikimedia.org/wiki/File:BalticServers_data_center.jpg">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>; resized and branded under the same license. Not a Verizon deployment photograph.</em></p>
<!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->

<!-- wp:social-links {"size":"has-small-icon-size","layout":{"type":"flex","justifyContent":"center"}} --><ul class="wp-block-social-links has-small-icon-size"><!-- wp:social-link {"url":"https://x.com/1BitcoinVersus","service":"x","label":"BitcoinVersus.tech on X"} /--><!-- wp:social-link {"url":"https://www.linkedin.com/company/bitcoin-versus/","service":"linkedin","label":"BitcoinVersus.tech on LinkedIn"} /--><!-- wp:social-link {"url":"https://www.facebook.com/122175482126649990","service":"facebook","label":"BitcoinVersus.tech on Facebook"} /--><!-- wp:social-link {"url":"https://www.instagram.com/bitcoinversus.tech/","service":"instagram","label":"BitcoinVersus.tech on Instagram"} /--><!-- wp:social-link {"url":"https://www.youtube.com/channel/UCVeF1tTHYdtYarY3QHWwEyQ","service":"youtube","label":"BitcoinVersus.tech on YouTube"} /--></ul><!-- /wp:social-links -->
