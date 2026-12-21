> **CORRECTED/ANNOTATED 2026-11-19 (audit sec. 7 item 21; SUPERSEDED, DO NOT FORWARD): the numbers at l.23-27 (4D sparse yoked code, sequential 3->4->5 read, logical CNOT ~1e-10 / ~1e-11) are VOID: the 4D one-sector [256,81,16] code is not a valid quantum code (docs/results.md:49) and all composed numbers on the leaf-XOR read were WITHDRAWN 2026-11-12 (docs/results.md:15-19); the read is a static majority, not sequential (docs/results.md:22). Text below unchanged.**

# IP memo for the unit leader (English / 日本語)

## English

**Subject: what to patent from my error-correction work on MoQuren-type machines (updated 2026-10-27)**

Hi Kentaro,

This replaces my earlier memo. The work has moved on (new operating point, an independent review, a GKP-source study
and a study building on Fukui-san's factory paper), so the recommendation has changed. A short story first, then the IP.

**1. The story in plain words**

- **The question.** Can a time-multiplexed optical machine such as MoQuren (a quad-rail lattice, QRL) correct its own
  errors, and what does it take? Everything below is simulation on a calibrated digital twin; nothing ran on hardware.
- **What fails.** On today's MoQuren architecture the usual recipes fail: plain surface codes, qLDPC codes, dense
  multi-yoked codes and lattice-surgery gates all stay above threshold or fail too often. Today's MoQuren (4.5 dB
  effective squeezing, no GKP sources, no all-optical feedforward) is far from fault tolerance.
- **What works (simulated).** A layered design compiled by our compiler, Qumihimo:
  1. small GKP surface-code patches on coupled short delay loops (fixed cost per round, however large the code);
  2. an outer code whose checks each touch four patches: the "sparse yoked codes" (the side-4 member of the
     multi-dimensional yokes of Gidney et al., which we single out and name), 4D for the operating point;
  3. each check read through small trees of two-patch transversal-CNOT checks, with a sequential read rule (read three
     times, a fourth time unless they agree, a fifth at a 2:2 tie): the error of five reads at about three reads.
  With all-optical feedforward and short low-loss loops, at 20 dB of source squeezing and GKP width 0.10 a logical
  CNOT fails about 1e-10 (±50 %), at 22 dB / Δ 0.15 below about 1e-11; 10^7 T gates on 100 logical qubits then fail
  with a few percent probability at 22 dB. It needs loops of transmission ≥ 0.995.
- **GKP supply.** A compiled acceptance protocol for heralded GKP sources (keep and correct outcomes instead of
  post-selecting) raises the source rate 20–300× in our simplified models, and survives realistic detectors (dark
  counts up to 1e-2; photon-number confusion of a few percent). Source width remains the binding constraint.
- **Fukui-san's factory.** Concatenated C4 purification (Fukui et al., arXiv:2610.32838) fits Qumihimo as a resource.
  Run online on a QRL in our own scenario, it needs online noise per step about 20–30× below our AOFF model; two
  techniques we found (where to apply GKP correction, short ranking batches) gain about 10×.

**2. What to patent**

*File before arXiv (high priority)*

- **P1. The logical layer on a time-multiplexed optical processor.** System and method:
  bounded-weight grid (product-code) outer code over GKP surface-code patches on coupled delay loops of a QRL, with a
  constant number of long-delay-line passes per round; outer checks read as trees of two-patch transversal-CNOT checks
  with a **sequential (early-stopping) read rule**; dependent claims: reading the outer code every K rounds with K set
  by squeezing or decoder confidence; choosing the code dimension by target error and squeezing; the operating points.
  - Claim the mechanism broadly (any grid size and dimension, any early-stopping read rule), with 4⁴ and the 3→4→5 rule
    as embodiments; competitors would otherwise design around a 4×4×4×4 / five-read claim.
  - Do **not** claim the code itself: the sparse yoked codes are a sub-family of known multi-dimensional yokes and of
    classical product codes (Gidney et al. 2023, App. C; Elias; Goto). Tree readout alone is also old (Shor/Steane).
    The novelty is the combination with time-multiplexed loops and the read rule.
  - ② Detectable: loop layout and link pattern are visible in hardware; the read rule if the SDK documents it.
- **P2. Compiled acceptance protocol for heralded GKP sources.** A per-calibration lookup (click pattern × homodyne
  outcome → keep + displacement) applied by fast feedforward, compiled on the *reported* click patterns so detector
  false counts do not bias it. ① directly raises source rate (the main hardware bottleneck); ② detectable in a source
  product (FPGA feedforward on the source); ③ an experimental demonstration with a partner lab is natural — please
  advise how to handle co-invention before any discussion with external labs.

