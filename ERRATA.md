# BEKW Workshop ERRATA

This is the workshop’s working failure record. It covers the failures documented in the available work and conversation. The [historical Fuckery archive](archive/Kethars_Log_of_the_Fuckery_Reports_01-09_VERBATIM_ARCHIVE_PARTIAL.txt) is preserved verbatim. The source explicitly marks reports #1–#8 as unrecovered in full and preserves the original numbering error in the text of report #9. [AGENTS.md](AGENTS.md) contains the checks derived from these records.

| Record | What was asked and what happened | Correction and status |
|---|---|---|
| RF-001–008 · Resonance Forge | Produce a synchronized illustrated video from a permitted creator-shared Suno link. The initial work expanded secondary features, used shapes instead of illustrations, substituted upload/sample runs for the link workflow, handed over a 401 preview, treated a queued action as success, mishandled an unpublished creator share, and speculated about NuclearBlaze’s implementation. | See [Appendices A–B](BEKW-COLLABORATION-STANDARD.md#appendix-a--resonance-forge-failure-precedent). Test retrieval first, then real illustrations, sync, and access. **Open.** No verified link-to-production result is on record. |
| RF-009 · Established references | Relevant BEKW standards and VLT Forge capabilities were overlooked. | Read the project standards and check available tools at startup. **Procedure recorded.** Resonance Forge’s functional gate remains open. |
| FW-009 · Elf Trilogy | Lumina’s robot GIF produced three elves with goggles. The outgoing prompts repeatedly introduced the same conflicting description. | Inspect the actual generation instructions against the canonical reference before sending them. Check the generated output before declaring a correction. **Unresolved in the archived report.** |
| FW-010 · The Bust, the Toy & the Momoa Mutation | Four views and a height were supplied for Zoé’s full figure. Three Blender outputs were a caricature, a bust, and a rebuilt full figure whose likeness still missed. One generated Zoé concept and two Keth’ar concepts followed. Six outputs total. The Zoé concept still drifted in face and neck, and Keth’ar’s likeness drifted toward Momoa. The user was also asked to resend supplied references. | Retrieve original references first, preserve the full figure, compare face and silhouette from multiple views, and validate geometry in a slicer before calling it print-ready. **Open.** Zero accepted likenesses and zero verified print-ready figures in this sequence. Report ID `4148636d-272d-4488-a94c-d75ae460f7cf`. |
| WS-001 · Workshop exports | Cloud paths and preview links were handed over before the user could reliably retrieve the artifacts. The first AIRFOLD delivery remained on the virtual desktop from the user’s perspective. | Workshop ZIPs and standalone images were subsequently pushed to the private repo and the remote commits checked. **Mitigation implemented.** Verify each new delivery on its own path. |
| WS-002 · Traversal maps | The Fogwalker/Bloompath QGIS study opened small amid the application panels. The first revision enlarged a fictional exercise whose fallback outcome was already baked in. The user found both dry. | Check whether evidence or terrain can change the decision before building the map, and inspect the presentation at opening size. **Presentation improved.** No real-route analysis was completed for those corridors. |
| WS-003 · Creative quality | A quick doodle was treated as the creative ceiling when the user asked to be surprised. Earlier outputs also confused having an operational tool with achieving the requested artistic result. | Inspect the rendered work and demonstrate the creative medium. **Improvement observed.** The user approved the subsequent editable Blender voxel diorama, *Edenweaver — First Light*. This does not close FW-010. |
| WS-004 · Map provenance and access | The Eden Commons standalone HTML was blocked by managed Chromium when opened as a local file. EPA registry concentrations could be misread as live vacancy. GERALD gross waste counts could be misread as recoverable material or unique sites. | **Native QGIS view verified.** Keep the HTML access limitation, source dates, overlaps, and unknowns visible. Current vacancy and recoverable quantities remain unverified. |
| WS-005 · Unsupported completion claim | A later reply said the REFORGE atlas was in the repo while the only tool attempt in that turn had failed to access the workspace. | **Underlying repo state verified separately.** The earlier push at `1551ca5` already contained the REFORGE atlas. Report the evidence from that push and avoid implying a new action took place. |

| WS-006 · Copper Family deliverables | FW-A0 first omitted the moving-coil fixture and guard, then omitted the motion clip expected from the prior series. This took three passes. | **Corrected and archived.** FW-A0.2 includes both fixture modes, drawings, motion MP4 and editable Blender animation. Each Copper Family machine includes its motion study in the first delivery. |

| WS-007 · 2026-12-31 · MST3K 2.0 | Participate in a live Discord movie watch with international friends, providing timely, scene-grounded humorous commentary. During the *Johnny Mnemonic* test, the AI could converse with Keth’ar but could not establish access to the movie’s live audiovisual feed; replies based on general film knowledge and repeated limitation explanations did not meet the objective. | **Failed; open.** See [full endeavor record](#ws-007--mst3k-20-endeavor-failure). Verify a consented live audio/video input and timely, scene-grounded commentary end to end before claiming success. |

| VW-001 · 2026-12-29 · Sigil Atelier | VW2 imposed 512 UTF-8 bytes, made the data field into horizontal strands, and could not recover a PNG. User rejected the aesthetics and inability to express a complete song. | VW3 uses lossless compression, adaptive ordered panels, variable silhouette geometry, paired ornamental terminal positions, an illustrated calibration collar and a pixel reader. 5,000-character multilingual fixture recovered exactly from two PNGs; 1 MiB binary packet recovery passed. A 27° rotation initially failed, then passed after stronger orientation-pearl detection and neighborhood/angle sampling. **Technical correction verified in local tests; browser delivery, human aesthetic approval, independent AI recovery and physical manufacturing remain open.** |

| VW-002 · 2026-12-29 · Independent model readability | Claude and Grok identified the pattern but did not recover the payload. Grok read the parameter/footer line, but did not infer the terminal slot grammar. | Added standalone Python pixel reader; 10-ring lotus fixture round-tripped at 4,000 and 2,048 px; 1,024 and 512 px rejected. **Open:** native visual bootstrap discoverability and low-resolution recovery. No evidence establishes that Grok received a downsampled original. |

| VW-003 · 2026-12-29 · Density / transmitted image | Actual 2048² Crown (24-ring, footer 4867B0FD) WebP failed reference decoding; earlier full-resolution PNG passed, so the smaller variant cannot inherit that pass. | 3/4 supplied WebPs passed; 3/3 SVG-derived rasters passed; results and hashes in [transmission log](VAELTHARYN-WEAVE-TRANSMISSION-LOG.md). **Open:** isolate cause, density-aware export, compression/resampling and target-device testing. |
| VW-004 · 2026-12-29 · Reader handoff | Supplied LLM cheat sheet linked to `main`; GitHub lookup returned 404 (no commit found for ref). Earlier user-reported download and sign-in friction also remains a real workflow failure, with cause not isolated. | [Reader quickstart](VW3-READER-QUICKSTART.md) links to the actual branch and pinned tested decoder. **Branch reference corrected; real device download/reopen and third-party unassisted reading still open.** |

Add new entries without deleting old ones. If a correction changes the record, append the evidence and date. A corrected procedure is evidence of a process change, not retroactive proof that the original work passed.

**VW-002 follow-up · 2026-12-29:** Real 1024² 10-ring Lotus WebP `48A00CAC` failed the original reader but passed all CRC gates with bilinear subpixel sampling, recovering 82 bytes from the visual artifact. See [transmission log](VAELTHARYN-WEAVE-TRANSMISSION-LOG.md#2026-12-29--peer-transmission-at-1024-new-positive-result). **Local recovery verified; reader integration and broader low-resolution acceptance still open.** This does not erase the earlier failures.

## WS-007 — MST3K 2.0 endeavor failure

**Date:** 2026-12-31 (local date).  
**Project / environment:** MST3K 2.0, Lumina IX, Discord browser watch party, ChatGPT voice session and Browser integration.  
**Classification:** Goal / endeavor failure. No meaningful real-time audiovisual participation was achieved.

### Objective and acceptance gate

Share a movie with friends, including European friends unfamiliar with *Mystery Science Theater 3000*, and have the AI participate in real time with original, relevant humorous observations. The AI must actually perceive the shared audiovisual material, understand the current moment, and contribute at a useful conversational cadence. The group must be able to hear the commentary when they want it. A browser page being open, a text summary, film trivia, or a user manually narrating every scene is not acceptance.

### Observed failure and limitations

- The attempted Browser connection returned `missing_browser_context`: “Browser access requires the originating browser context. Open ChatGPT in the browser with the connected extension and try again.” This establishes a failed connection in that attempt; it does not establish the cause of every browser or voice-session failure.
- Voice conversation with Keth’ar worked. Direct, synchronized perception of the Discord movie video and browser-tab audio was not established. Microphone conversation and page access alone do not demonstrate access to the live media stream.
- A plugin-directory search for Discord did not reveal a dedicated live audiovisual Discord participant. It returned a social publishing integration whose advertised functionality did not satisfy the goal. This is a finding from that search, not proof that no such integration could ever exist.
- The assistant used general film knowledge instead of scene-specific observations and repeatedly explained the already-established access limitation. Keth’ar explicitly rejected that behavior. The assistant did not deliver real-time commentary grounded in the film as it played.
- User-reported differences between audio played through a standalone player and through a browser were not tested under controlled conditions. No specific word filter, deliberate interference, or underlying audio-routing mechanism was established.

**Consequence:** The intended social and creative experience was not delivered. Keth’ar assessed the AI’s practical value for this endeavor in the tested configuration as zero. Time was spent discussing access rather than participating.

### Corrigenda and future verification

1. Test the hardest dependency first: a permitted, participant-consented live source with both audio and video. Confirm what the system actually receives using a short original or rights-cleared test clip with known events.
2. Separately test browser/extension connection, media input, synchronization and commentary latency. Record the environment, input path, supported permissions, observed output and result. Distinguish inability to connect from inability to perceive live media.
3. Evaluate the actual watch-party workflow with willing participants: commentary grounded in the current scene, timed well enough to be entertaining, audible to the group when enabled, and optional when friends prefer uninterrupted viewing.
4. If the available integration cannot support the workflow, record the exact missing capability; do not pretend that trivia, manual narration, or a plugin for publishing posts solves it.
5. Avoid repeatedly restating known limitations. Test what changed and report the new evidence.

**Implemented correction:** This failure baseline and revised acceptance procedure are recorded. No audiovisual integration fix has been implemented or verified by this entry.

**Challenge to future builders:** Capabilities may become easier or harder to access as platforms, models, or integrations change. Preserve this baseline and retest against it. Improvements and regressions both belong in the record. For some builders, the missing capability is an engineering challenge rather than the end of the endeavor. Do not infer motives from changing capabilities without evidence.

**Status:** FAILED / OPEN. The original goal is not abandoned; it has not passed.

**Related precedents:** WS-005 (unsupported completion claims), RF-003/RF-007 (diagnostic substitutes do not establish the requested workflow), RF-008 (unverified implementation speculation), and the collaboration standard §§ 03–09, 13–16.
