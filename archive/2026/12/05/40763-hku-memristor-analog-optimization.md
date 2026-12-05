# Analog Memristor Chip Solves Optimization Problems at Room Temperature

WordPress post: 40763
Publication status: publish (confirmed by WordPress readback; public browser fetch unavailable).
URL: https://bitcoinversus.tech/2026/12/05/hku-memristor-analog-ising-machine-room-temperature-optimization/
Featured media: 40762; uploaded metadata reports 1200 × 630. Original programmatic editorial illustration with text watermark; visual public rendering not confirmed. WordPress AI image quota exhausted.
Rotation: discretionary trending news, independent cursors unchanged.
Sources: HKU ECE December 4 announcement; Science DOI 10.1126/science.aec3435 (publisher direct fetch unavailable; bibliographic abstract and university announcement consulted).
Media: HKU group photograph (external source); Veritasium 2022 YouTube documentary; April 2025 r/chipdesign discussion. All confirmed in saved WordPress content. Interactive playback, social rendering, mobile/desktop and public accessibility not verified. Four internal links checked against WordPress post results. No exact duplicate in memristor draft/published search. Latest ten published titles and embed URLs reviewed; full specialized rotation and LieTracker review not completed.

## Archived article (Gutenberg)

<!-- wp:paragraph -->
<p>An experimental chip developed by the University of Hong Kong (HKU) and Zhejiang University uses the electrical behavior of a circuit to search for solutions to difficult mathematical problems: the researchers demonstrated a 96-spin analog optimization engine operating at room temperature. The <a href="https://ece.hku.hk/hku-engineering-researchers-unveil-room-temperature-compute-in-physics-memristor-chip-in-science-for-ultrafast-energy-efficient-combinatorial-optimisation/">December 4 university announcement</a> follows the publication of the team's <a href="https://doi.org/10.1126/science.aec3435">Science paper</a> on December 3, 2026.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Unlike a conventional processor repeatedly fetching instructions and updating numerical representations of a problem, the prototype lets voltages and currents evolve together. The goal is to make the physical state of the circuit represent a good answer, rather than calculate every intermediate state in software.</p>
<!-- /wp:paragraph -->

<!-- wp:image {"sizeSlug":"large","linkDestination":"custom"} -->
<figure class="wp-block-image size-large"><a href="https://ece.hku.hk/hku-engineering-researchers-unveil-room-temperature-compute-in-physics-memristor-chip-in-science-for-ultrafast-energy-efficient-combinatorial-optimisation/"><img src="https://ece.hku.hk/wp-content/uploads/2026/12/dddd.webp" alt="HKU research group beside laboratory measurement equipment and circuit boards" /></a><figcaption class="wp-element-caption">Research group and experimental laboratory equipment. Source: HKU Department of Electrical and Computer Engineering, December 4, 2026.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:heading -->
<h2 class="wp-block-heading">A 180-nanometer chip that computes through circuit dynamics</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Memristive devices can retain programmed electrical conductance. Arrange them in a crossbar and the resulting currents can encode weighted interactions between variables. An Ising machine represents each variable as a two-state spin and searches for configurations that minimize a defined mathematical objective. In Max-Cut, for example, the objective is to divide a graph into two groups so that the total weight of connections between them is as large as possible.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The team integrated memristors above a 180 nm CMOS circuit, creating a prototype in which every spin can interact with every other spin. Its analog feedback loop avoids repeated conversions between numerical and electrical representations during optimization. A changing circuit parameter implements an annealing procedure intended to reduce the likelihood of settling prematurely into an inferior answer. The device is classical hardware, not a quantum processor.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=GVsUOuSjvcg","type":"video","providerNameSlug":"youtube","responsive":true} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=GVsUOuSjvcg
</div><figcaption class="wp-element-caption">Veritasium visits analog-computing developers in this 2022 documentary. Background on the architecture, not footage of the new HKU chip.</figcaption></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Where the 10,000-fold energy comparison comes from</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>For an 800-node Max-Cut workload, the researchers report circuit simulations targeting an answer in no more than one microsecond, approximately 65 times faster than the compared FPGA implementations. The modeled energy requirement is at most 69.9 nanojoules, around four orders of magnitude lower. These are simulated results for a larger implementation, not measurements of an 800-spin fabricated device. A hierarchical approach for workloads beyond a single array showed smaller speed gains and substantial modeled energy savings in the reported comparison.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>For context, 180 nm is a mature manufacturing node. The result illustrates why smaller transistors are not the only path to higher useful work per joule: changing the operation itself and reducing communication between processing stages may matter more for a particular workload. The challenge is proving the advantage when programming, calibration, readout, repeated attempts and host-system power are counted at equivalent solution quality.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.reddit.com/r/chipdesign/comments/1jvhlub/memristor_for_analog_ai_chipsvalue_real_life/","type":"rich","providerNameSlug":"reddit","responsive":true} -->
<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
https://www.reddit.com/r/chipdesign/comments/1jvhlub/memristor_for_analog_ai_chipsvalue_real_life/
</div><figcaption class="wp-element-caption">Earlier April 2025 chip-design community discussion of memory traffic and analog precision trade-offs. It predates the new study and is not independent validation of its results.</figcaption></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Different physics, different workloads</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The approach complements our recent reporting on <a href="https://bitcoinversus.tech/2026/12/05/neurophos-optical-computing-2-million-modulators-56-ghz-ai-efficiency/">Neurophos optical processing</a>, <a href="https://bitcoinversus.tech/2026/12/05/neurophos-optical-computing-energy-efficiency-three-smartcharts/">system-level arithmetic energy savings</a> and <a href="https://bitcoinversus.tech/2026/11/23/kaist-3d-rram-10nm-conductive-filament-electrode-bumps-memory-2026/">resistive memory materials</a>. It also illustrates the architectural distinction discussed in <a href="https://bitcoinversus.tech/2026/12/05/optical-computing-bitcoin-mining-neurophos-beyond-cmos-report/">our report on alternatives to conventional Bitcoin ASICs</a>: a machine that accelerates optimization does not thereby accelerate exact SHA-256 hashing.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Potential applications include allocating wireless resources, scheduling jobs and coordinating robots. Before a production system can replace digital alternatives, engineers need repeatable measurements across larger problem instances, device variation, manufacturing yields and full-system energy costs. The compelling achievement is a fabricated circuit that performs optimization through its own physical dynamics, with the larger performance claims still awaiting hardware validation.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Editor’s Note: We volunteer daily to ensure the credibility of the information on this platform is Verifiably True.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>BitcoinVersus.Tech publishes technology and financial journalism for informational purposes and does not provide financial, investment, or legal advice.</p>
<!-- /wp:paragraph -->
