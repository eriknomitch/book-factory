# Image generation APIs

Checked: 2026-11-22. Figures in the comparison come from the vendors' documentation and pricing pages listed under Sources. Figures under "Measured" come from requests made that day through OpenRouter. This field changes monthly: re-check before relying on a model name or a price.

## What the pipeline needs

- The same child and the same painting style on every page, matched to reference images.
- No text in the image.
- Square output of at least 2625 px, which is 8.75 in at 300 ppi.
- Access with an API key alone.

## Comparison

| Provider | Models | Reference images | Largest square | Price at largest size |
|---|---|---|---|---|
| Google Gemini | `gemini-nano-banana-2.1`, `gemini-3-pro-image` | Up to 14 | 4096 x 4096 | US$0.113 (Nano Banana 2.1), US$0.24 (Pro) |
| OpenAI | `gpt-image-2.6-sunburst`, `gpt-image-2.6-flare` | Up to 16 | About 2880 x 2880, derived from the stated limits | Billed by token. Per-image price at this size not found. |
| Black Forest Labs | `flux-3-image` | Up to 10 | 2048 x 2048 with references | US$0.10 |
| Ideogram | `ideogram-4-6` | Up to 5. A dedicated character reference exists on version 3.0 only. | 4096 x 4096 | Not listed for 4K |
| Recraft | `recraftv4_1_pro` | Style from up to 10 images. No character reference. | 2048 x 2048 | US$0.21 |

OpenRouter is not a model vendor. Its image API (`POST https://openrouter.ai/api/v1/images`) reaches the Gemini, OpenAI, Black Forest Labs, and Recraft models above with one key. On 2026-11-22 its model list had 70 image models.

Other facts:

- No provider checked has a reliable "no text" switch for its current models. It is a prompt instruction everywhere.
- No usage policy read prohibits illustrated, non-sexual images of children.
- Google adds an invisible SynthID watermark to every image.
- OpenAI's own guide lists consistency of recurring characters as a limitation.

## Measured through OpenRouter

22 requests for the pilot of Helpful Little Tricks, US$1.64 in total.

| What | Result |
|---|---|
| `google/gemini-nano-banana-2.1` at 1K | 1024 x 1024 px. US$0.043 to 0.061 with three reference images. Under a minute. |
| `google/gemini-nano-banana-2.1` at 2K, 3:2 | 2528 x 1696 px. US$0.065. |
| `google/gemini-nano-banana-2.1` at 4K | 4096 x 4096 px. US$0.124 to 0.130. Under 2 minutes. Real detail at full size, not an enlarged small image. |
| `google/gemini-3-pro-image` at 2K, 3:2 | 2528 x 1696 px. US$0.142. |
| `openai/gpt-image-2.6-sunburst`, quality high, 3:2 | 1536 x 1024 px. US$0.074. No resolution setting is offered for this model. |
| Character consistency | All three models drew the same child from three reference images on the first try |
| Empty headline area | Asking for the top 34% empty gave art starting at 19% to 33%. Asking for 40% gave 33% to 38%. |
| Direction of arrows | Clockwise and counter-clockwise arrows were correct in 4 of 4 drafts |
| Hands | 1 of 3 drafts of a two-hand page had a hand with four digits |
| Re-rendering a 1K draft at 4K with the draft as a reference | Kept the composition in 5 of 5 cases |
| Cost per finished page | About US$0.30: three or four 1K drafts and one 4K render |

Limits met:

- OpenRouter holds back credit for every request in flight. With US$15 of credit, two of ten parallel requests were refused with HTTP 402 until others finished. `factory/art.py` waits and retries.
- One request for a blank sheet of paper, with an illustration as the reference, was refused by Gemini as "flagged for copyrighted or trademarked content". The blank paper image is made from the empty part of a master instead.

## Upscaling

Not needed when the model returns 4096 px. Options found, in case a model capped at 2048 px is used: Recraft crisp upscale at US$0.004 per image, Topaz on Replicate at US$0.05. Real-ESRGAN runs on a CPU but its authors call that "extremely slow".

## Not verified

- Per-model rate limits. Google publishes them only in its console.
- How often each provider's safety filter wrongly refuses images of a child character. None of 22 requests containing the child was refused.
- OpenAI's cost and behavior above 1536 px.
- Prices for the same models when called at the vendor directly, compared with OpenRouter.
- Whether stores treat an image with a SynthID watermark differently.
- Store rules on AI-generated content. KDP asks publishers to declare it. The current wording was not read.

## Sources

- OpenRouter: [image generation](https://openrouter.ai/docs/features/multimodal/image-generation), [image models](https://openrouter.ai/api/v1/images/models)
- Google: [image generation](https://aistudio.google.com/docs/image-generation), [pricing](https://aistudio.google.com/docs/pricing), [rate limits](https://aistudio.google.com/docs/rate-limits), [use policy](https://policies.google.com/terms/generative-ai/use-policy)
- OpenAI: [image generation guide](https://developers.openai.com/api/docs/guides/image-generation), [pricing](https://developers.openai.com/api/docs/pricing), [usage policies](https://openai.com/policies/usage-policies/)
- Black Forest Labs: [pricing](https://bfl.ai/pricing), [usage policy](https://bfl.ai/legal/usage-policy)
- Ideogram: [API pricing](https://ideogram.ai/pricing/?pricing_tab=api), [rate limits](https://developer.ideogram.ai/v2/ideogram-api/rate-limits)
- Recraft: [API pricing](https://www.recraft.ai/docs/api-reference/pricing), [endpoints](https://www.recraft.ai/docs/api-reference/endpoints)
- Replicate: [Topaz image upscale](https://replicate.com/topazlabs/image-upscale)
- Real-ESRGAN: [FAQ](https://github.com/xinntao/Real-ESRGAN/blob/master/docs/FAQ.md)
