> **CORRECTED/ANNOTATED 2026-11-19 (audit sec. 7 item 21; SUPERSEDED, DO NOT FORWARD): the 3D/4D grid numbers (9.3e-10, 7.4e-10, 2.7e-8, 2.37 patches; l.12-15, 42) are superseded read-charge models and part of the composed numbers WITHDRAWN 2026-11-12 (docs/results.md:15-19, 147-158, 197); the first-type claim at l.45 ("no comparable circuit-level estimate has been reported") rests on them and is void. Text below unchanged.**

# IP memo for the unit leader (English / 日本語)

## English

**Subject: IP candidates from my work on the logical layer, for Friday's IP meeting**

Hi Kentaro,

Thank you for relaying the IP team's request. Since you haven't followed my recent work closely, here is a short introduction first, then the candidate themes.

> **Update (20 October), what changed since my first version of this memo:**
> - **Better outer code.** With realistic (noisy) checks, a simple 3D grid of parity checks (every check on 4 patches)
>   beats the published multi-yoked codes by orders of magnitude, so it is now my recommended design. With slightly
>   larger inner patches (d = 5), the simulated T-gate error reaches ~1e-10 at 22 dB, bringing a ten-million-T-gate run
>   within reach (an order-of-magnitude estimate). A 4D grid is under evaluation and may give the same with fewer modes.
> - **Gates.** The standard way of joining codes (lattice surgery) fails on a loop, so all gates and checks now go
>   through transversal CNOTs, with the outer checks read as small trees of two-patch checks. This tree construction on
>   loop hardware is the most important new claim element.
> - **AI decoder:** a learned decoder lowers logical gate errors a further 10–25× in simulation.
> - **IP consequences:**
>   - Theme A should now also cover the grid outer codes (3D, possibly 4D) on time-multiplexed rings, the
>     tree-of-two-patch-checks readout, and the two operating points.
>   - Grid outer codes and transversal-CNOT checks have prior art (Google's yoked codes, the Turing patent), so the
>     novelty is in the combination with the loop hardware.
>   - New know-how items: the AI decoder's training recipe, the adaptive buffering rule, the calibration procedure.
> - **Passage audit:** I checked the paper draft for passages that disclose know-how. Six passages should be condensed
>   or moved to the internal supplement before submission, and three passages contain claim elements that must be
>   filed first. The list is ready for the IP team: `ip_passage_audit.md`.
> - **Reminder:** nothing is filed yet. The paper, preprints and external talks should wait for the filing. Tomorrow's
>   journal club only presents a published paper by other authors, so it is safe.

**1. What I have been working on**

- **A calibrated emulator.** I built a "digital twin" of MoQuren (moquren-emu): a software model of the time-multiplexed optical machine, calibrated against measurements of the real system, that simulates its noise down to individual time bins.
- **The logical layer on top of it.** I used the emulator to design how MoQuren would run error-corrected ("logical") qubits:
  - qubits encoded in GKP states and surface-code patches, stored in time bins of the optical rings;
  - how the patches are laid out on the rings and how their error checks are scheduled;
  - how logical gates (CNOT, H, T) are executed;
  - how the measurement results are decoded.
- **Main findings.** These are all simulation results; nothing has been run on the real machine.
  1. **Coupled rings, one per patch row.** If several rings are linked at matched time bins, with one ring per patch row, every error-correction round keeps a fixed cost however large the code.
  2. **Yoke codes on top of the patches.** An outer code (a "yoke") over many small patches, with its checks read through transversal CNOTs instead of the usual lattice surgery, lowers the logical error very strongly. My best version, a 3D grid yoke, reaches logical CNOT errors around 1e-8 to 1e-9 at 20–22 dB of squeezing.
  3. **A full logical circuit end to end.** I simulated a complete logical Toffoli gate. Lattice-surgery gates turned out to be unusable on this hardware; transversal-CNOT gates work.
  4. **An AI decoder.** A neural-network decoder improves the logical gate errors a further 10–25× in simulation.
  5. **Where this stands.** With full circuit-level noise modelling (hook errors corrected with GKP flag measurements, noisy checks, a calibrated machine), the best configuration (3D grid yoke at 22 dB) reaches a logical memory error of about 9.3e-10 per round and a distilled T-gate error of about 3.0e-7 with the standard decoder; with the AI decoder the logical CNOT falls to about 7.4e-10 and the T gate to about 2.7e-8. The footprint is 2.37 small code patches (about 21 GKP data modes) per logical qubit. These are simulated values, and other proposals use different noise models, so they are not a like-for-like record; but to my knowledge no comparable circuit-level estimate at this error level has been reported for a continuous-variable or time-multiplexed optical architecture.
  6. **Requirements.** All of this needs about 20–22 dB of squeezing and short, low-loss rings (all-optical feedforward). Today's machine is not there yet.
- A paper on these results is in preparation.

**2. Candidate themes, scored on the IP team's criteria**

(① business, ② detectability, ③ collaboration, ④ disclosure, ⑤ other)

*Patent, high priority*

- **A. Logical layer for a rack of coupled time-multiplexed rings** (main theme).
  - **What:** ring modules (one per patch row) linked at matched time bins, so each round has a fixed cost; a compiler that places the patches and schedules the checks; yoke checks measured through transversal CNOTs as small trees of weight-2 checks, read several times.
  - **Criteria:**
    - ① the core of the rack's error-correction performance;
    - ② yes: the ring and link configuration is visible on the hardware, and the method is visible if the company's SDK documents it;
    - ③ possible with link and feedforward vendors;
    - ④ in the paper draft.
  - **Preliminary prior art** (my own search, not a professional one):
    - Xanadu US 11341428 claims only cluster-state generation;
    - Turing Inc. US 10877841 claims parity checks between patches through a bus, but with no outer code and no time multiplexing;
    - Google's yoked codes (2023) use lattice surgery.

    I did not find this combination anywhere.
- **B. Short all-optical rings** (100 ps time bins, about 2.6 m of fiber, transmissivity ≥ 0.998).
  - Mostly Takaya's work; **Takaya will file it.**
  - Please coordinate it with theme A.

*Patent, medium priority* (possibly a divisional of A)

- **C. The yoke-check method on its own**, on time-multiplexed optical hardware.
  - ② hard to detect, since it is at the control level.
  - Closest prior art: the Turing patent above.

*Keep as know-how* (useful, but hard to detect from the product, or already partly patented by others)

- **D.** The scheduling compiler on its own (unless the SDK exposes it, in which case fold it into A).
- **E.** The soft-output decoding chain (Amazon US 11599820 already covers part of it).
- **F.** The AI decoder: the paper draft shows only the result; the method stays internal.
- **G.** Hook-error correction with GKP "flag" measurements.
- **H.** The calibrated emulator and its calibration procedure.
- **I.** Operating-point data: which code, squeezing level and GKP quality to target.

*Not candidates* (negative results for MoQuren): biased/non-CSS codes, magic-state cultivation, lattice-surgery gates and Floquet codes.

**3. Requests for the IP team**

- **Timing:** themes A–C are in my paper draft. Please confirm I should file before posting to arXiv (Europe has no grace period). I have already moved the detailed derivations into an internal-only supplement.
- **Japanese search:** my search could not query J-PlatPat or Patentscope. Could they search G06N10 for:
  - applicants: University of Tokyo, RIKEN, OptQC and NTT;
  - inventors: Furusawa, Takeda, Asavanant and Takase.

  The company's own earlier filings or talks count as prior art too.
- **One claim to read:** please have an attorney read PsiQuantum US 12271714 (fusion-network layout and scheduling).
- **Public talks:** should talks before filing leave out the details of A and C unless under NDA?

I am happy to join the meeting or prepare a one-page technical summary.

Best regards,
Emmanuel

---

## 日本語

**件名：論理層に関する研究からの知財候補について（金曜日の知財ミーティング向け）**

Kentaro さん

知財チームからのご依頼を共有いただき、ありがとうございます。私の最近の研究内容をまだご説明していなかったので、まず概要をご紹介し、そのあとで知財候補を挙げます。

> **更新（10月20日）：本メモ初版からの変更点**
> - **外符号の改善。** チェックにノイズがある現実的な条件では、単純な 3 次元グリッド状のパリティチェック（各チェックは 4 パッチ）が、
>   既発表のマルチヨーク符号を桁違いに上回るため、これを推奨設計としました。内側パッチを少し大きく（d = 5）すると、
>   シミュレーション上の T ゲート誤り率は 22 dB で約 1e-10 に達し、1,000 万 T ゲート規模の計算が視野に入ります（桁の見積もり）。
>   4 次元グリッドも評価中で、より少ないモード数で同等の性能が得られる可能性があります。
> - **ゲート。** 符号をつなぐ標準手法（格子手術）はループ型では機能しないため、すべてのゲートとチェックを横断的 CNOT で行い、
>   外符号のチェックは 2 パッチ間チェックの小さな木構造で読み出します。この木構造をループ型ハードウェアで用いる点が、最も重要な新しい請求項要素です。
> - **AI 復号器：** 学習型復号器により、シミュレーション上で論理ゲート誤りがさらに 10〜25 倍改善します。
> - **知財への影響：**
>   - テーマ A は、時間多重リング上のグリッド外符号（3 次元、場合により 4 次元）、2 パッチチェックの木構造による読み出し、
>     二つの動作点も対象とすべきです。
>   - グリッド外符号と横断的 CNOT によるチェックには先行技術（Google のヨーク符号、Turing 社の特許）があるため、
>     新規性はループ型ハードウェアとの組み合わせにあります。
>   - ノウハウ項目の追加：AI 復号器の学習方法、適応的バッファリング規則、校正手順。
> - **記載箇所の監査：** 論文草稿でノウハウを開示している箇所を確認しました。投稿前に要約または社内補足資料へ移すべき箇所が 6 か所、
>   出願を先に済ませるべき請求項要素を含む箇所が 3 か所あります。一覧（`ip_passage_audit.md`）を知財チーム向けに用意しました。
> - **注意：** まだ何も出願していません。論文・プレプリント・社外講演は出願後にお願いします。明日のジャーナルクラブは
>   他の著者の既発表論文の紹介のみなので問題ありません。

**1. これまでの取り組み**

- **校正済みエミュレータ。** MoQuren の「デジタルツイン」（moquren-emu）を開発しました。時間多重光量子計算機をソフトウェアで再現したモデルで、実機の測定データで校正しており、ノイズを時間ビン単位で再現します。
- **その上での論理層の設計。** このエミュレータを使って、MoQuren で誤り訂正された「論理」量子ビットをどう動かすかを設計しました。
  - GKP 状態と表面符号パッチで符号化した量子ビットを、光リングの時間ビンに格納する方式
  - パッチのリング上への配置と、誤り検出（シンドローム測定）のスケジューリング
  - 論理ゲート（CNOT、H、T）の実行方法
  - 測定結果の復号方法
- **主な成果。** すべてシミュレーション上の結果で、実機ではまだ実行していません。
  1. **パッチの行ごとに 1 本のリングを割り当てた結合リング。** 複数のリングを同じ時間ビンで接続し、パッチの 1 行に 1 本のリングを割り当てると、誤り訂正 1 ラウンドあたりのコストが符号サイズによらず一定になります。
  2. **パッチの上に重ねる「ヨーク（yoke）」符号。** 多数の小さなパッチの上に外符号を重ね、そのチェックを通常の格子手術（lattice surgery）ではなく横断的 CNOT で測定すると、論理誤り率が大幅に下がります。最良の構成である 3 次元グリッドヨークでは、スクイージング 20〜22 dB で論理 CNOT 誤り率が約 1e-8〜1e-9 に達します。
  3. **論理回路全体のシミュレーション。** 論理 Toffoli ゲートを最初から最後までシミュレーションしました。格子手術によるゲートはこのハードウェアでは実用に耐えず、横断的 CNOT によるゲートが有効であることが分かりました。
  4. **AI 復号器。** ニューラルネットワーク復号器により、シミュレーション上で論理ゲート誤りがさらに 10〜25 倍改善します。
  5. **到達水準。** フック誤り（GKP フラグ測定で補正）やノイズを含むチェックを含む回路レベルの詳細なノイズモデル（実機で校正済み）のもとで、最良の構成（22 dB での 3 次元グリッドヨーク）は、標準の復号器で論理メモリ誤り率 1 ラウンドあたり約 9.3e-10、蒸留 T ゲート誤り率約 3.0e-7 に達します。AI 復号器を用いると、論理 CNOT は約 7.4e-10、T ゲートは約 2.7e-8 まで下がります。論理量子ビット 1 個あたりのフットプリントは小さな符号パッチ 2.37 個（GKP データモード約 21 個）です。いずれもシミュレーション値であり、他方式は異なるノイズモデルを用いているため単純な記録比較はできませんが、私の知る限り、連続変数方式や時間多重光方式で、この誤り水準に達する回路レベルの評価はこれまで報告されていません。
  6. **前提条件。** いずれも約 20〜22 dB のスクイージングと、短く低損失なリング（全光フィードフォワード）が前提で、現行機はまだその水準に達していません。
- これらの成果をまとめた論文を準備中です。

**2. 知財候補（知財チームの判断項目による評価）**

（① 事業性、② 侵害の確認しやすさ、③ 協業、④ 社外開示、⑤ その他）

*特許出願：優先度 高*

- **A. 結合した時間多重リングによるラック型システムの論理層**（主テーマ）
  - **内容：** パッチの 1 行に 1 本のリングモジュールを割り当て、同じ時間ビンで接続することで、1 ラウンドあたりのコストを一定にします。パッチの配置とシンドローム測定のスケジューリングを行うコンパイラを含みます。ヨーク符号のチェックは、重み 2 のチェックを木構造に組み合わせて横断的 CNOT で測定し、複数回読み出します。外符号の種類は限定せず、好ましい実施形態は 3 次元グリッドヨークです。
  - **評価：**
    - ① ラックの誤り訂正性能の中核
    - ② 可：リングとリンクの構成は実機の外観から分かり、SDK に記載すれば方式も確認可能
    - ③ リンク・フィードフォワード関連ベンダーとの協業の可能性あり
    - ④ 論文草稿に記載済み
  - **先行技術（専門家ではなく私自身による予備調査）：**
    - Xanadu US 11341428 はクラスター状態の生成のみを請求
    - Turing Inc. US 10877841 はバスを介したパッチ間パリティチェックを請求しているが、外符号も時間多重もなし
    - Google のヨーク符号（2023 年）は格子手術を使用

    この組み合わせはどこにも見当たりませんでした。
- **B. 短い全光リング**（時間ビン 100 ps、ファイバー約 2.6 m、透過率 0.998 以上）
  - 主に Takaya さんの研究に基づくもので、**Takaya さんが出願予定です。**
  - テーマ A との調整をお願いします。

*特許出願：優先度 中*（A の分割出願の候補）

- **C. ヨークチェックの測定方法単体**（時間多重光ハードウェア上）
  - ② 制御レベルのため侵害の確認は困難
  - 最も近い先行技術：上記の Turing 特許

*ノウハウとして管理*（有用だが、製品からは確認が難しい、または他社が一部を既に特許化しているもの）

- **D.** スケジューリング・コンパイラ単体（SDK で公開する場合は A に含める）
- **E.** ソフト出力による復号処理の流れ（Amazon US 11599820 が一部をカバー済み）
- **F.** AI 復号器：論文草稿には結果のみを記載し、手法は社内に留める
- **G.** GKP「フラグ」測定によるフック誤りの補正
- **H.** 校正済みエミュレータとその校正手順
- **I.** 動作点データ：狙うべき符号、スクイージング量、GKP 品質

*候補外*（MoQuren では否定的な結果）：バイアス符号・非 CSS 符号、マジック状態の cultivation、格子手術によるゲート、Floquet 符号

**3. 知財チームへのお願い**

- **出願のタイミング：** テーマ A〜C は論文草稿に含まれています。arXiv 投稿前に出願すべきかご確認ください（欧州には新規性喪失の例外期間がありません）。詳細な導出は既に社内限定の補足資料に移しました。
- **日本の特許調査：** 私の調査では J-PlatPat と Patentscope を検索できませんでした。G06N10 で以下の調査をお願いできますでしょうか。
  - 出願人：東京大学、理化学研究所、OptQC、NTT
  - 発明者：古澤先生、武田先生、Asavanant さん、高瀬さん

  当社自身の過去の出願や講演も先行技術になり得ます。
- **請求項の確認：** PsiQuantum US 12271714（フュージョンネットワークの配置とスケジューリング）の請求項を弁理士に確認いただけますでしょうか。
- **出願前の講演：** 出願前の講演では、NDA 下でない限りテーマ A・C の詳細を控えるべきか、ご指示ください。

必要であればミーティングへの同席や、1 ページの技術概要の作成も可能です。

よろしくお願いいたします。
Emmanuel
