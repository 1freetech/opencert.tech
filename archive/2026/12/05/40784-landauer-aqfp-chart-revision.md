# Revision — WordPress 40784: Landauer and AQFP

Date: 2026-12-05
Status: published; WordPress saved content readback verified.
URL: https://bitcoinversus.tech/2026/12/05/aqfp-sha256-simulation-landauer-limit-bitcoin-mining-follow-up/
Source: original July 2025 Figure 8 (media 14220), AQFP post 34207, November 25 post 35296, IEEE abstract 11520907. Reviewed all 100 SmartChart format descriptions (catalog 1–40, extension 41–80, docs 81–100). Did not inspect every rendered example image; public image fetch blocked. Removed media 40780 and 40782 from article. Restored original Figure 8; added updated log-line/scatter plot 40788 and logarithmic dumbbell 40789; reused auxiliary-inclusive sensitivity line chart 35285. QuickChart-rendered assets uploaded, 1200 × 720 metadata; independent visual inspection and public-page rendering unavailable. Original cover and embeds retained. Conditional model: annual crossing dates 2040/2036/2034 for 1 J/TH and 2104/2080/2071 for original illustrative reference, respectively (15%,21%,25%). No simulation substituted into commercial PEI. No rotation changes.

## Revised article

<!-- wp:paragraph --><p>A superconducting SHA-256 accelerator modeled at 0.001824 joules per terahash raises a question for the Bitcoin Mining Singularity: are we approaching the limits of computation, or merely the limits of today’s semiconductor architecture? The <a href="https://ieeexplore.ieee.org/abstract/document/11520907">IEEE study</a>, published online May 15, 2026 and in the November issue, offers a concrete research case to revisit the thermodynamic projections published by BitcoinVersus.Tech in July 2025. This is a follow-up analysis, not a newly announced hardware release.</p><!-- /wp:paragraph -->

<!-- wp:heading --><h2 class="wp-block-heading">Revisiting the original Landauer projection</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>Our <a href="https://bitcoinversus.tech/2025/07/24/proof-of-work-landauers-principle-and-the-absolute-limits-of-bitcoin-mining-hardware-efficiency/">July 24, 2025 Landauer article</a> used an illustrative 0.000028 J/TH reference, derived from approximately 10,000 bit operations per hash and roughly 2.8 × 10⁻²¹ J per bit at room temperature. It modeled annual efficiency reductions of 15%, 21% and 25%, with approximate late-century crossings in 2103, 2079 and 2069 respectively. These were conditional projections, not predicted dates of physical saturation.</p><!-- /wp:paragraph -->

