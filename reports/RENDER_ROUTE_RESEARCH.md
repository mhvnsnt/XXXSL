# XXXSL Render Route Research — GPU routes that do not restrict adult/bare-body 3D content

Date: 2026-12-12. Trigger: Kaggle unpublished all three Eirie render-input datasets
(batch-a-inputs, batch-a-inputs-eirie, eirie-pilot-inputs) on 2026-12-11 for sexually
suggestive/explicit content. Kaggle is struck as a render route; re-uploading risks the account.

Workload: batch Blender Cycles renders of adult female 3D models (bare body base, physics
testing). Inputs are large .blend/model files; outputs are stills/video. Not pornography
production, but any platform that scans datasets/notebooks will flag bare-body content the
same way Kaggle did. The deciding factor is therefore **written content policy + whether
anyone scans the files**, not raw GPU price.

Prices below are Dec 2026 list/market snapshots from the cited sources; marketplace prices move.

---

## 1. Self-controlled GPU rental (our instance, our business)

### SaladCloud — strongest written policy evidence
- **Policy:** Salad's own documentation explicitly describes mature/adult image, text and
  video container workloads, with host opt-in controls ("Adult Workload Preferences").
  Its Terms (updated 2026-09-29) prohibit unlawful use/CSAM, with no adult-content ban.
  This is the only provider found that affirmatively documents adult workloads.
  Sources: https://adultbusinesshub.com/en/nsfw-ai-gpu-cloud/ ,
  https://salad.com/terms/saladcloud/
- **Hardware/prices (per GPU-hour, vCPU+RAM included, per-second billing, no minimum,
  no ingress/egress fees):** RTX 4090 $0.160 (Lowest/batch) – $0.440 (High);
  RTX 5090 $0.250–$0.600; RTX 3090 ~$0.090–$0.200. Source: https://salad.com/pricing/
- **Catch:** distributed consumer PCs ("Chefs"), container-only (bring a Docker image,
  no VM/SSH workstation), interruption-tolerant design — nodes disconnect, jobs reallocate.
  Files run on strangers' home machines. Fine for retryable frame batches with encrypted
  transfer and no long-term storage; wrong for anything needing a persistent workstation.
  Blender headless in a container works, but the pipeline must be built as a queue:
  container pulls scene, renders frames, pushes outputs to object storage, exits.

### Vast.ai — cheapest, terms silent on adult content
- **Policy:** Terms of Use (version date 2026-09-01) prohibited-activities list covers
  criminal/tortious activity, scraping, harassment etc. — **no adult/pornography clause
  found**; terms never mention outputs. No dataset scanning: you rent a container/VM from
  a marketplace host and SSH in. Sources: https://vast.ai/terms ,
  https://adtestbench.com/compare/runpod-vs-vast-ai/
- **Prices (verified on-demand, read 2026-12-03):** RTX 4090 from $0.32/hr, median $0.47,
  middle verified offer $0.51; RTX 5090 from $0.49; H100 SXM from $2.16. Interruptible
  (bid) 4090s from ~$0.07/hr but can be stopped by higher bids. No minimum rental;
  billed per second; disk bills while instance exists; bandwidth priced per host
  (check $/TB upload/download on the offer). Source: https://adtestbench.com/compare/runpod-vs-vast-ai/
- **Catch:** marketplace hosts are individuals/small operators; host can technically access
  the instance disk. Pick verified hosts (reliability/network checks), prefer
  datacenter ("blue label"/Secure Cloud) hosts for anything sensitive, treat instance as
  ephemeral: upload inputs, render, download outputs, destroy. Blender headless: yes,
  standard Docker/SSH workflow, templates exist.

### RunPod — popular, but written terms bar adult content
- **Policy problem:** despite its permissive reputation for Stable Diffusion, RunPod's
  Terms (updated 2026-03-24), section 6, list "pornography or graphic adult content,
  images, or other adult products" among unauthorised content, with termination/lifetime
  ban as possible outcomes. Section 5 also lets RunPod use content in aggregated/anonymised
  form to improve services. Enforcement in private pods appears lax, but on paper this is
  the same exposure class as Kaggle: one policy sweep and the account/balance is gone.
  Sources: https://adtestbench.com/compare/novita-vs-runpod/ ,
  https://pornworks.life/comparisons/renting-cloud-gpu-for-nsfw-vs-buying-a-card
- **Prices:** RTX 4090 $0.34/hr Community Cloud, $0.89 Secure Cloud; RTX 5090 $0.69/$1.39;
  H100 SXM $2.69/$4.39. Prepaid balance, credits non-refundable, no data-transfer fees,
  network volumes (Secure only) $0.07/GB/month. Source: https://adtestbench.com/compare/runpod-vs-vast-ai/
- Verdict: usable only with eyes open; do not build the standing pipeline on it.

