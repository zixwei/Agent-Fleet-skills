# Limits and troubleshooting

The page enforces its own limits and is always right. The numbers below were correct in December 2026. If the page shows a different number, believe the page. **Never quote credit prices from this file.** Read the cost chip next to Send each time.

## General limits
| Limit | Value |
|---|---|
| Generations running at once | 4 ("Up to 4 generations can run at once…") |
| Confirmation dialog | Any single generation over 500 credits |
| Chat attachments | Images ≤ 15 MB, videos ≤ 80 MB |
| Voice script | 10,000 characters |
| Unsaved results | If a result could not be saved to My Stuff, it is kept for 24 hours only |

## Video models in the quick-pick strip (labels on the page)
| Model | Page blurb |
|---|---|
| Seedance 2.5 | Up to 30s |
| Seedance 2.0 Fast | Best value |
| Seedance 2.0 Mini | Cheap, try first |
| Omni Flash | Edit video |
| Kling | Character reference |
| Kling 4.0 | Refs + edit, 30s |
| Wan 3.0 | 30s + native audio |

The full list is in the video model button. Some models are free for a while or have promotions; the chip shows the current price.

## Reference limits per model (Reference workflow)
| Model | Images | Clips | Audio |
|---|---|---|---|
| Seedance 2.5 | 30 | 10, sharing ≤ 30 s | 10, sharing ≤ 30 s |
| Seedance 2.0 / Fast / Mini | 9 | 3, ≤ 15 s combined | 3 |
| Wan 3.0 / Prime | 10 | 5, sharing ≤ 15 s (input + output ≤ 30 s) | 5, sharing ≤ 15 s |
| Kling 4.0 | 10 | 5 (30 s combined) | none (audio is always generated) |
| Kling O3 Ref | 4 | none | none |

## Edit and Upscale source clips
| Workflow / model | Source clip |
|---|---|
| Edit · Seedance 2.5 | 4–30 s |
| Edit · Wan 3.0 (default) | 2–15 s |
| Edit · Omni / Kling O3 | 3–10 s |
| Edit · Kling 4.0 | 3–30 s, up to 4 reference images |
| Upscale | ≤ 60 s, < 200 MB, outputs 720p / 1080p / 2K / 4K |
| Motion · Follow Image / Follow Video | up to 10 s / up to 30 s |

## Messages and what to do

| You see | Meaning | Do |
|---|---|---|
| Send button is greyed out | Already at 4 running jobs, pricing still loading, or an upload still running | Wait 5–10 s and look again. Do not click repeatedly |
| Login notice / redirected to /login | Not signed in | Ask the user to sign in. Never type credentials |
| **Insufficient Credits**: Required X, Current Y | Not enough credits | Report both numbers. Suggest a cheaper model or a shorter duration. Do not buy credits |
| **High Credit Cost** | Over 500 credits | Ask the user. Confirm only with their yes |
| "Rate Limit Reached" / "Server Busy" / "Request Timed Out" | Provider or queue is busy | The dialog may count down and retry by itself. Otherwise wait and ask the user before retrying |
| "…slots are full (max N)" / "…combined limit…" | Too many references or too many seconds | Remove one, or switch to a model with higher limits. Ask if this changes the model |
| "This model does not take a video reference" / "…images only…" | Wrong reference type for the model | Switch to the Reference workflow or a model that takes clips, or use images |
| "Remove chat reference uploads before using a start frame" | Start / End needs a clean composer | Remove the chat uploads, then set the frames |
| "This clip is Ns. {model} needs a source clip between A and B seconds" | Edit source has the wrong length | Pick another edit model, or ask the user to trim it first (result **Edit** can trim) |
| "Source speech must be Chinese or English" | Translate limitation | Tell the user. Nothing to retry |
| Red error card in the feed | That generation failed. Its credits are normally refunded | Read the message to the user. Retry only with approval |
| Face-verification / consent prompt | Real-face check for some models | The user must complete it themselves |
| A result "could not be saved to My Stuff" | Stored temporarily, deleted after 24 h | Tell the user and offer **Download** |

## If the page looks different
The site is updated often. If a label in these files is missing:
1. Look for the `data-tour` attribute (page-map.md). These change less often than labels.
2. Hover nearby buttons and read their hints, or run **Tutorial** for the current agent type.
3. If you still can't find it, tell the user what you see. Do not guess with paid actions.
