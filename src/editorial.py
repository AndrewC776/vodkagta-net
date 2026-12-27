from html import escape

DATE = "2026-12-27"
SOURCES = {
 "rockstar": ("Rockstar Games · official release and platforms", "https://www.rockstargames.com/VI/out-now"),
 "support": ("Rockstar Support · platforms, editions and versions", "https://support.rockstargames.com/articles/4QfG4FmZCf5W1gS8jy4UVT/grand-theft-auto-vi-platform-editions-and-versions"),
 "dmca": ("GitHub · public Take-Two notice (Dec 22, 2026)", "https://github.com/github/dmca/blob/master/2026/12/2026-12-22-take-two.md"),
 "report": ("KeenGamer · published report, Dec 24, 2026", "https://www.keengamer.com/articles/news/gta-6-pc-port-vodka-is-discontinued-two-days-after-take-twos-takedown/"),
 "report2": ("Beebom · published report, Dec 24, 2026", "https://beebom.com/gta-6-unofficial-vodka-pc-port-taken-down/amp/"),
 "huntress": ("Huntress · security research on fake GTA VI downloads", "https://www.huntress.com/blog/gta-vi-malware"),
 "hash": ("Microsoft Learn · file hash documentation", "https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-filehash"),
 "windows": ("Microsoft Support · scan a file with Windows Security", "https://support.microsoft.com/en-gb/windows/experience/scan-an-item-with-windows-security"),
}

def src(k):
 label,url=SOURCES[k]
 return f'<a class="source" href="{escape(url,quote=True)}">{escape(label)} ↗</a>'

