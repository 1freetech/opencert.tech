{
  "wordpress_id": 40698,
  "title": "Bitcoin Wallet Descriptor Proposal Targets More Reliable Multisig Backup Verification",
  "url": "https://bitcoinversus.tech/2026/12/05/bitcoin-canonical-wallet-descriptor-multisig-backup-verification-december-2026/",
  "date": "2026-12-05T07:39:45",
  "status": "publish",
  "featured_media": 40697,
  "cover": {
    "style": "licensed professional photography",
    "source": "https://commons.wikimedia.org/wiki/File:Bitcoin_Cryptocurrency_Security.jpg",
    "author": "Edwin.images",
    "license": "CC BY-SA 4.0",
    "original_dimensions": [
      3000,
      2000
    ],
    "original_visual_inspection": true,
    "watermark": "not applied; container DNS failure",
    "target_dimensions": "not 1200x630"
  },
  "sources": [
    "https://mirror.b10c.me/lists/bitcoindev/CAPR5oBOVkQAy5aOVM-dCtJvEcw_PSqV_De3z234Yph%2Bn7PFGWQ%40mail.gmail.com/",
    "https://github.com/craigraw/bips/blob/canonical-descriptor/bip-canonical-descriptor.md",
    "https://bips.dev/380/"
  ],
  "qa": {
    "words": 500,
    "internal_links": 4,
    "footer": 33935,
    "reddit": "1yazwnj saved; interactive display untested",
    "youtube": "h85nJEJdxvU saved; direct retrieval unsuccessful; playback untested",
    "wordpress_readback": true,
    "signed_out_public_access": "not yet verified",
    "mobile_desktop_visual": "not tested",
    "historical_media_review": "recent category titles reviewed, full 10 publication media review incomplete",
    "smartchart_review": "incomplete; no meaningful quantitative chart required",
    "lieTracker_review": "incomplete",
    "social_review": "indexed searches; TikTok blocked; not comprehensive",
    "dedup": "WordPress and BitcoinVersus archive exact topic checked"
  },
  "rotation": "Bitcoin-only editorial override; all cursors unchanged"
}

<!-- wp:paragraph -->
<p>Bitcoin developer Craig Raw proposed a standardized representation of wallet output descriptors on December 1, 2026: the <a href="https://mirror.b10c.me/lists/bitcoindev/CAPR5oBOVkQAy5aOVM-dCtJvEcw_PSqV_De3z234Yph%2Bn7PFGWQ%40mail.gmail.com/">Bitcoin Development Mailing List submission</a> addresses a subtle problem in multisignature wallet recovery. Two backups may describe the same spending arrangement yet have different checksums because their text is written differently.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The proposed application-layer specification would enable wallet developers to compare equivalent representations consistently. It is a draft, not an activated Bitcoin protocol change, and does not modify the conditions under which existing bitcoin can be spent.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Why a seed backup is not the whole wallet</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A multisignature wallet combines multiple signing keys under an authorization policy. In a two-of-three arrangement, spending requires two valid signatures from the designated group of three keys. Recovering the wallet also requires reconstructing the relevant output scripts. A descriptor encodes the script type, key expressions and derivation information needed to reconstruct those scripts.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>That distinction was illustrated by a <a href="https://www.reddit.com/r/Bitcoin/comments/1yazwnj/recover_multisig_without_the_descriptor/">December 2 community discussion</a> about recovering a multisig wallet when the descriptor has been lost but all three seeds remain available. The discussion is anecdotal, not evidence of a particular financial loss.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.reddit.com/r/Bitcoin/comments/1yazwnj/recover_multisig_without_the_descriptor/","type":"rich","providerNameSlug":"reddit","responsive":true} -->
<figure class="wp-block-embed is-type-rich is-provider-reddit wp-block-embed-reddit"><div class="wp-block-embed__wrapper">
https://www.reddit.com/r/Bitcoin/comments/1yazwnj/recover_multisig_without_the_descriptor/
</div></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">One spelling for equivalent descriptors</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Raw’s <a href="https://github.com/craigraw/bips/blob/canonical-descriptor/bip-canonical-descriptor.md">draft specification</a> describes a deterministic serialization procedure. It standardizes hardened derivation notation, hexadecimal capitalization and certain Miniscript expressions. Where an expression permits interchangeable key ordering, the procedure sorts the canonical text. Where ordering is meaningful, it preserves the existing sequence.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>For example, <code>sortedmulti()</code> produces scripts using ordered public keys, so changing the order of its input key expressions need not change the resulting wallet. The ordinary <code>multi()</code> expression has different ordering semantics and cannot be normalized in the same manner. After serialization, the implementation calculates the checksum defined by <a href="https://bips.dev/380/">BIP 380</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The proposal demonstrates a two-of-three multisig descriptor whose differently ordered and formatted representations converge on the canonical checksum <code>jecfc8v2</code>. This is the author’s published test-vector result, not a benchmark independently reproduced by BitcoinVersus.tech.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The process performs no key derivation. Equivalent wallets described using extended public keys at different derivation depths can still have different canonical representations. The draft therefore recommends consistent export conventions separately from its normalization algorithm.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Implications for wallet recovery</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>A standardized comparison could help operators check that a recovered backup or another cosigner’s configuration matches the intended descriptor. It cannot replace backup validation, establish a universal wallet identifier or guarantee that an arbitrary descriptor contains only public information. Descriptors can also reveal sensitive financial activity.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=h85nJEJdxvU","type":"video","providerNameSlug":"youtube","responsive":true} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=h85nJEJdxvU
</div></figure>
<!-- /wp:embed -->

<!-- wp:paragraph -->
<p>The historical instructional video above explains descriptor backups; it is not an announcement of the new draft. Related engineering developments include <a href="https://bitcoinversus.tech/2026/12/05/bitcoin-safe-241-psbt-previous-transaction-fee-verification/">Bitcoin-Safe’s transaction integrity update</a>, <a href="https://bitcoinversus.tech/2026/12/02/passport-core-240-miniscript-taproot-message-signing-security-december-2026/">Passport Core’s Miniscript support</a>, <a href="https://bitcoinversus.tech/2026/11/22/liana-wallet-16-bitcoin-inheritance-taproot-bip138-security-2026/">Liana’s backup improvements</a> and <a href="https://bitcoinversus.tech/2026/12/01/taprim-taproot-bitcoin-wallet-spending-policy-miniscript-november-2026/">Taprim’s experimental policy analysis</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The proposal’s significance is interoperability rather than a new security primitive: wallet applications could agree on how to represent an existing spending policy without requiring a Bitcoin soft fork. Implementation and adoption remain subject to developer review.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p><small>Featured photograph: <a href="https://commons.wikimedia.org/wiki/File:Bitcoin_Cryptocurrency_Security.jpg">Bitcoin Cryptocurrency Security</a>, Edwin.images, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>. Illustrative photograph; original image imported, with host-generated display sizes.</small></p>
<!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->