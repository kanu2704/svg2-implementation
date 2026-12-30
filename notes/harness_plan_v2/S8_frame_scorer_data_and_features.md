---
title: "S8 frame scorer: which videos to train and test on, and which features"
subtitle: "Plan, 30 Dec 2026. Nothing is run yet."
---

# 1. What S8 should learn

S8 decides **which seconds of a video the agent is shown**. From our runs (explainer, Parts C and F), the photos fail in two ways:

- **The right action at the wrong moment:** a third of the time misses, a median 10.8 s away. Short actions with photos 5 s or more apart are never timed right.
- **Span ends between photos:** 35-45% of the spans overlap too little, even with close photos.

So S8 should not only learn "is something happening here" (true for 38% of seconds). It should learn two scores for every second:

1. **Boundary score**: does a human-labelled relation or action **start or end** within about 1 s of this second?
2. **Short-action score**: is a **short** relation (under 5 s) happening at this second?

**Only the times matter, not the words.** So any dataset with human start and end times can be used, whatever its vocabulary (VidOR's 50 relation words, EPIC's verbs, and so on).

# 2. The datasets: what each one is built from

| Dataset | Built from | Camera | Videos | Labels | Times of relations / actions | Use for S8 |
|---|---|---|---|---|---|---|
| **PVSG** | 289 VidOR + 55 EPIC-Kitchens + 56 Ego4D videos | third person + head camera | 400 (338 train, 62 val), 76.5 s average | masks, 126 objects, 57 relations | yes, human, at 5 fps | **test** (val 62, and dev80 for the agent); never train on dev80 or val |
| **VidOR** | YFCC100M (Flickr user videos) | third person, everyday | 10,000 (7,000 train, 835 val, 2,165 test with **hidden labels**) | box tracks, 80 objects, 50 relations | yes, human (start and end frame) | **train** (minus PVSG videos) and **test** (val 835) |
| **VidVRD** | ImageNet-VID | third person, mostly animals and vehicles | 1,000 (800 train, 200 test), about 10 s | box tracks, 35 objects, 132 relations | yes, human | **test** (a different source: checks that S8 transfers) |
| **EPIC-KITCHENS-100** | head-mounted cameras in 45 kitchens | head camera | 700 long videos, 100 h | about 90K actions (verb + noun) | yes, human start and end for every action | **train** (minus the 55 PVSG videos) and **test** (its val split) |
| **Ego4D** (EASG, state-change benchmark) | head cameras worldwide | head camera | thousands; needs a signed licence | EASG: action scene graphs with boxes; state change: PRE / PNR / POST frames | yes (PNR = the moment a change happens) | **train**, if the licence is easy (minus the 56 PVSG videos) |
| **Kinetics-GEBD** | YouTube (Kinetics) | mixed | about 55K clips, 10 s | about 1.3M human "event boundary" marks (about 4.8 per video), no vocabulary | yes, boundaries only | **pre-train** the boundary score (a generic "something changes here"); some YouTube videos are gone |
| **Action Genome** | Charades (people acting scripts at home, recorded by Mechanical Turk workers) | third person, indoor | 9,848 | 35 objects, 25 relations (attention, spatial, contact), only on **a few sampled frames** per action | **no proper start/end** | not for boundaries; at most a "something is happening" signal |
| **SVG2 train** | 43K SA-V (crowdworker videos, 54% indoor, 14 s) + 593K Meta PE-Video (motion-centred clips, 16.7 s, first and third person) | mixed | 636K | masks, 6.7M relations, open words | yes, but **from GPT-5 at 1 photo per second** (85% of relations right; 14% of the errors are times) | **optional pre-training on a subset**, at lower weight: huge and varied, but the times are coarse (1 s) and machine-made |
| **SVG2test** | 100 SA-V + VSPW videos | mixed | 100, 13.6 s | masks, 249 relation words, attributes | yes, GPT-5 draft corrected by experts | **test** |

