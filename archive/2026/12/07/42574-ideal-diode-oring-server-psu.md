# How Ideal-Diode ORing Keeps Redundant Server Power Supplies From Backfeeding

Published: 2026-12-07T07:12:05
WordPress: 42574
URL: https://bitcoinversus.tech/2026/12/07/ideal-diode-oring-redundant-server-power-supplies-backfeed-explained/
Cover: 42752, 1200×630 WebP, original photorealistic editorial illustration. Publication explicitly authorized with disclosed QA exceptions: missing verified Facebook profile, actual responsive rendering and playback unverified. Four social icons in each row. No full QA claim.

<!-- wp:social-links {"size":"has-small-icon-size","layout":{"type":"flex","justifyContent":"center"}} --><ul class="wp-block-social-links has-small-icon-size"><!-- wp:social-link {"url":"https://x.com/1BitcoinVersus","service":"x","label":"BitcoinVersus.tech on X"} /--><!-- wp:social-link {"url":"https://www.linkedin.com/company/bitcoin-versus/","service":"linkedin","label":"BitcoinVersus.tech on LinkedIn"} /--><!-- wp:social-link {"url":"https://www.instagram.com/bitcoinversus/","service":"instagram","label":"BitcoinVersus.tech on Instagram"} /--><!-- wp:social-link {"url":"https://www.youtube.com/channel/UCVeF1tTHYdtYarY3QHWwEyQ","service":"youtube","label":"BitcoinVersus.tech on YouTube"} /--></ul><!-- /wp:social-links -->

<!-- wp:paragraph -->
<p>A server equipped with two power supplies has a problem that a single-supply computer does not: both sources must be able to deliver electricity to the same system without allowing a failed supply to pull down the healthy one. Power-path isolation, commonly called ORing, makes that redundancy possible. It is a distinct engineering function from converting AC into DC, distributing current among supplies, or limiting inrush current when a module is inserted.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"id":42585,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="https://bitcoinversus.tech/wp-content/uploads/2026/12/dell-server-psu-padgriffin-cc-by-4.png" alt="Removable Dell 550 W server power supply" class="wp-image-42585"/><figcaption class="wp-element-caption">A genuine photograph of a Dell redundant server power module. Photo: Padgriffin, <a href="https://commons.wikimedia.org/wiki/File:Dell_Server_PSU.png">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>; unmodified.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Why a second power supply is not enough</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Imagine two AC-to-DC modules feeding a common DC bus. If their outputs are simply joined and one develops an internal short, energy from the other module may flow into the fault. Isolation components limit this reverse path. A properly designed redundant arrangement allows a healthy source to continue supplying the load when the other becomes unavailable. The actual behavior depends on the fault and the design of the protection circuit.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>In conventional diode ORing, each positive supply feeds the bus through a diode oriented toward the load. A reverse-biased diode prevents substantial backflow into a source at a lower voltage. A <a href="https://www.edn.com/fundamentals-of-power-system-oring/">Texas Instruments engineering article on power-system ORing</a> explains how this approach can be implemented in the supply, the backplane or the load assembly.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Why modern systems use controlled MOSFETs</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A conducting diode has a forward voltage drop, so some electrical power becomes heat inside the component. A low-resistance MOSFET controlled to emulate diode behavior can reduce that loss. The control circuit monitors the voltage difference across the power path, allowing forward current and responding to attempted reverse flow. <a href="https://www.analog.com/en/resources/technical-articles/a-low-loss-replacement-for-an-oring-diode.html">Analog Devices describes</a> how its LT4351 controller implements this approach and how additional switches can provide other isolation functions.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=yKoy4QVnUNA","type":"video","providerNameSlug":"youtube","responsive":true} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=yKoy4QVnUNA
</div><figcaption class="wp-element-caption">Texas Instruments explains ideal-diode principles for reverse-current and reverse-polarity protection; this is background rather than a specific server repair procedure.</figcaption></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Isolation, load sharing and hot swapping are different</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The ORing controller does not, by itself, guarantee that two modules contribute equal current. Some supplies use an active current-sharing interface; others use a controlled output-voltage characteristic or operate in primary/standby mode. The chosen architecture determines how the workload is distributed during normal operation.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Hot-swap circuitry addresses a related but separate problem: connecting a module or load with discharged capacitance can produce a large current transient. A suitably designed controller limits this transient and can provide fault protection. <a href="https://www.ti.com/en-us/product-category/power-management/power-protection-switches-controllers/ideal-diode-oring-controllers">TI’s power-path controller overview</a> distinguishes source redundancy and reverse-current protection from other system protection requirements.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">What redundancy means at rack level</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A 1+1 design is redundant only within its rated load and specified operating conditions. Both modules must be supported by the system, and the surviving path must be able to supply the complete required load. Independent upstream feeds can address additional failure modes; two modules connected to the same upstream circuit do not eliminate that common dependency.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.reddit.com/r/HomeDataCenter/comments/1xp2b9k/redundant_dc_power_supply_for_rack/","type":"rich","providerNameSlug":"reddit","responsive":true} -->
<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
https://www.reddit.com/r/HomeDataCenter/comments/1xp2b9k/redundant_dc_power_supply_for_rack/
</div><figcaption class="wp-element-caption">A home data center discussion illustrates questions about the location of ORing circuitry in redundant power assemblies. It is community context, not a validated engineering specification.</figcaption></figure>
<!-- /wp:embed -->

<!-- wp:paragraph -->
<p>Related infrastructure topics include <a href="https://bitcoinversus.tech/2026/12/03/eaton-powerwave-2-800a-aluminum-busway-december-2026/">rack power distribution</a>, <a href="https://bitcoinversus.tech/2026/12/06/advanced-energy-adh1100-1100w-400v-50v-dc-dc-converter-december-2026/">DC-to-DC conversion</a>, <a href="https://bitcoinversus.tech/2026/11/29/stn-chronoscale-odessa-ai-campus-65mw-285mw-750-million-november-2026/">data center power capacity</a> and <a href="https://bitcoinversus.tech/2026/11/26/oseec-033-vfd-line-reactors-dc-link-chokes-harmonics/">power-conditioning fundamentals</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>A technician assessing redundancy should consult the equipment manufacturer’s documented configuration and authorized maintenance procedure, rather than infer fault tolerance from the number of installed supplies. Power-path isolation is the electrical foundation of many redundant designs, but system-level availability also depends on capacity, protection, upstream feeds and maintenance practices.</p>
<!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->

<!-- wp:social-links {"size":"has-small-icon-size","layout":{"type":"flex","justifyContent":"center"}} --><ul class="wp-block-social-links has-small-icon-size"><!-- wp:social-link {"url":"https://x.com/1BitcoinVersus","service":"x","label":"BitcoinVersus.tech on X"} /--><!-- wp:social-link {"url":"https://www.linkedin.com/company/bitcoin-versus/","service":"linkedin","label":"BitcoinVersus.tech on LinkedIn"} /--><!-- wp:social-link {"url":"https://www.instagram.com/bitcoinversus/","service":"instagram","label":"BitcoinVersus.tech on Instagram"} /--><!-- wp:social-link {"url":"https://www.youtube.com/channel/UCVeF1tTHYdtYarY3QHWwEyQ","service":"youtube","label":"BitcoinVersus.tech on YouTube"} /--></ul><!-- /wp:social-links -->