def p(t): return '<p>'+t+'</p>'
def h(t): return '<h2>'+t+'</h2>'
def table(headers, rows):
 return '<div class="table-wrap"><table><thead><tr>'+''.join('<th scope="col">'+x+'</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+x+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>'
def faq(rows):
 return '<section class="faq"><h2>Frequently asked questions</h2>'+''.join('<details><summary>'+q+'</summary><p>'+a+'</p></details>' for q,a in rows)+'</section>'

HOME = h("What was VODKA?")+p("VODKA was an unofficial compatibility project associated with bringing an Xbox console build of Grand Theft Auto VI to Windows. It was not a PC edition released by Rockstar. This site documents public reporting about the project and offers independent safety information; it does not distribute or help operate the port.")+src("dmca")+h("What has changed?")+table(["Date","Event","Evidence"],[
 ["Nov 19, 2026","Rockstar announced the console release of GTA VI.","<a href='https://www.rockstargames.com/VI/out-now'>Official release</a>"],
 ["Dec 22, 2026","GitHub processed a Take-Two notice involving the VODKA repository network (2,441 repositories).","<a href='https://github.com/github/dmca/blob/master/2026/12/2026-12-22-take-two.md'>Public notice</a>"],
 ["Dec 23, 2026","Version 0.9.2 was reportedly released on this date; Beebom reported this on December 24.","<a href='https://beebom.com/gta-6-unofficial-vodka-pc-port-taken-down/amp/'>Secondary report Dec 24</a>"],
 ["Dec 24, 2026","News outlets reported that the developer announced an end to development, maintenance and distribution.","<a href='https://beebom.com/gta-6-unofficial-vodka-pc-port-taken-down/amp/'>Secondary report Dec 24</a>"],
 ["Dec 27, 2026","No authorized PC release or independently verified current VODKA distribution source was established in our source check.","Verification boundary"]
])+h("Official GTA VI platforms")+p("Rockstar's release page identifies PlayStation 5 and Xbox Series X|S. We have not found an official Windows edition, announced PC date, or official PC requirements in the sources reviewed. Check Rockstar for updates instead of treating third-party version numbers as game releases.")+src("rockstar")+h("Independent reference pages")+p("Separate the questions before reading a result: project history, graphics settings claims, mods, launcher status, version history, and file-source safety.")+faq([
 ("Is VodkaGTA.net the VODKA developer's website?","No. It is an independent guide and status reference. It is not affiliated with Rockstar Games, Take-Two, or SKUZA."),
 ("Can I play GTA VI in a browser here?","No. There is no playable GTA VI, download, installer, game file or mirror on this website."),
 ("Where can I confirm the official platforms?","Use Rockstar's published release page and customer support. A reported community port does not expand the official platform list.")
])
MODS = h("What does the search term VODKA mods mean?")+p("Search results use the term for community-made modifications discussed around an unofficial Windows compatibility project. A mod label does not establish its origin, authorization, safety, or whether it works with a particular version. No mod packages were tested by this site.")+h("Compatibility evidence matrix")+table(["Claim","Our status","Why"],[
 ["Working on VODKA 0.9.2","Not verified","No primary release artifacts or independent reproducible test records were established."],
 ["Partial compatibility","Not verified","A video or a report without version, test conditions and provenance cannot be generalized."],
 ["Broken or unsafe","Case-specific / unverified","A failure does not establish a specific cause; security warnings should not be bypassed."],
 ["Official GTA VI PC mods","Not established","Rockstar's current public release page lists console platforms, not a PC mod ecosystem."]
])+h("How to read mod-related claims safely")+p("Treat displayed version numbers, descriptions and screenshots as unverified assertions until the responsible publisher has authorized the distribution. Do not install packages that ask for exclusions, administrator access or additional unknown files. Never use an altered filename or a scan report as proof of origin.")+src("huntress")+h("Related evidence")+p("For the project's reported end and version claims, see the release history. For why the repository was removed, consult the public GitHub notice. This page intentionally contains no mod installation directions, files, names of mirrors or workaround.")+src("dmca")+faq([
 ("Are there confirmed working VODKA mods here?","No. We have not authenticated or tested any VODKA mod."),
 ("Does a compatibility table guarantee safety?","No. Software provenance, authorization and security are separate questions."),
 ("Can I download a mod from this site?","No. This is a non-distribution information site.")
])
SETTINGS = h("Is there a verified best settings preset?")+p("No. We have not independently reproduced a VODKA benchmark or established a current official distribution source. Settings claims tied to a community build should not be presented as guaranteed performance on your PC. The official platform list is published by Rockstar, not inferred from PC videos.")+src("rockstar")+h("Reading performance claims")+table(["What a test should document","Why it matters"],[
 ["Exact software version and date","Different builds are not interchangeable, and no verified current release is available here."],
 ["CPU, GPU, memory and driver version","A graphics card name alone cannot establish performance."],
 ["Resolution, graphics mode and scene","A result from a different workload does not predict yours."],
 ["Native frame rate vs generated display frames","Metrics with different definitions cannot be substituted for each other."],
 ["Frame time and stability, not just average FPS","Averages alone hide interruptions and crashes."]
])+h("Why there is no hardware recommendation here")+p("There are no official Windows specifications for GTA VI established by our review; media reports about an unofficial project cannot be converted into minimum requirements or a recommended GPU. No Windows setting, driver change or game-launch workaround is offered for the unauthorized software.")+h("Controllers and Windows security")+p("Claims about controller support and the reported 0.9.2 changes belong in the dated version page. If you encounter an unexpected security prompt, close the program rather than adjusting protection settings to make it start. Microsoft's Windows Security guidance provides a legitimate way to assess suspect files.")+src("windows")+faq([
 ("What settings should I use for 60 FPS?","We cannot verify a supported preset or frame rate for this unofficial build."),
 ("Is an RTX or AMD GPU enough?","No verified minimum or recommended Windows configuration is provided here."),
 ("Can I fix an antivirus block by changing settings?","Do not disable protection to make an unknown program run.")
])
LAUNCHER = h("Launcher status and identity")+p("VODKA refers to an unofficial project discussed in a public Take-Two notice. GitHub processed the notice against its repository network. News reports dated December 24 describe the developer stopping distribution. We have not established an authorized current launcher download.")+src("dmca")+src("report")+h("If a launcher or update prompt appears")+table(["What you see","Safe response"],[
 ["An unsolicited installer or update","Do not open or execute it. Confirm the product's official supported platforms with Rockstar."],
 ["A request to disable security or add exclusions","Decline. Such prompts do not establish a trustworthy source."],
 ["A version label, progress bar or working screenshot","Treat it as a claim, not release authentication."],
 ["Unexpected crashes after a suspect download","Close the application and check Windows Security. Use an official support path for legitimate software."],
 ["A third-party site claiming to be official","Do not rely on branding or a mirror. Review the public project status and source-evidence limits."]
])+h("Troubleshooting boundaries")+p("We do not supply installation, configuration, compatibility patches, game execution, or optimization instructions for this unofficial port. The relevant problem today is whether a program is authentic and authorized, not how to make an unknown binary run.")+src("huntress")+h("Supported GTA VI platforms")+p("Rockstar's official launch materials are the reference for legitimate platform support. Go to Rockstar Support for questions about the actual game, editions and devices.")+src("support")
DOWNLOAD = h("Verified download status")+p("This page has no VODKA download. The original repository network was the subject of a December 22 notice processed by GitHub. Reports of discontinuation followed on December 24. We have not authenticated a current original distribution channel or an official SHA-256 value. A mirror, fork or file labeled with the final version is not proof of authorization.")+src("dmca")+src("report")+h("Why fake downloads are a real risk")+p("Security researchers at Huntress documented malware campaigns exploiting interest in a GTA VI PC release. A download page's branding, filename, popularity or claimed publisher does not determine what the executable contains. Avoid unofficial game downloads and do not disable protection.")+src("huntress")+h("Local SHA-256 reference tool")+p("This general-purpose checker computes a digest for a file already on your device. Nothing is uploaded or executed. A digest is useful only when compared with a reference independently published by a trusted, authorized publisher. A matching digest alone does not prove software safety.")+'''
<section class="utility" aria-labelledby="hash-heading">
  <h3 id="hash-heading">Calculate a SHA-256 digest</h3>
  <label for="hash-file">Choose a local file (maximum 64 MiB)</label>
  <input id="hash-file" type="file">
  <label for="expected-hash">Trusted reference digest (optional)</label>
  <input id="expected-hash" type="text" spellcheck="false" autocomplete="off" placeholder="64 hexadecimal characters">
  <div class="actions"><button id="hash-run" type="button">Calculate SHA-256</button><button id="hash-clear" type="button" class="secondary">Clear</button></div>
  <output id="hash-output" aria-live="polite">Waiting for a local file.</output>
  <p class="fine">No VODKA-specific digest is provided. Never execute a file based on the result.</p>
</section>'''+src("hash")+h("Already downloaded something suspicious?")+p("Do not run it. Microsoft's official Windows Security guidance explains how to scan an item; a scan is not a guarantee. If you suspect an infection, use trusted security support from a clean device.")+src("windows")+faq([
 ("Where is the official VODKA download?","We have not verified a current original distribution source, so this site provides no link."),
 ("Does a hash match mean a file is safe?","No. It indicates equality with the reference digest, not the trustworthiness or authorization of the publisher."),
 ("Are files uploaded by this checker?","No. It uses the browser's local cryptographic API. Files remain on the device.")
])
VERSIONS=h("Version 0.9.2: evidence, not a release page")+p("Two December 24 news reports described VODKA 0.9.2 as a release reported on December 23 and described the developer stopping distribution on December 24. Those reports are secondary sources. We did not obtain or authenticate the build, its checksum, source repository, or complete changelog.")+src("report")+src("report2")+h("Chronology")+table(["Date","Reported change","Confidence"],[
 ["Nov 19","Rockstar released GTA VI on PS5 and Xbox Series X|S.","Official platform announcement"],
 ["Dec 22","Take-Two's notice was processed by GitHub for the 2,441-repository network.","Primary public notice"],
 ["Dec 23","0.9.2 and changes concerning mod profiles and controller support were reported.","Secondary reporting; not tested"],
 ["Dec 24","The original developer was reported to end support and distribution; no successor established here.","Secondary reporting"],
 ["Dec 27","No authenticated active distribution, official digest, or confirmed newer release in our review.","Unknown; not proof of absence"]
])+h("What this page does not claim")+p("A project version is not a Rockstar console title update. We do not list downloads, build IDs as verification, installation steps, or performance figures. Historical claims stay separate from current availability; a later claim requires new primary evidence before we update this timeline.")+src("dmca")+faq([
 ("Is 0.9.2 an official Rockstar release?","No. It is a reported version of an independent project."),
 ("Can a new version number establish continuation?","No. A label or community fork cannot establish original developer identity or authorized distribution."),
 ("Where can I find the official checksum?","We did not establish an authenticated digest. Do not treat third-party hashes as official.")
])
GITHUB = h("What GitHub actually said")+p("GitHub's December 22, 2026 public notice records processing a Take-Two complaint concerning the VODKA repository. Because the reported network exceeded one hundred repositories and the submitter claimed the forks were infringing, GitHub processed the notice against 2,441 repositories including the parent. The complaint alleges that the project facilitates unauthorized use of console builds.")+src("dmca")+h("Takedown is not the same as a court ruling")+p("The public record establishes that a notice was processed and describes the rights holder's allegations. It is not evidence that every independent project has been judicially adjudicated. We do not draw a legal conclusion about an individual user or facilitate continued access.")+h("What is and is not verified")+table(["Question","Answer"],[
 ["Was there a public takedown?","Yes; the GitHub notice is the primary record."],
 ["Is it safe to download a fork or a mirror?","We have not authenticated one and offer no links."],
 ["Did the developer announce a successor?","No verified successor was established in our review."],
 ["Is a repo title or star count proof of origin?","No. A copied name is not a verified publisher identity."]
])+h("Evaluate a source without running software")+p("Start with the official rights holder or authorized publisher. Distinguish a public complaint, a media report and a release announcement. Do not follow relocated repository links or execute binaries based on a claim of official status. If a legitimate publisher provides a reference digest, a local hash can compare its bytes, but cannot establish author identity or permission.")+src("hash")+src("huntress")
PAGES = [
 {"slug":"","nav":"Overview","h1":"GTA 6 PC VODKA: project status & safety","title":"GTA 6 PC VODKA: Project Status & Safety | VodkaGTA","desc":"Independent GTA VI PC and VODKA status reference: official platforms, public takedown, reported shutdown and safe source guidance.","category":"Reference / overview","intro":"The unofficial VODKA project was subject to a public takedown. Understand what is verified, what is reported, and what remains unknown.","body":HOME,"related":["mods","settings","launcher","download","versions","github"],"sources":["rockstar","dmca","report2"]},
 {"slug":"mods","nav":"Mods","h1":"GTA 6 VODKA Mods: compatibility claims","title":"GTA 6 VODKA Mods: Compatibility & Source Safety | VodkaGTA","desc":"Read the evidence limits behind GTA 6 VODKA mod compatibility claims. No mod files, downloads or installation instructions.","category":"Reference / compatibility","intro":"A mod name and version label do not prove compatibility or safety. See how we distinguish claims from evidence.","body":MODS,"related":["versions","download","github"],"sources":["dmca","report","huntress"]},
 {"slug":"settings","nav":"Settings","h1":"GTA VI VODKA settings: evidence & hardware claims","title":"GTA VI VODKA Settings: Performance Claims & Limits | VodkaGTA","desc":"Understand performance, graphics and controller claims around VODKA. No verified PC specifications or recommended unofficial settings.","category":"Reference / performance","intro":"Independent benchmarks and official Windows requirements were not established in our review. Here's how to read performance claims critically.","body":SETTINGS,"related":["launcher","versions","download"],"sources":["rockstar","report","windows"]},
 {"slug":"launcher","nav":"Launcher","h1":"VODKA GTA 6 launcher: status & source safety","title":"VODKA GTA 6 Launcher: Status & Source Safety | VodkaGTA","desc":"Verify the status of the unofficial GTA VI VODKA launcher, understand fake updates and use official platform sources.","category":"Reference / launcher","intro":"The original launcher has been reported discontinued. We cannot verify an authorized current distribution source.","body":LAUNCHER,"related":["download","github","settings"],"sources":["dmca","report","huntress","support"]},
 {"slug":"download","nav":"Download status","h1":"VODKA GTA 6 download: source status & SHA-256","title":"VODKA GTA 6 Download: Source Status & SHA-256 | VodkaGTA","desc":"No VODKA download is provided. Read verified source status, fake-download safety guidance and calculate a local SHA-256 digest.","category":"Safety / source verification","intro":"No verified authorized current VODKA download. This page is an independent source-status and file-safety reference, not a mirror.","body":DOWNLOAD,"related":["github","versions","launcher"],"sources":["dmca","report","huntress","hash","windows"]},
 {"slug":"versions","nav":"Versions","h1":"VODKA GTA 6 0.9.2: reported release history","title":"VODKA GTA 6 0.9.2: Reported Release History | VodkaGTA","desc":"A dated, sourced timeline of the reported VODKA 0.9.2 release, the GitHub takedown and discontinuation; no files or unverified checksums.","category":"Reference / timeline","intro":"Version 0.9.2 was reported in December 2026. We distinguish primary evidence and secondary reports from unverified release artifacts.","body":VERSIONS,"related":["download","github","mods"],"sources":["rockstar","dmca","report","report2"]},
 {"slug":"github","nav":"GitHub","h1":"VODKA GTA GitHub: what happened to the repository?","title":"VODKA GTA GitHub: Takedown & Source Verification | VodkaGTA","desc":"Read the documented December 22 GitHub takedown, its scope and the difference between official notices, mirrors and unverified claims.","category":"Reference / sources","intro":"A public GitHub notice documents the takedown. A copied repository name is not evidence of an authorized replacement.","body":GITHUB,"related":["download","versions","launcher"],"sources":["dmca","report","hash","huntress"]}
]