### Lambda Labs — datacenter-clean, expensive for rendering, wrong GPUs
- Own datacenters, per-minute billing, no egress fees, credit card required (no debit/prepaid),
  $10 pre-auth hold, instances cannot be paused. Prices (effective 2026-11-16):
  A10 24GB $1.29/hr, A100 40GB $1.99, A100 80GB $3.19 (8x only), H100 PCIe $3.79,
  H100 SXM $4.89. No RTX 3090/4090 consumer cards.
  Sources: https://troiana.net/guides/lambda/ , https://hips.com/alternatives/lambda-labs
- No adult-content clause surfaced in research, but no affirmative allowance either;
  standard enterprise AUP risk. A100/H100 have no RT cores and are poor Cycles value
  (see §4). Not recommended for this workload.

### Paperspace (DigitalOcean) — legacy, notebook-shaped, public free tier
- Gradient notebooks: Free plan = public projects only, 5 GB, free M4000, 6-hour sessions;
  Pro $8/mo (private projects), Growth $39/mo. Paid machines: A4000 $0.76/hr,
  A6000 $1.89, A100 $3.09, A100-80G $3.18, H100 $5.95. DigitalOcean steers new users to
  its own AI products; nothing new shipped since Dec 2023.
  Sources: https://www.paperspace.com/pricing , https://fastero.com/blog/paperspace-gradient
- Public-projects free tier is disqualifying for bare-body work; paid tiers are
  notebook/VM hybrids at datacenter prices with no adult-policy clarity. Skip.

### TensorDock / Hyperstack / FluidStack — aggregators and enterprise clusters
- TensorDock: marketplace/aggregator, RTX 4090 ~$0.34–0.44/hr, A100 80GB ~$0.99–1.42,
  H100 ~$2.19–2.99, hourly/spot, modular VM sizing, Windows instances available
  (useful for some 3D tools). Hyperstack: European datacenters, A100 $0.95 reserved /
  $1.35 on-demand, L40S ~$0.85, zero egress, per-minute. FluidStack: reserved
  multi-month enterprise clusters, H100 ~$1.95–3.19 equiv. — wrong shape for ad-hoc batches.
  Sources: https://www.vpsrated.com/cheapest-gpu-cloud-providers ,
  https://nemulai.com/blog/gpu-cloud-pricing-comparison
- No adult-content policy evidence found either way for these three; treat as
  "ask/verify in writing before relying on them," same class as Lambda.

### Dedicated Blender render farms (worth knowing)
- **RenderStreet:** terms state "We do not scan or look into the contents of your file or
  your resulting rendered job"; allowed content = any project the customer has rights to
  and is legally allowed to render. RenderStreet One: $59.97/mo unlimited Blender CPU
  rendering; GPU (L40S 48GB) on pay-per-use side. Isolated bare-metal + cloud overflow.
  Sources: https://render.st/terms/ , https://render.st/renderstreet-vs-sheepit/
- **blender.farm:** acceptable use bans only illegal content (CSAM etc.), 18+ to use,
  renders Cycles/EEVEE on RTX 5090 pods, monitors only for non-render workloads.
  Source: https://www.blender.farm/terms
- **GarageFarm:** commercial farm, NDA/confidentiality, ISO 27001, Cycles supported;
  per-GHz/GPU-hour pricing, quote-based. Source: https://garagefarm.net/blender-render-farm
- **SheepIt (free): AVOID.** Terms list "uploading pornographic or other NSFW projects"
  as abuse; project files go to anonymous volunteers; 2 GB cap; animations only.
  Source: https://www.blender.farm/blog/free-blender-render-farm

## 2. Free tiers — none genuinely safe for this content
- **Google Colab:** disallowed activities include creating deepfakes; Google's generative-AI
  prohibited-use policy restricts sexually explicit material; free tier blocks SD web UIs
  and flags accounts. Risk is the whole Google account (Gmail/Drive), not just Colab.
  Sources: https://research.google.com/colaboratory/faq.html#gpu-availability ,
  https://aiimagegeneratornsfw.com/google-colab-nsfw-ai-alternatives-2026/
- **Kaggle:** struck (this incident). **Hugging Face ZeroGPU:** 5 min/day, content-moderated
  platform — useless for batches and same scanning risk.
- **Modal:** $30/month recurring compute credit (card on file), T4 $0.59/hr, A10 $1.10,
  A100-80 $2.50, H100 $3.95 — about 27 A10-hours/month free. Serverless containers;
  adult-content policy not verified in this research — check AUP before any bare-body job.
  Sources: https://fastero.com/blog/free-gpu , https://ai.techwaveacademy.com/guide/compute.html
- **Signup credits that actually pay for GPUs:** Vultr up to $300/30 days (no excluded
  products listed; ~125 A100-80GB hours at $2.397/hr), DigitalOcean $200/60 days
  (GPU Droplets not excluded). GCP $300 trial cannot add GPUs; Azure free account gets
  no GPU quota; AWS credits need Paid plan + quota request; Akamai excludes GPU plans.
  Source: https://cloudpickguide.com/free-cloud-gpu-credits/