<!-- wp:image {"id":14220,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2025/06/output-7.png?w=1024" alt="Original July 2025 Figure 8: 15%, 21%, and 25% efficiency reduction scenarios with an illustrative Landauer reference." class="wp-image-14220" /><figcaption class="wp-element-caption">Original Figure 8, July 24, 2025. Historical BitcoinVersus.tech projection from 9.5 J/TH; the horizontal line represents the original illustrative 10,000-operation assumption, not a proven universal mining limit.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:paragraph --><p>The point of reproducing Figure 8 is to preserve the original research trajectory, rather than replace the thermoeconomic capitulation equation with an unrelated model. The updated version below retains its three annual reduction rates and original illustrative reference while adding the 2026 AQFP evidence as independent markers.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>A necessary clarification follows from the physics: Landauer’s principle concerns logically irreversible information erasure. Counting all Boolean operations as independent erasures is an additional assumption, not a theorem about SHA-256. The <a href="https://www.nature.com/articles/nature10872">experimental verification of Landauer’s principle</a> concerns bit erasure, and the minimum depends on the thermal reservoir. At 300 K, kT ln 2 is approximately 2.87 × 10⁻²¹ J; at 4 K it is approximately 3.83 × 10⁻²³ J. Assuming 10,000 unbiased irreversible erasures per hash gives about 0.0000287 and 0.000000383 J/TH respectively. Neither figure is a demonstrated absolute bound for a complete Bitcoin miner.</p><!-- /wp:paragraph -->

<!-- wp:image {"id":40788,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/landauer-figure8-aqfp-updated-20261205.png" alt="Updated logarithmic Figure 8: three modeled annual efficiency reductions, the 1 J/TH milestone, original illustrative Landauer reference and separate 2026 AQFP markers." class="wp-image-40788" /><figcaption class="wp-element-caption">Updated Figure 8 — SmartChart #1, logarithmic line and scatter overlay. Rebased at the 2026 manufacturer-rated 8.9 J/TH; the 15%, 21% and 25% curves terminate at the original illustrative 0.000028 J/TH reference. The 2026 AQFP chip and 400× cooling scenario are standalone markers, not commercial milestones or predictions.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:table --><figure class="wp-block-table"><table><thead><tr><th>Annual J/TH reduction</th><th>1 J/TH (first annual step)</th><th>Historical reference (first annual step)</th></tr></thead><tbody><tr><td>15%</td><td>2040</td><td>2104</td></tr><tr><td>21%</td><td>2036</td><td>2080</td></tr><tr><td>25%</td><td>2034</td><td>2071</td></tr></tbody></table><figcaption class="wp-element-caption">Calculated from J(t) = 8.9 × (1 − r)^(t − 2026). Dates describe mathematical scenario crossings, not forecasts; the original 2025 9.5 J/TH baseline is retained in the historical figure.</figcaption></figure><!-- /wp:table -->

<!-- wp:paragraph --><p>The key change is architectural, not chronological: the 2 GHz chip simulation sits below the 1 J/TH milestone today on a chip-only basis. The orange marker shows what happens if a total multiplier of 400 is applied, assuming one equivalent reported hash unit. Neither marker establishes that a commercially deployable miner has reached the milestone, or that the original late-century scenarios have been invalidated.</p><!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=k6xj1SmZgsQ","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"} --><figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=k6xj1SmZgsQ
</div><figcaption class="wp-element-caption">Nobuyuki Yoshikawa discusses energy-efficient superconducting computing and AQFP logic. The lecture is background, not a demonstration of the IEEE SHA-256 accelerator.</figcaption></figure><!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Updated Figure 8: the original Landauer projection meets AQFP</h2>
<!-- /wp:heading -->

<!-- wp:image {"id":40790,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/40784-landauer-figure-8-updated-aqfp.png" alt="Historical Landauer projection with 15%, 21% and 25% efficiency-reduction curves and a separate 0.001824 J/TH AQFP simulation reference." class="wp-image-40790" /><figcaption class="wp-element-caption">Updated Figure 8. Reconstructed from the July 24, 2025 Landauer’s Principle article, retaining its 9.5 J/TH baseline and three hypothetical annual reduction rates. The orange dashed line marks the 2026 AQFP simulated chip result, not a commercial miner measurement. The red reference is the historical conditional estimate of 0.000028 J/TH, not a universal SHA-256 wall-power limit. Curves are clipped at that historical reference for continuity with the original model. BitcoinVersus.tech SmartChart.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>Using the original constant-rate equation J(y) = 9.5 × (1 − r)<sup>y − 2025</sup>, the first whole-year values at or below the simulated 0.001824 J/TH reference occur in 2078 (15%), 2062 (21%) and 2055 (25%). The corresponding first whole-year crossings of the original 0.000028 J/TH reference are 2104, 2080 and 2070. These are recalculated annual-step thresholds, which differ by one year from the original Figure 8 caption's rounded dates. This comparison does not establish that a complete AQFP mining system has achieved the energy efficiency of those projected future machines. It illustrates how changing the underlying computing architecture could alter the trajectory of efficiency research.</p>
<!-- /wp:paragraph -->

<!-- wp:heading --><h2 class="wp-block-heading">A new physical implementation of the same algorithm</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>Adiabatic quantum-flux-parametron logic uses Josephson junctions and controlled magnetic flux to implement digital operations. Unlike an optical matrix accelerator, it can implement exact SHA-256 logic directly. The authors estimate 548.35, 173.08 and 56.32 TH/J at 2, 5 and 10 GHz respectively, before architectural optimization. Taking reciprocals yields 0.001824, 0.005778 and 0.017756 J/TH. These are simulated chip-level results. The word quantum refers to flux quantization, not a quantum computer attacking Bitcoin.</p><!-- /wp:paragraph -->

<!-- wp:image {"id":40789,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/aqfp-clock-chip-to-system-dumbbell-20261205.png" alt="Log-scale dumbbell plot connecting chip-level and hypothetical 400-fold total energy at 2, 5 and 10 GHz." class="wp-image-40789" /><figcaption class="wp-element-caption">SmartChart #14 — logarithmic dumbbell comparison. Circle: simulated chip J/TH. Diamond: 400× total multiplier (q = 1, no separate auxiliary allowance). The connecting length represents the same multiplicative overhead for each clock. Reference lines mark 1 and 8.9 J/TH.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:table --><figure class="wp-block-table"><table><thead><tr><th>Clock</th><th>Simulated chip TH/J</th><th>Chip J/TH</th><th>400× total J/TH</th></tr></thead><tbody><tr><td>2 GHz</td><td>548.35</td><td>0.001824</td><td>0.7295</td></tr><tr><td>5 GHz</td><td>173.08</td><td>0.005778</td><td>2.3111</td></tr><tr><td>10 GHz</td><td>56.32</td><td>0.017756</td><td>7.1023</td></tr></tbody></table><figcaption class="wp-element-caption">IEEE chip simulation values; reciprocals and hypothetical 400× cases are BitcoinVersus.tech calculations. No equivalent Bitcoin miner benchmark.</figcaption></figure><!-- /wp:table -->

<!-- wp:paragraph --><p>Research coauthor <a href="https://www.linkedin.com/posts/coenrad-fourie-376a891_energy-analysis-of-an-aqfp-logic-sha-256-activity-7462034936556937216-4Oo9">Coenrad Fourie</a> describes approximately 4.25 million AQFP cells and 9.3 million Josephson junctions in an analog circuit simulation. His discussion uses a hypothetical 400-fold cooling overhead. See our <a href="https://bitcoinversus.tech/2026/11/21/superconducting-aqfp-sha256-simulation-000182-j-th-bitcoin-mining-2026/">previous AQFP research analysis</a> for the distinction between modeled logic and commercially available equipment.</p><!-- /wp:paragraph -->

<!-- wp:heading --><h2 class="wp-block-heading">The refrigerator changes the equation</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>The 2 GHz chip result is about 65 times higher than the original 0.000028 J/TH illustrative reference and roughly 4,879 times lower than the 8.9 J/TH commercial reference. Neither comparison is a matched workload and system boundary. At 4 K, even an ideal reversible refrigerator rejecting heat to 300 K requires 74 W of work per watt of heat extracted; including the original heat load gives a minimum factor of 75 under those idealized conditions. Real equipment has additional losses.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>Define M as a hypothetical total energy multiplier and q as the workload conversion factor from the reported hash unit to Bitcoin-equivalent work. Then J_system = M × q / 548.35. At M = 400 and q = 1, the modeled figure is 0.7295 J/TH. At q = 2 it is 1.459 J/TH. Neither q value is an established conversion for optimized Bitcoin double SHA-256. The 1 J/TH threshold permits M × q ≤ 548.35. This is why a chip-level breakthrough is insufficient by itself.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>A more complete illustration reuses the sensitivity model from our <a href="https://bitcoinversus.tech/2026/11/25/superconducting-bitcoin-mining-100mw-114-ehs-power-efficiency-singularity-model/">November 25 facility analysis</a>: J_system = M × q / 548.35 + A. With A = 0.1 J/TH and M = 400, the q = 1 case yields 0.8295 J/TH; q = 2 yields 1.5589 J/TH. The corresponding maximum multipliers for 1 J/TH become 493.52 and 246.76. This illustrates the effect of explicit auxiliary loads.</p><!-- /wp:paragraph -->

<!-- wp:image {"id":35285,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/11/aqfp-workload-cooling-sensitivity-2026.png" alt="Archived AQFP cooling and workload sensitivity line chart with a separate 0.1 J/TH auxiliary allowance." class="wp-image-35285" /><figcaption class="wp-element-caption">Reused from our November 25 facility investigation — SmartChart #1 sensitivity lines. Unlike the simpler M × q / 548.35 illustration, this model includes an assumed additional A = 0.1 J/TH. All scenarios are hypothetical.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:heading --><h2 class="wp-block-heading">What this changes for Power Efficiency Theory</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>The <a href="https://bitcoinversus.tech/2025/06/02/the-bitcoin-mining-singularity-the-future-of-bitcoin-mining-machine-hashrate-and-asic-chip-efficiency/">Bitcoin Mining Singularity</a> originally explored improvements in machine hashrate and J/TH. AQFP introduces a potential discontinuity rather than requiring CMOS to follow a constant annual reduction rate. The recent <a href="https://bitcoinversus.tech/2026/12/05/optical-computing-bitcoin-mining-neurophos-beyond-cmos-report/">architecture report</a> separates conventional CMOS, optical computing and superconducting logic. These trajectories should be tracked independently until comparable hardware measurements exist.</p><!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://twitter.com/1BitcoinVersus/status/1953501059940339840","type":"rich","providerNameSlug":"twitter","responsive":true} -->
<figure class="wp-block-embed is-type-rich is-provider-twitter wp-block-embed-twitter"><div class="wp-block-embed__wrapper">
https://twitter.com/1BitcoinVersus/status/1953501059940339840
</div></figure>
<!-- /wp:embed -->

<!-- wp:paragraph --><p>The PEI’s commercial efficiency input should remain unchanged until an independently reproducible Bitcoin-specific system benchmark exists. The experiment that matters is a fabricated accelerator producing valid double-SHA-256 candidates at sustained throughput, with refrigeration, excitation, controls, power conversion, availability and total cost included. The laws of thermodynamics have not changed. What may change is the physical machinery through which Bitcoin projects computational power.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>Research note: the IEEE abstract and author’s public explanation establish the simulated results; the full article was not available for independent inspection. The Landauer estimates and cooling scenarios are calculations, not measurements.</p><!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->