*Coordinate (medium priority)*

- **P3. Online C4 factory on a QRL.** Placement of GKP correction in the concatenated C4 factory (children and level-2
  checks only) and short ranking batches. OptQC has already filed on the factory (Fukui et al.); please check with
  its inventors whether these are improvements to add (continuation) rather than a separate filing.
- **B. Short all-optical loops** (Takaya's work; Takaya files). Coordinate with P1.

*Keep as know-how* (hard to detect, or partly patented by others)

- The Qumihimo compiler internals (placement, scheduling, lowering to the machine program).
- Two-tier decoding (low-weight fast path + BP-OSD fallback); FPGA lookup tables with envelope bits; analog priors
  (Amazon US 11599820 covers part of soft-output decoding).
- The learned decoder and its training recipe; the calibration of the twin; adaptive buffering; GKP flags for hook
  errors; the fault-equivalent circuit reduction implementation; operating-point data.

*Not candidates:* the sparse yoked codes as codes (prior art), biased/non-CSS codes, lattice-surgery gates, magic code
surgery and cultivation on this hardware (negative results).

**3. Requests for the IP team**

- **Nothing is filed yet.** The v4 draft discloses P1 and P2 elements; it must not be posted or presented before the
  filing (Europe has no grace period). A passage audit lists what to condense or file first (`ip_passage_audit.md`).
- **Prior-art search:** please search tree readout with repeated / early-stopping reads, grid outer codes on
  time-multiplexed hardware, and adaptive (lookup-table) acceptance for heralded non-Gaussian sources; in J-PlatPat /
  Patentscope also G06N10 for University of Tokyo, RIKEN, NTT, OptQC, and inventors Furusawa, Takeda, Asavanant,
  Takase. Our own earlier talks and filings count as prior art.
- **Claims to read:** PsiQuantum US 12271714 (fusion-network layout/scheduling); Turing Inc. US 10877841 (parity checks
  between patches through a bus); Xanadu US 11341428 (cluster-state generation).
- **Talks:** until filing, talks should give results only, not the read rule or the acceptance protocol.

I am happy to join the meeting or prepare a one-page technical summary.

Best regards,
Emmanuel

---

## 日本語

**件名：MoQuren 型計算機の誤り訂正研究から何を特許化するか（2026-10-27 更新）**

健太郎さん

以前のメモを置き換えます。研究が進み（新しい動作点、独立レビュー、GKP 光源の研究、福井さんのファクトリー論文を発展させた研究）、推奨内容が変わりました。まず概要、次に知財です。

**1. 概要**

- **問い。** MoQuren のような時間多重光計算機（クアッドレール格子、QRL）は自らの誤りを訂正できるのか、そのために何が必要か。以下はすべて校正済みデジタルツイン上のシミュレーションで、実機では動かしていません。
- **うまくいかないこと。** 現在の MoQuren アーキテクチャでは、通常の手法（表面符号単体、qLDPC 符号、密なマルチヨーク符号、格子手術ゲート）はすべてしきい値を超えるか失敗が多すぎます。現在の MoQuren（実効スクイージング 4.5 dB、GKP 光源なし、全光フィードフォワードなし）は誤り耐性から遠い状態です。
- **うまくいくこと（シミュレーション）。** 我々のコンパイラ Qumihimo がコンパイルする階層設計：
  1. 結合した短い遅延ループ上の小さな GKP 表面符号パッチ（符号が大きくなっても 1 ラウンドあたりのコストは一定）
  2. 各チェックが 4 パッチだけに作用する外符号「スパース・ヨーク符号」（Gidney らの多次元ヨークのうち辺長 4 の部分族を取り出して命名したもの）。動作点は 4 次元
  3. 各チェックを 2 パッチ横断 CNOT チェックの小さな木で読み、逐次読み出し規則（3 回読み、一致しなければ 4 回目、2:2 なら 5 回目）を使う：約 3 回の読み出しで 5 回分の誤り率
  全光フィードフォワードと低損失の短ループがあれば、光源スクイージング 20 dB・GKP 幅 0.10 で論理 CNOT の失敗率は約 1e-10（±50 %）、22 dB・Δ 0.15 で約 1e-11 以下。このとき論理量子ビット 100 個で T ゲート 10^7 回の実行失敗確率は 22 dB で数 % です。ループ透過率 0.995 以上が必要です。
- **GKP 供給。** ヘラルド型 GKP 光源向けのコンパイル済み受理プロトコル（事後選択ではなく結果を保持して補正）により、簡略化したモデルで光源レートが 20〜300 倍になり、現実的な検出器（ダークカウント 1e-2 まで、光子数誤認数 %）でも有効です。光源の幅が依然として最大の制約です。
- **福井さんのファクトリー。** 連結 C4 精製（Fukui et al., arXiv:2610.32838）は Qumihimo の資源として組み込めます。我々独自のシナリオとして QRL 上でオンライン実行すると、1 ステップあたりのオンライン雑音を我々の AOFF モデルより約 20〜30 倍下げる必要があります。見つけた 2 つの手法（GKP 補正の適用箇所、短いランキングバッチ）で約 10 倍改善します。

**2. 何を特許化するか**

*arXiv 前に出願（優先度高）*

- **P1. 時間多重光プロセッサ上の論理層。** システムと方法：QRL の結合遅延ループ上の GKP 表面符号パッチに、重みが有界な格子（積符号）外符号をかけ、1 ラウンドあたりの長遅延線通過回数を一定に保つ。外符号チェックを 2 パッチ横断 CNOT チェックの木で読み、**逐次（早期停止）読み出し規則**を用いる。従属クレーム：スクイージングや復号器の信頼度で決める K ラウンドごとの外符号読み出し、目標誤り率とスクイージングによる符号次元の選択、動作点。
  - メカニズムを広くクレームし（任意の格子サイズ・次元、任意の早期停止規則）、4⁴ と 3→4→5 規則を実施例とします。4×4×4×4 や 5 回読み出しに限定すると回避設計されます。
  - **符号そのものはクレームしない**：スパース・ヨーク符号は既知の多次元ヨークや古典積符号の部分族です（Gidney ら 2023 付録 C、Elias、Goto）。木による読み出し単体も既知です（Shor/Steane）。新規性は時間多重ループおよび読み出し規則との組み合わせです。
  - ② 検出可能性：ループ構成とリンク構成はハードウェアで見え、読み出し規則は SDK に記載されれば見えます。
- **P2. ヘラルド型 GKP 光源のコンパイル済み受理プロトコル。** 校正ごとの参照表（クリックパターン × ホモダイン結果 → 受理＋変位）を高速フィードフォワードで適用し、*報告された*クリックパターンでコンパイルするため検出器の偽カウントで偏りません。① 最大のハード制約である光源レートを直接上げる、② 光源製品で検出可能（光源上の FPGA フィードフォワード）、③ 共同研究先での実験実証が自然。外部の研究室と話す前に、共同発明の扱いについてご指示ください。

*調整が必要（優先度中）*

- **P3. QRL 上のオンライン C4 ファクトリー。** 連結 C4 ファクトリーにおける GKP 補正の適用箇所（子とレベル 2 以上のチェックのみ）と短いランキングバッチ。OptQC はファクトリーについて既に出願済み（福井ら）です。別出願ではなく改良（継続出願）として追加すべきか、発明者の方々とご確認ください。
- **B. 短い全光ループ**（貴也さんの研究、貴也さんが出願）。P1 と調整してください。

*ノウハウとして保持*（検出困難、または他社が一部特許化済み）

- Qumihimo コンパイラの内部（配置、スケジューリング、機械プログラムへの変換）
- 二段階復号（低重み高速経路＋BP-OSD フォールバック）、包絡ビット付き FPGA 参照表、アナログ事前分布（ソフト出力復号の一部は Amazon US 11599820 がカバー）
- 学習型復号器とその学習方法、ツインの校正、適応バッファリング、フック誤り用 GKP フラグ、誤り等価回路縮約の実装、動作点データ

*候補外：* 符号としてのスパース・ヨーク符号（先行技術あり）、バイアス型・非 CSS 符号、格子手術ゲート、このハードウェア上のマジック符号手術とカルティベーション（否定的結果）

**3. 知財チームへのお願い**

- **まだ何も出願していません。** v4 草稿は P1 と P2 の要素を開示しているため、出願前に公開・発表しないでください（欧州にはグレースピリオドがありません）。縮約または先願が必要な箇所は `ip_passage_audit.md` にまとめました。
- **先行技術調査：** 繰り返し・早期停止読み出しを伴う木読み出し、時間多重ハードウェア上の格子外符号、ヘラルド型非ガウス光源の適応（参照表）受理について調査をお願いします。J-PlatPat / Patentscope で G06N10 の出願人 東京大学・理研・NTT・OptQC、発明者 古澤・武田・Asavanant・高瀬 も。自社の過去の発表や出願も先行技術になります。
- **読むべきクレーム：** PsiQuantum US 12271714（融合ネットワークの配置・スケジューリング）、Turing Inc. US 10877841（バス経由のパッチ間パリティチェック）、Xanadu US 11341428（クラスター状態生成）。
- **発表：** 出願までは結果のみを示し、読み出し規則や受理プロトコルは示さないでください。

会議への参加や 1 ページの技術概要の準備も可能です。

よろしくお願いいたします。
Emmanuel