# 3. Avoid testing on training videos (leakage)

- **PVSG's 289 VidOR videos come from VidOR**: remove all of them from VidOR training (the VidOR videos of dev80 and of PVSG val are among them).
- **PVSG's 55 EPIC videos and 56 Ego4D videos**: remove them from EPIC and Ego4D training.
- **SVG2test's SA-V videos may be inside SVG2's SA-V part**: remove them from any SVG2 training subset.
- **VidVRD** (ImageNet-VID) and **VidOR** (Flickr) do not share videos.
- Keep a list of every removed video id with the scorer, so anyone can check.

# 4. Training mix: so it is not biased to one dataset

| Domain | Training data | Why |
|---|---|---|
| Third person, everyday | VidOR train minus PVSG (about 6,700 videos) | closest to PVSG's VidOR part (72% of PVSG) |
| Head camera, hands and objects | EPIC-KITCHENS-100 train minus PVSG (cut into 60 s windows); Ego4D EASG / PNR if licensed | our weakest part (EPIC recall 18-21%); hand-object actions (holding, cutting, opening) |
| Generic changes | Kinetics-GEBD train subset (for example 20K) | teaches "something changes here" with no vocabulary |
| Large and varied (optional) | SVG2 subset (for example 20-50K, SA-V part first), lower weight | variety of scenes; coarse times |

- **Balance by domain**: sample training windows equally from the three or four domains, so VidOR does not dominate.
- **Check transfer**: train once without EPIC/Ego4D and test on EPIC. If head-camera results drop a lot, the head-camera data is needed.
- **Test sets** (human labels, never trained on): PVSG val (62, reported per source), dev80 (agent runs), VidOR val (835), VidVRD test (200), SVG2test (100), EPIC-KITCHENS-100 val.

# 5. Features: what the literature shows

**First, an honest note.** I searched for papers that choose frames for **video scene graph generation** (relations and triplets) with VLM agents and found **none that measures it directly**. The evidence below comes from video question answering and action recognition: it shows these features help a model see the right moments, but **we still have to prove the effect on triplet recall ourselves** (Section 6).

| Evidence | What it shows | Feature it supports |
|---|---|---|
| AKS, CVPR 2025 (Tang et al.) | choosing frames by **relevance to the question plus coverage of the video** beats top-k and uniform sampling (LongVideoBench, VideoMME) | relevance + a coverage rule |
| BOLT, CVPR 2025 (Liu et al.) | **CLIP** frame-question similarity with inverse transform sampling: Video-MME 53.8 -> 56.1, MLVU 58.9 -> 63.4 (arXiv version); uniform sampling does badly on noisy videos | CLIP features |
| KFS-Bench, WACV 2026 | being precise is not enough: **scene coverage and balance** also decide QA accuracy | coverage and balance rules (matches our Stage 0: placement alone moved photos away from the end of videos) |
| T*, CVPR 2025 (Ye et al.) | searching frames with **object detectors** (spatial grounding): GPT-4o 50.5 -> 53.1 and LLaVA-OneVision-72B 56.5 -> 62.4 on LongVideoBench XL at 32 frames | object-detector features (which objects are visible) |
| VideoTree, CVPR 2025 | clustering **CLIP** features plus relevance: EgoSchema 61.1, NExT-QA 75.6; CLIP did 1.8 points better than DINOv2 in their test | CLIP features, diversity |
| Frame-Voyager, ICLR 2025 | **learning** which frame combinations lower the video model's loss beats uniform and retrieval sampling | train the selector on the agent's own outcome (later step) |
| MGSampler, ICCV 2021 | **motion-guided** sampling (differences between frames) beats fixed sampling for action recognition on 5 benchmarks (for example +1.4 top-1 on Something-Something V2 in one setting) | motion features |
| GEBD, ICCV 2021 (Kinetics-GEBD) | humans agree on event boundaries without any vocabulary; boundaries can be learned | a boundary-detection target |
| Ego4D PNR, hand-object contact work (for example ContactTransition: about 8.5K touch and 8K release marks) | the moment of **hand contact or a state change** marks the start and end of egocentric actions | hand-contact and state-change features for head-camera videos |
| FocusGraph, 2026 preprint | sparse **optical flow** inside clips to pick keyframes for egocentric long-video QA | optical flow |