- Honest summary: there is no standing free GPU tier that is both batch-sized and
  content-unscanned. Free = one-off signup credits (Vultr/DO) or Modal's monthly credit
  if its AUP checks out.

## 3. Self-hosting / Oracle
- **Oracle Cloud:** Always Free has **no GPU** (Ampere A1 CPU only; allocation reportedly
  halved to 2 OCPU/12 GB in June 2026). New accounts start with **zero GPU quota** —
  a service-limit increase request through the support portal is required, typically days.
  That is exactly the pending verdict. Paid shapes: VM.GPU.A10.1 (1x A10 24GB) $2.00/hr
  list (some sources $1.27–1.50), V100 $2.95, A100 only as 8-GPU bare metal
  ($4.00/GPU-hr = $32/hr node), H100 8x at $10/GPU-hr. $300/30-day trial credit exists.
  Egress: 10 TB/month free, then $0.0085/GB. Per-second billing after 1-min (VM) /
  1-hour (bare metal) minimums.
  Sources: https://gpurentalprices.com/providers/oracle ,
  https://www.thundercompute.com/blog/oracle-cloud-oci-gpu-pricing
- Oracle is a hyperscaler AUP environment: no dataset scanning of a private VM in
  practice, but also no affirmative adult allowance. The A10 is a weak Cycles card
  (see §4), so even a granted quota is a mediocre render route at $2/hr.
- Other free credits: see §2 (Vultr/DO are the only ones that straightforwardly buy GPU time).

## 4. Practical route for XXXSL batches
- **GPU choice matters more than provider:** Cycles/OptiX scales with RT cores + FP32.
  Blender Open Data medians (samples/min): RTX 4090 ~11,553; RTX 5090 ~16,111 (+39%);
  A100 40/80GB ~3,000–3,800; A10 ~2,500–3,200; H100 ~6,049. An RTX 4090 renders roughly
  **3x an A100 and 4x an A10** in Cycles, at a fraction of their hourly price.
  Rent consumer RTX cards, not datacenter A100/H100.
  Sources: https://irendering.net/rtx-4090-render-benchmark-2026-blender-v-ray-redshift-octane-results/ ,
  https://github.com/bradyajohnston/farmhand/blob/HEAD/docs/gpus.md
- **Cost per batch (illustrative):** a 4-hour 4090 batch = ~$0.64–1.76 on Salad
  (batch–high priority), ~$1.28–2.04 on Vast verified on-demand, $1.36 RunPod Community /
  $3.56 Secure. Even a full day of 4090 rendering is roughly $4–12 on the cheap routes.
  The real costs are pipeline setup and file transfer time, not GPU hours.
- **Privacy posture:** every rented machine is someone else's hardware; marketplace/
  distributed hosts can technically read instance disks. Rules that keep us safe:
  ephemeral instances only (destroy after batch), inputs transferred over SSH/TLS,
  no persistent volumes holding model files, outputs pulled immediately, nothing
  irreplaceable stored on the rental, neutral filenames/job names. Encryption at rest
  on the instance adds little once Blender must read plaintext; ephemerality is the control.
- **Pipeline shape:** headless Blender in Docker (`blender -b scene.blend -a` with OptiX),
  scene + textures packed in one archive, frame-range sharding across instances for
  animation, outputs to object storage or straight back over SSH. Salad needs this as a
  queue/container job; Vast allows a plain SSH box, closer to how the crew already works.

## Ranked recommendation
1. **Best paid route: Vast.ai verified RTX 4090/5090 on-demand** (~$0.32–0.51/hr) —
   cheapest SSH-box workflow, terms silent on adult content, no scanning. Use verified/
   datacenter hosts, ephemeral instances. Runner-up on policy alone: **SaladCloud**
   (only provider that affirmatively documents adult workloads; $0.16–0.44/hr for a 4090)
   once a container/queue pipeline exists and interruption tolerance is acceptable.
2. **Best free route:** one-off signup credits that buy real GPU time — **Vultr $300/30d**
   or **DigitalOcean $200/60d** — plus **Modal's $30/mo** credit if its AUP verifies clean.
   No standing free tier is safe for bare-body batches.
3. **Keep Oracle as-is:** verdict pending; even if granted, A10 at ~$2/hr is ~4x slower
   in Cycles than a $0.40 4090. Useful as a general VM, not the render route.
4. **Avoid:** Kaggle, Colab, SheepIt, Hugging Face (content-scanned/moderated, account risk);
   Paperspace free tier (public projects); RunPod as a standing pipeline (written terms
   bar graphic adult content despite lax enforcement — balance/account at risk);
   Lambda/Hyperstack/FluidStack for rendering (wrong GPUs, enterprise pricing/shape,
   no policy clarity); A100/H100 rentals generally (no RT cores, poor Cycles value).

Nothing was signed up for and no money was spent in this research. Any paid route needs
the user's explicit money word before an account is funded.
