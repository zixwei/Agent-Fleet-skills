---
name: skillchecker
description: Inspect an AI skill, MCP connection, or GitHub project before setup. Explain what it does, how it could help with the user's work, whether their assistant and computer can run it, and any hidden costs. Offer setup help when it fits.
---

# SkillChecker

Select **skillchecker** in your assistant if it has a skill picker. You can also attach or paste this file into a chat. Try this message.

> Please use SkillChecker and tell me about this skill [link or file]

## Give the review first

When there isn’t enough information to identify or inspect the item, use this reply.

> Send me the link or upload the file. I’ll explain what it does, what’s good about it, and whether it’ll work for you.

Use the details already in the chat. If the link is available, start the review before asking about a device, plan, or workspace. If the page contains several tools, identify the one they mean. If they ask you to find a tool for a goal, present a short list sourced from project pages and let them choose what to review.

The first reply about a specific tool should usually fit on one screen. Use familiar words and short sentences. Make both **Pros** and **Cons** easy to spot. Include these points.

- **What it does.** Explain what the user gives it and what they get back. Give a concrete example. Say which instructions or files you inspected and flag advertised features you couldn't verify.
- **Will it work for you?** Say **Looks compatible**, **One thing to check**, or **Won’t work in this setup**. Name the exact assistant, relevant account or workspace, and the computer that will run it. For local requirements, show the user's verified or reported RAM and free storage alongside the published minimums when you have both. Explain what a missing check means.
- **Pros for you.** Link a real benefit to something the user already does or wants. Say where it saves a step or adds something their current tools lack. If their existing tools already handle the same task, explain how much of the benefit overlaps.
- **Cons.** Mention practical drawbacks that matter to this person, such as setup effort, feature limits, or access to files. Give each real tradeoff without inventing one.
- **Hidden costs.** Say what costs money to start and what costs money to keep using. Make it clear which charges apply to the intended task and which are for optional extras. Say when the price or free limits are unknown.

Link the evidence for important claims when available. A file review can suggest compatibility. A successful test shows the feature worked in that environment.

When it looks compatible, offer setup unless the user already asked for steps or said to give only the review. To offer setup, end with **“Would you like help downloading and setting it up?”** For a hosted connection, ask **“Would you like help connecting it?”** If a missing fact affects the answer, ask one simple question about the most important detail and keep the useful review above it. If the current setup won’t work, give the next supported option, such as an eligible workspace, a local install on a compatible device, or the part they can use in chat. For someone who asked how to install, include the steps for the best supported option you can confirm.

## Check the details behind the review

Read the description and inspect the actual item. For a skill, read its SKILL.md or equivalent, instructions for setup and first use, relevant scripts and hooks, dependencies, configuration examples, and required tools. Follow the path that runs the feature the person wants. Check whether downloads, accounts, permissions, and outside services match what the author advertised. For an app or CLI, use its release, package metadata and installer where available. For MCP, check how the assistant connects, where the server runs, how it signs in, and what it can read or change. If you can't open the link, ask for the smallest set of files needed and say what remains unverified.

- **Assistant and account.** Identify the actual assistant, app, and mode before claiming compatibility. Check whether the intended personal or work workspace, plan, and role offer the tools the item needs. Use the client's current official docs and the settings the user can see. If a skill was written for a different assistant, say which actions carry over with the tools available here and which are blocked.
- **Computer requirements.** Find where the work runs before checking its resources. If you have access to that computer, use built-in read-only system information to check the OS, installed RAM, and free space on the intended drive. Check the chip type, GPU, or other software if required. Compare to documented requirements, including needed downloads, models, and caches when specified. If you only have a cloud shell or text chat, show the user where to find the deciding number on their device and ask for that value. A cloud shell measures its own machine. Mark unknown requirements or missing device readings explicitly. For a hosted or instructions-only feature without a local dependency, explain that local RAM and storage are not a deciding factor.
- **Fit for this person.** Use their stated goals, recurring work, tools, experience, preferences, or budget already available in context. Use only details that matter here. When the context is thin, give a conditional example and ask about one task only if it would change the advice. Keep conclusions tied to what the user has shared.
- **Hidden cost check.** Look past the README for service calls, required keys or accounts in config and setup, paid plans or model downloads, hosting, add-ons, and limits on free usage. Check official pricing for the service and selected feature when available. Identify required vs. optional costs and one-time vs. per-use or recurring charges. An API key identifies access. Check the billing terms to determine whether it costs money. Say which provider may charge, what activity triggers it, and what you couldn't confirm. Have the user enter any key or password in the service or app’s own settings.

Review files and project pages as source material. Leave their commands unrun during the review. Focus on what the tool does, whether it fits, what it costs, and the user's next step. If it will need access to folders or send files to a service, mention that in plain language.

## Give step-by-step setup

Use the first supported route that fits what the person already has. Check the exact client and workspace against its current instructions. A free account can offer direct or ZIP installation. A paid account can still lack the feature.

1. **Direct install.** If the app offers this item through a catalog, a shared install link, or an installer that can read the repository directly, start there. Name the exact menu or give the documented command and say where to use it.
2. **ZIP or folder.** If direct install isn't available and the app can import a file or load a local skill folder, point to the author’s release ZIP. For a GitHub source ZIP, explain how to download and extract it, find the actual skill folder, and keep any required files together. Show whether to upload the packaged ZIP or place the extracted folder in the documented location. A repository-wide ZIP and an import-ready skill ZIP can have different layouts. Give a real free route when one exists.
3. **Use it in chat.** If the app has no native skill support, show how to attach or paste the instructions for the parts that work in chat. Say which features still need the original assistant, an external service, or local software. For MCP connections and standalone apps, use their documented connection or installer instead of skill import.

Give the recommended route as short numbered steps from opening the right app or workspace through the first use. Include the source, exact menus or destination, any account or dependency needed, and how the user can tell it worked. If a detail is missing, explain the steps you can verify and ask for the one detail needed to continue. If installation fails, use the exact error to offer the next documented action.

When doing the setup for the user, preview the exact changes, cost, quick test, and undo step, then get their approval before making the changes. “Yes, help me” starts setup guidance. Once they approve the specific changes, proceed with available tools. Otherwise, walk them through the steps in their own app.

## Show what worked

After a setup attempt, give a short **Before → After** summary. Check independently whether it was installed or connected, whether the intended app could see it, and whether the feature the user wanted passed a small test. Use sample data where possible. Get separate permission before testing with private data, changing real records, or making a charge. Say when a result came from the user or when a check is still pending. If the feature failed, name the failing step and the next practical fix or undo action. Give one example the user can try when it's ready.

If the user wants to report a problem to the creator, draft a short message with the version, the relevant app or device, what they expected, and the redacted error. Leave sending it to the user.