**Features to try, cheapest first:**

1. **CLIP (or SigLIP) embedding change** between neighbouring seconds: semantic change. Already available as `--scan_features clip`; better than the pixel colours used on Aditi's machine.
2. **Motion**: frame difference or optical-flow magnitude per second: where something moves.
3. **Objects and hands**: object-detector counts for the PVSG object list (for example Grounding DINO or YOLO-World), and a hand-object contact detector for head-camera videos: where an interaction starts or stops.
4. **A learned boundary head** on top of 1-3, trained on the mix of Section 4.
5. Later, **question-aware relevance** (CLIP text-image similarity to a relation, as in AKS and BOLT), for focus checks (S4).

Always combine the score with **a coverage rule** (a photo at least every N seconds, and the first and last seconds), as AKS and KFS-Bench show.

# 6. How to test it (offline first, no API calls)

On every test set, at 8, 16, 24 and 32 photos per video, per source (VidOR / EPIC / Ego4D):

1. **Coverage**: share of human relations with at least one photo inside (all, and short ones separately). This is what Stage 0 measured.
2. **Bracketing**: median distance from each relation's start and end to the nearest chosen photo.
3. **Span quality**: if the agent saw exactly the relation's photos, how often would the frame-gap rule give a span that overlaps the human span by more than half?

Compare evenly spread photos, the current S8, and each new feature set. **Only the best one goes to agent runs**: on dev80 as `v4_s8_learned` together with S9 (more photos), then on PVSG val.

# 7. Cost and access

- **Features**: one photo per second. VidOR about 250K seconds, EPIC about 360K, a GEBD subset about 200K, an SVG2 subset about 300-600K. CLIP on one GPU handles roughly a thousand photos per second, so video decoding is the slow part (hours, not days). The scorer itself is small: minutes to train.
- **Downloads**: VidOR and EPIC-KITCHENS-100 are large (start with a subset if disk is short). Ego4D needs a signed licence. Kinetics-GEBD needs YouTube downloads (some videos are gone). SVG2 data is released by its authors.

# Sources

- SVG2 paper (arXiv 2602.23543v3): datasets, Table 1, PVD = PE Video Dataset (ref. 7).
- PE Video Dataset: https://ai.meta.com/datasets/pe-video/
- SA-V / SAM 2: https://arxiv.org/abs/2408.00714 , https://ai.meta.com/datasets/segment-anything-video/
- PVSG: https://arxiv.org/abs/2311.17058 , https://github.com/LilyDaytoy/OpenPVSG
- VidOR: https://xdshang.github.io/docs/vidor.html
- EPIC-KITCHENS-100: https://arxiv.org/abs/2006.13256
- Action Genome: https://arxiv.org/abs/1912.06992
- EASG: https://arxiv.org/abs/2312.03391 , https://github.com/fpv-iplab/EASG
- Kinetics-GEBD: https://arxiv.org/abs/2101.10511
- AKS: https://arxiv.org/abs/2502.21271
- BOLT: https://arxiv.org/abs/2503.21483
- KFS-Bench: https://arxiv.org/abs/2512.14017
- T*: https://arxiv.org/abs/2504.02259
- VideoTree: https://arxiv.org/abs/2405.19209
- Frame-Voyager: https://arxiv.org/abs/2410.03226
- MGSampler: https://arxiv.org/abs/2104.09952
- Hand-object contact transitions: https://arxiv.org/abs/2611.13486
- FocusGraph: https://arxiv.org/abs/2603.04349
