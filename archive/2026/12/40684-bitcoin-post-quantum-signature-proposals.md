# Nine Bitcoin Developers Target January 2027 for Post-Quantum Signature Proposals

{
  "wordpress_id": 40684,
  "title": "Nine Bitcoin Developers Target January 2027 for Post-Quantum Signature Proposals",
  "link": "https://bitcoinversus.tech/2026/12/05/bitcoin-developers-post-quantum-signature-proposals-january-2027/",
  "wordpress_status": "publish",
  "date": "2026-12-05T07:10:46",
  "featured_media": 40685,
  "dimensions": [
    1200,
    630
  ],
  "rotation": "Bitcoin-only editorial override; no cursor change",
  "verification": {
    "wordpress_reopened": true,
    "saved_reddit_embed": true,
    "saved_youtube_embed": true,
    "internal_links": 4,
    "footer_ref": 33935,
    "signed_out_public_access": "not verified: external fetch failed",
    "visual_mobile_desktop": "not tested",
    "playback": "not tested",
    "watermark": "text branding used; approved asset #34354 not applied",
    "cover_style": "technical graphic fallback; AI image quota exceeded",
    "previous_ten_rotation_media_review": "incomplete",
    "smartchart_archive_review": "not completed",
    "social_platform_review": "incomplete",
    "status": "PUBLISHED — EXCEPTIONS OPEN"
  }
}

<!-- wp:paragraph -->
<p>Nine Bitcoin developers have set a target of January 31, 2027, for drafting proposals that would allow Bitcoin transactions to be authorized without depending exclusively on elliptic-curve cryptography: the developers published their <a href="https://delvingbitcoin.org/t/joint-statement-on-post-quantum-signature-prioritization/3166">joint statement on December 3</a>, and Bitcoin Optech summarized the announcement on December 4. The target concerns written proposals, not a scheduled network upgrade.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The group includes Antoine Poinsot, Cory Fields, Greg Sanders, Jonas Nick, Matt Corallo, Michael Ford, Mark Erhardt, Pieter Wuille and Tim Ruffing. They signed individually rather than on behalf of Bitcoin Core or another organization. The announcement follows a December 2 U.S. government warning about recent cryptographic developments; the signers said they had no private information about those developments and knew of no specific attacks.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Three components, one migration problem</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The planned work encompasses a signature algorithm designed to withstand quantum attacks, a way to evaluate those signatures in Bitcoin Script, and a new kind of transaction output. Those components address different layers of the protocol. A signature establishes spending authority; Script determines the conditions under which a transaction is valid; an output commits coins to those conditions.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Bitcoin's existing ECDSA and Schnorr signatures depend on the difficulty of recovering a private key from its corresponding public key on secp256k1. A sufficiently capable quantum computer could undermine that assumption. SHA-256 proof of work is a separate cryptographic mechanism. A change to spending signatures would not automatically require replacing the mining algorithm.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.reddit.com/r/Bitcoin/comments/1ycnsh0/quantum_starks_changing_consensus_bitcoin_optech/","type":"rich","providerNameSlug":"reddit","responsive":true} -->
<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
https://www.reddit.com/r/Bitcoin/comments/1ycnsh0/quantum_starks_changing_consensus_bitcoin_optech/
</div></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">How much Bitcoin already has public keys or scripts?</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The challenge extends beyond introducing a new address format. A <a href="https://delvingbitcoin.org/t/how-much-btc-sits-behind-keys-or-scripts-already-on-chain-block-975-019/3088">November 18 census</a>, highlighted in <a href="https://bitcoinops.org/en/newsletters/2026/12/04/">Bitcoin Optech's December 4 newsletter</a>, counted about 7.16 million BTC in outputs associated with already-public keys or scripts at block 975,019. That was 35.6% of the approximately 20.11 million BTC counted. Roughly 73% of the flagged value was in hashed output types identified through historical key or script disclosures, rather than outputs classified solely by their format.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The census is a historical measurement under its author's extraction rules, not a count of stolen funds or a definitive estimate of immediately vulnerable coins. Its <a href="https://github.com/duncan0k/btc-exposure-index">open-source methodology</a> also distinguishes what the scanner can observe from disclosures outside the blockchain.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Our earlier reporting on <a href="https://bitcoinversus.tech/2026/12/02/fireblocks-post-quantum-bitcoin-pqb-mara-slipstream-gpu-cost-december-2026/">Fireblocks' experimental spending construction</a> and <a href="https://bitcoinversus.tech/2026/12/02/passport-core-240-miniscript-taproot-message-signing-security-december-2026/">Passport Core's Miniscript support</a> illustrates why wallet implementation matters as much as cryptographic design.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=w2hy5r3M1HE","type":"video","providerNameSlug":"youtube","responsive":true} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=w2hy5r3M1HE
</div></figure>
<!-- /wp:embed -->

<!-- wp:paragraph -->
<p>The December 4 Bitcoin Magazine video above discusses a separate post-quantum custody approach, not the nine developers' joint proposal.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">What the January target does not mean</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Larger signatures can increase transaction weight, while additional verification logic creates implementation and testing requirements. Developers must also consider hardware wallet compatibility, fee costs, backup recovery and the treatment of existing outputs. Our <a href="https://bitcoinversus.tech/2026/12/03/michael-saylor-bitcoin-preparing-post-quantum-era-december-2026/">earlier coverage of Saylor's comments</a> and <a href="https://bitcoinversus.tech/2026/11/30/praxis-witness-encryption-bitcoin-bridges-research-paper-november-2026/">analysis of Praxis cryptography research</a> distinguish experimental security techniques from deployed consensus changes.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Publishing a proposal would start a public review process; it would not activate new rules or move existing coins. The developers explicitly left adoption to Bitcoin users. The next concrete milestone is therefore the release of technical specifications that can be evaluated for security, compatibility and implementation costs.</p>
<!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->