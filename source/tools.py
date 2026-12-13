"""tools.py - THE LIST OF TOOLS (text, options, FAQ). To add a tool: see README.md and the block at the bottom of this file."""
PRIV="Your files are processed inside your browser and are never uploaded to our servers."
DROPI="Choose images or drop them here"
SV=lambda p,z=24:f'<svg viewBox="0 0 24 24" width="{z}" height="{z}" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
UP=SV('<path d="M12 16V4m0 0-4 4m4-4 4 4M4 20h16"/>',34)
ICONS={"compress-image":SV('<path d="M4 9h5V4M20 15h-5v5M9 9 3 3M15 15l6 6"/>'),"convert-image":SV('<path d="M4 8h14l-3-3M20 16H6l3 3"/>'),"image-to-pdf":SV('<path d="M6 3h8l4 4v14H6zM14 3v4h4M9 13h6M9 17h6"/>'),"enhance-image":SV('<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8zM19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z"/>'),"merge-pdf":SV('<path d="M4 4h8v8H4zM12 12h8v8h-8z"/>')}
def opt_c(t):return f'<div class="opts"><label>Output<select id="fmt"><option value="image/jpeg">JPEG</option><option value="image/webp">WebP</option><option value="image/png">PNG (lossless)</option></select></label><label>Quality<span><input type="range" id="q" min="10" max="95" value="75" data-unit="%"> <output id="qo">75%</output></span></label><label>Target size (KB)<input type="number" id="tk" min="5" placeholder="optional" value="{t}"></label><label>Max width (px)<input type="number" id="mw" min="100" placeholder="optional"></label></div><div class="chips" aria-label="Target size presets"><button data-kb="20">20 KB</button><button data-kb="50">50 KB</button><button data-kb="100">100 KB</button><button data-kb="200">200 KB</button></div>'
OPT_V='<div class="opts"><label>Convert to<select id="fmt"><option value="image/png">PNG</option><option value="image/jpeg">JPG</option><option value="image/webp">WebP</option><option value="image/bmp">BMP</option><option value="image/x-icon">ICO (favicon)</option></select></label></div>'
OPT_P='<div class="opts"><label>Page size<select id="pg"><option value="fit">Same as image</option><option value="a4">A4 with margin</option></select></label></div>'
def sl(i,l,mn,mx,v):return f'<label>{l}<span><input type="range" id="{i}" min="{mn}" max="{mx}" value="{v}"> <output>{v}</output></span></label>'
OPT_E='<div class="opts">'+sl("eb","Brightness",-50,50,0)+sl("ec","Contrast",-50,50,0)+sl("es","Color",-50,50,0)+sl("ep","Sharpness",0,100,0)+'<label>Size<select id="eu"><option value="1">Original</option><option value="2">2× larger</option></select></label><label>Output<select id="fmt"><option value="image/png">PNG</option><option value="image/jpeg">JPG</option><option value="image/webp">WebP</option></select></label></div><div class="chips"><button id="auto" type="button">Auto improve</button><button id="rst" type="button">Reset</button></div>'
GEN=[("Is it really free?","Yes. There is no signup, watermark or daily limit."),("Are my files safe?",PRIV+" You can even use the tool offline once the page has loaded."),("What is the maximum file size?","Each file can be up to 25 MB. Very large photos may take a few seconds on older phones.")]
TOOLS=[
dict(s="compress-image",n="Compress Image",t="Compress Image to Any KB Size – Free | Srk Soft Tools",h="Compress an image to the exact size you need",d="Reduce JPG, PNG or WebP photos to 20 KB, 50 KB, 100 KB or any target size. Free, no signup, files never leave your device.",one="Shrink photos to fit form and upload limits.",o=opt_c(""),btn="Compress",acc="image/*",hint="JPG, PNG, WebP · up to 25 MB each",
 intro="Many job, admission and ID portals reject photos above a set size. Enter a target in KB and the tool finds the highest quality that still fits, shrinking the dimensions only if it has to.",
 steps=["Add one or more images.","Type a target size in KB, or pick a preset. Leave it empty to use the quality slider instead.","Press Compress and download each result."],
 faq=[("Why is my PNG now a JPEG?","PNG files are lossless, so they cannot be shrunk by quality alone. JPEG or WebP output gives far smaller files. Transparent areas become white in JPEG."),("The target was not reached. Why?","Tiny targets on large photos can only be met by reducing the dimensions a lot. Try a larger target or set a smaller max width first.")]+GEN[:2],rel=["convert-image","image-to-pdf"]),
dict(s="convert-image",n="Convert Image",t="Convert Image to PNG, JPG or WebP – Free Online",h="Convert images to PNG, JPG or WebP",d="Change image format in your browser: JPG to PNG, PNG to JPG, WebP to JPG and more. Free, private, no upload.",one="Switch between PNG, JPG and WebP.",o=OPT_V,btn="Convert",acc="image/*,.heic,.heif",hint="JPG, PNG, WebP, GIF, BMP, ICO, SVG, AVIF, HEIC · up to 25 MB each",
 intro="Pick a file, choose the format you need and download the converted copy. Conversion happens on your device, so nothing is sent anywhere.",
 steps=["Add one or more images.","Choose PNG, JPG or WebP.","Press Convert and download the results."],
 faq=[("Which format should I choose?","Use PNG for graphics and transparency, JPG for photos with the smallest size, and WebP for modern websites."),("Does converting reduce quality?","Converting to PNG is lossless. JPG and WebP use high quality (92%), so differences are very hard to see.")]+GEN[1:],rel=["compress-image","image-to-pdf"]),
dict(s="image-to-pdf",n="Image to PDF",t="Image to PDF Converter – JPG, PNG to PDF Free",h="Turn photos into one PDF",d="Combine JPG, PNG or WebP images into a single PDF in the order you choose. Free, private, runs in your browser.",one="Combine photos or scans into one PDF.",o=OPT_P,btn="Create PDF",acc="image/*",hint="JPG, PNG, WebP · each image becomes one page",
 intro="Add your photos or scanned pages, put them in order and get a single PDF. Each image becomes one page.",
 steps=["Add images, then use the arrows to set the page order.","Choose a page size: same as the image, or A4 with a margin.","Press Create PDF and download the file."],
 faq=[("Can I add many images?","Yes. The practical limit is your device memory. For a very large batch, create several PDFs and merge them."),("Will the PDF be big?","Images are embedded as high-quality JPEG. Compress the images first if you need a smaller PDF.")]+GEN[1:2],rel=["merge-pdf","compress-image"]),
dict(s="merge-pdf",n="Merge PDF",t="Merge PDF Files – Combine PDFs Free Online",h="Merge PDF files into one",d="Join several PDF files into a single document in any order. Free, no signup, files stay on your device.",one="Join several PDFs into one document.",o="",btn="Merge PDFs",acc="application/pdf,.pdf",hint="PDF files · up to 25 MB each",
 intro="Add two or more PDFs, arrange them with the arrows and download one combined file.",
 steps=["Add at least two PDF files.","Use the arrows to set the order.","Press Merge PDFs and download the result."],
 faq=[("Does it work with password-protected PDFs?","No. Remove the password in the app that created the file, then merge."),("Is the original quality kept?","Yes. Pages are copied as they are, without re-compressing."),GEN[1]],rel=["image-to-pdf","compress-image"])]
for k in (20,50,100):
    TOOLS.append(dict(s=f"compress-image-to-{k}kb",n=f"Compress to {k} KB",t=f"Compress Image to {k} KB – Free Online | Srk Soft Tools",h=f"Compress an image to {k} KB",d=f"Reduce a JPG, PNG or WebP photo to {k} KB or less in seconds. Free, private, no upload.",one=f"Photo upload limit of {k} KB? Start here.",o=opt_c(k),btn="Compress",acc="image/*",hint="JPG, PNG, WebP · up to 25 MB each",
     intro=f"Forms for jobs, admissions and ID cards often ask for a photo of {k} KB or less. The target is already set to {k} KB: add your photo and download the result.",steps=["Add your photo.",f"Keep the target at {k} KB, or change it.","Press Compress and download."],
     faq=[("What if the photo is still too large?","Set a smaller max width, for example 600 px, then compress again."),GEN[1],GEN[0]],rel=["compress-image","convert-image"],hide=True,tgt=k))
TOOLS.insert(2,dict(s="enhance-image",n="Enhance Image",t="Enhance Image Online – Sharpen and Brighten Photos",h="Sharpen and brighten your photos",d="Adjust brightness, contrast, color and sharpness, or enlarge a photo 2×. Free, private, runs in your browser.",one="Sharpen, brighten and enlarge photos.",o=OPT_E,btn="Enhance",acc="image/*",hint="JPG, PNG, WebP · up to 25 MB each",
 intro="Fix dull, dark or soft photos with simple controls. Try Auto improve first, then fine-tune. This tool adjusts and sharpens the detail already in your photo; it cannot invent detail that was never captured.",
 steps=["Add one or more photos.","Press Auto improve, or move the sliders for brightness, contrast, color and sharpness.","Choose the size and output format, press Enhance and download."],
 faq=[("Does it use AI?","No. It uses standard image adjustments and sharpening that run in your browser, so results are predictable and your photos stay private."),("What does 2× larger do?","It doubles the width and height with smooth scaling, then sharpens. Fine detail will not increase, but the photo prints and displays larger."),("Why did my large photo fail?","Enhancing very large images needs a lot of memory. Use Original size or a smaller photo.")]+GEN[1:2],rel=["compress-image","convert-image"]))

# ======================================================================
#  MORE TOOLS.  To add your own: copy one block below, change the fields,
#  then create js/<slug>.js  (see README.md).
# ======================================================================
ICONS["resize-image"]=SV('<path d="M4 4h6M4 4v6M20 20h-6M20 20v-6M4 4l16 16"/>')
ICONS["word-counter"]=SV('<path d="M4 6h16M4 12h16M4 18h10"/>')
ICONS["password-generator"]=SV('<path d="M5 11h14v10H5zM8 11V7a4 4 0 0 1 8 0v4"/>')
ICONS["age-calculator"]=SV('<path d="M4 6h16v14H4zM4 10h16M8 3v4M16 3v4"/>')
ICONS["qr-code-generator"]=SV('<path d="M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h2v2h-2zM18 18h2v2h-2z"/>')

OPT_R='<div class="opts"><label>Width (px)<input type="number" id="rw" min="1" placeholder="e.g. 600"></label><label>Height (px)<input type="number" id="rh" min="1" placeholder="optional"></label><label>Output<select id="fmt"><option value="image/jpeg">JPG</option><option value="image/png">PNG</option><option value="image/webp">WebP</option></select></label><label><span><input type="checkbox" id="keep" checked> Keep proportions</span></label></div>'
STAT=lambda pairs:'<div class="stats">'+''.join(f'<div class="stat"><b id="{i}">0</b><span>{l}</span></div>' for i,l in pairs)+'</div>'
MSG='<p id="msg" role="status" aria-live="polite"></p>'

TOOLS += [
dict(s="resize-image",n="Resize Image",t="Resize Image Online - Change Width and Height",h="Resize an image to any width and height",
 d="Change the pixel size of JPG, PNG or WebP photos. Free, no signup, files never leave your device.",one="Set an exact width and height in pixels.",
 o=OPT_R,btn="Resize",acc="image/*",hint="JPG, PNG, WebP, up to 25 MB each",
 intro="Type a new width, a new height or both. With Keep proportions on, the picture is never stretched.",
 steps=["Add your photos.","Enter a width, a height, or both.","Press Resize and download."],
 faq=[("Will the picture be stretched?","Not while Keep proportions is ticked. Untick it to force the exact width and height."),("Does resizing reduce the file size?","Usually yes, because fewer pixels means a smaller file. For an exact size in KB use the compress tool.")],rel=["compress-image","convert-image"]),
dict(s="word-counter",kind="text",n="Word Counter",t="Word Counter - Count Words and Characters Online",h="Count words, characters and sentences",
 d="Paste your text to count words, characters, sentences, paragraphs and reading time instantly. Free and private.",one="Words, characters, sentences and reading time.",
 o='<textarea id="t" rows="9" placeholder="Type or paste your text here" aria-label="Text"></textarea>'+STAT([("sw","Words"),("sc","Characters"),("sn","Characters without spaces"),("ss","Sentences"),("sp","Paragraphs"),("sr","Minutes to read")]),
 intro="Type or paste text and the numbers update as you go. Useful for essays, applications, captions and posts with a word limit.",
 steps=["Type or paste your text into the box.","Read the counts below the box.","Edit the text and the numbers update straight away."],
 faq=[("How are words counted?","Any group of characters separated by spaces or line breaks counts as one word."),("Is my text saved?","No. Counting happens in your browser and your text is never sent anywhere.")],rel=["password-generator","age-calculator"]),
dict(s="password-generator",kind="text",n="Password Generator",t="Strong Password Generator - Free and Private",h="Create a strong random password",
 d="Generate secure random passwords with the length and characters you choose. Made in your browser, never stored or sent.",one="Strong random passwords, made in your browser.",
 o='<div class="row"><input class="pw" id="pw" readonly aria-label="Password"><button class="btn" id="gen" type="button">Generate</button><button class="btn ghost" id="cp" type="button">Copy</button></div><div class="opts"><label>Length<span><input type="range" id="len" min="8" max="64" value="16"> <output>16</output></span></label></div><div class="row"><label><input type="checkbox" id="u" checked> A-Z</label><label><input type="checkbox" id="l" checked> a-z</label><label><input type="checkbox" id="d" checked> 0-9</label><label><input type="checkbox" id="y" checked> !@#$</label></div>'+MSG,
 intro="Pick a length and the kinds of characters to use. A new password is made every time you change a setting.",
 steps=["Choose the length with the slider.","Tick the character types you want.","Press Copy and paste it into your password manager or account."],
 faq=[("Is the password stored?","No. It is created in your browser with its secure random generator and is never sent or saved."),("How long should a password be?","Use at least 14 characters with all four character types, and a different password for every account.")],rel=["qr-code-generator","word-counter"]),
dict(s="age-calculator",kind="text",n="Age Calculator",t="Age Calculator - Exact Age in Years, Months, Days",h="Calculate exact age from a date of birth",
 d="Find your exact age in years, months and days on any date, plus total days and days to your next birthday. Free.",one="Exact age in years, months and days.",
 o='<div class="opts"><label>Date of birth<input type="date" id="dob"></label><label>Age on this date<input type="date" id="on"></label></div><button class="btn" id="calc" type="button">Calculate age</button>'+MSG+'<div class="stats" id="res"></div>',
 intro="Enter a date of birth to see the exact age today, or change the second date to find the age on a past or future day, such as a job application closing date.",
 steps=["Choose the date of birth.","Keep today's date or pick another date.","Press Calculate age."],
 faq=[("Can I calculate age on a past or future date?","Yes. Change the second date, for example to the closing date of a job advertisement."),("How are months and days counted?","Complete years first, then complete months, then the remaining days.")],rel=["word-counter","password-generator"]),
dict(s="qr-code-generator",kind="text",n="QR Code Generator",t="QR Code Generator - Free, No Signup, Download PNG",h="Make a QR code for any link or text",
 d="Create a QR code for a web address or text and download it as a PNG. Free, no watermark, made in your browser.",one="QR codes for links and text, as PNG.",
 lib="https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js",
 o='<label for="qt" style="color:var(--mut);font-size:.85rem">Text or web address</label><textarea id="qt" rows="3" placeholder="https://example.com"></textarea><div class="opts"><label>Size<select id="qs"><option value="256">Small (256 px)</option><option value="512" selected>Medium (512 px)</option><option value="1024">Large (1024 px)</option></select></label></div><div id="qrbox"></div><a class="btn" id="qdl" download="qr-code.png" hidden>Download PNG</a>'+MSG,
 intro="Type a web address or any text and the QR code appears at once. Download it as a PNG for print or screens.",
 steps=["Type or paste a link or text.","Choose a size.","Press Download PNG."],
 faq=[("Is the QR code free to use?","Yes, with no watermark or expiry. The code contains your text directly, so it keeps working."),("What can I put in a QR code?","A web address, plain text or a phone number. Short text scans more easily.")],rel=["password-generator","word-counter"]),
]

# ---- settings that apply to every tool (you rarely need to touch these) ----
GROUPS=["Image tools","PDF tools","Calculators","Text and developer tools","Everyday tools"]           # headings on the home page, in order
GROUP={"compress-image":"Image tools","convert-image":"Image tools","enhance-image":"Image tools","resize-image":"Image tools",
 "image-to-pdf":"PDF tools","merge-pdf":"PDF tools","word-counter":"Everyday tools","password-generator":"Everyday tools",
 "age-calculator":"Everyday tools","qr-code-generator":"Everyday tools"}
# ======================================================================
#  v3: HEIC, passport photo, case converter + search-friendly shortcut pages.
#  Each tool = one dict.  "about" and "tips" (added below in EXTRA) are the helpful text shown under the tool.
# ======================================================================
ICONS["heic-to-jpg"]=SV('<path d="M4 8h3l2-3h6l2 3h3v11H4zM12 17a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7z"/>')
ICONS["passport-photo-maker"]=SV('<path d="M12 12a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM6 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/>')
ICONS["text-case-converter"]=SV('<path d="M4 18l4-12 4 12M5.5 14h5M15 8h5M17.5 8v10"/>')
def opt_fmt(sel): return OPT_V.replace(f'value="{sel}">',f'value="{sel}" selected>')    # convert options with one format pre-selected
OPT_PP='<div class="pv-wrap" id="pvwrap" hidden><canvas id="pv" width="413" height="531" role="img" aria-label="Preview of your photo"></canvas><p class="pv-hint">Preview. Drag the picture to move it. Use Zoom to make it bigger or smaller.</p><p class="pv-hint err" id="pvnote" role="status"></p></div><div class="opts"><label>Photo size<select id="ps"><option value="a">35 x 45 mm</option><option value="b">2 x 2 inch</option><option value="c">40 x 60 mm</option></select></label><label>Result<select id="po"><option value="one">Single photo</option><option value="sheet">Print sheet 6 x 4 inch</option></select></label><label>Background<select id="pm"><option value="keep">Keep my background</option><option value="plain">Replace a plain background</option></select></label><label>New background color<input type="color" id="pc" value="#ffffff"></label>'+sl("pz","Zoom",100,300,100)+sl("px","Move left / right",-100,100,0)+sl("py","Move up / down",-100,100,0)+sl("pt","Background match (higher removes more)",10,120,40)+'</div><div class="chips" id="sw" aria-label="Background colors"><button type="button" data-c="#ffffff"><i class="dot" style="background:#ffffff"></i>White</button><button type="button" data-c="#cfe5fa"><i class="dot" style="background:#cfe5fa"></i>Light blue</button><button type="button" data-c="#1f5fbf"><i class="dot" style="background:#1f5fbf"></i>Blue</button><button type="button" data-c="#1f8f5f"><i class="dot" style="background:#1f8f5f"></i>Green</button></div>'
def shortcut(s,n,t,h,d,one,o,intro,about,faq,tips,rel,js="convert-image",btn="Convert"):
    """A landing page for one popular search (for example 'webp to jpg') that reuses an existing tool."""
    return dict(s=s,n=n,t=t,h=h,d=d,one=one,o=o,btn=btn,acc="image/*",hint="Up to 25 MB each",intro=intro,
        steps=["Add your files.","Check the options.","Press "+btn+" and download."],faq=faq,rel=rel,hide=True,js=js,about=about,tips=tips)
TOOLS += [
dict(s="heic-to-jpg",n="HEIC to JPG",t="HEIC to JPG Converter - Free, No Upload",h="Convert iPhone HEIC photos to JPG",
 d="Turn HEIC or HEIF photos from an iPhone into JPG in seconds. Free, no signup, and your photos never leave your device.",one="iPhone photos to JPG.",
 lib="https://cdn.jsdelivr.net/npm/heic2any@0.0.4/dist/heic2any.min.js",
 o='<div class="opts"><label>JPG quality<span><input type="range" id="hq" min="50" max="100" value="90" data-unit="%"> <output>90%</output></span></label></div>',
 btn="Convert to JPG",acc="image/heic,image/heif,.heic,.heif",hint="HEIC or HEIF photos, up to 25 MB each",
 intro="iPhones save photos as HEIC, which many websites and Windows programs cannot open. Add your photos and get normal JPG files back.",
 steps=["Add one or more HEIC photos.","Keep the quality at 90%, or change it.","Press Convert to JPG and download."],
 faq=[("Why can I not open HEIC on my computer?","HEIC is a newer format that some programs and websites do not support yet. JPG works almost everywhere."),("Are my photos uploaded?","No. The conversion runs in your browser and the files stay on your device.")],rel=["convert-image","compress-image"]),
dict(s="passport-photo-maker",n="Passport Photo Maker",t="Passport Photo Maker - Crop to Size and Print Sheet",h="Make a passport size photo at home",
 d="Crop a photo to 35x45 mm or 2x2 inch at 300 DPI and print several copies on one 6x4 inch sheet. Free and private.",one="Crop to size and print copies on one sheet.",
 o=OPT_PP,btn="Make photo",acc="image/*",hint="One clear front-facing photo, up to 25 MB",
 intro="Choose a photo size, drag the picture until your face sits in the middle, and watch the live preview. If your wall is plain you can also swap its color. Then save a single photo or a ready-to-print sheet.",
 steps=["Add a front-facing photo taken in good light.","Pick the size, then drag the preview or use Zoom to crop. To change the wall color, choose Replace a plain background and pick a color.","Choose Print sheet for several copies on one page, press Make photo and download."],
 faq=[("Will the photo be accepted by the passport office?","This tool only crops and arranges the picture. Check the size, background and face rules of the office you apply to."),("What quality is the result?","The picture is made at 300 DPI, a common print quality at photo shops."),("Can it change a busy background?","No. It replaces plain backgrounds, like a wall or curtain. For a cluttered scene you would need an AI background remover, which this tool does not include.")],rel=["resize-image","image-to-pdf"]),
dict(s="text-case-converter",kind="text",n="Case Converter",t="Text Case Converter - Upper, Lower, Title Case",h="Change text to UPPER, lower or Title Case",
 d="Convert text to uppercase, lowercase, title case or sentence case in one click. Free and private.",one="UPPERCASE, lowercase, Title Case and more.",
 o='<textarea id="ct" rows="7" placeholder="Type or paste your text here" aria-label="Text"></textarea><div class="row"><button class="btn ghost" data-case="up" type="button">UPPERCASE</button><button class="btn ghost" data-case="low" type="button">lowercase</button><button class="btn ghost" data-case="title" type="button">Title Case</button><button class="btn ghost" data-case="sent" type="button">Sentence case</button><button class="btn" id="cp" type="button">Copy</button></div>'+MSG,
 intro="Paste your text, press a button and copy the result. Handy for headings, forms and anything typed with the Caps Lock key on by mistake.",
 steps=["Type or paste your text.","Press the style you want.","Press Copy."],
 faq=[("What is the difference between Title Case and Sentence case?","Title Case starts every word with a capital letter. Sentence case only capitalizes the first letter of each sentence."),("Is my text stored?","No. It stays in your browser.")],rel=["word-counter","password-generator"]),
shortcut("webp-to-jpg","WebP to JPG","WebP to JPG Converter - Free, No Upload","Convert WebP images to JPG","Change WebP pictures to JPG so they open in any editor, email program or upload form. Free and private.","WebP pictures to JPG.",opt_fmt("image/jpeg"),
 "Many websites save pictures as WebP, but not every program can open them. JPG works almost everywhere, and the format is already chosen for you.",
 "<p>WebP is a modern format that makes websites load faster, but older editors, some printers and many upload forms still ask for JPG. This page converts WebP to JPG in your browser.</p>",
 [("Does converting WebP to JPG lose quality?","JPG is lossy, so a little detail can be lost. At 92% quality the difference is hard to see."),("What happens to transparency?","JPG cannot store transparency, so see-through areas become white. Use WebP to PNG to keep them.")],
 ["Convert only pictures you have the right to use.","Use WebP to PNG if the picture has a see-through background."],["convert-image","webp-to-png"]),
shortcut("webp-to-png","WebP to PNG","WebP to PNG Converter - Free, No Upload","Convert WebP images to PNG","Save WebP pictures as PNG and keep sharp edges and transparency. Free and private.","WebP pictures to PNG.",OPT_V,
 "Keep the sharp edges and see-through background of a WebP picture by saving it as PNG.",
 "<p>PNG is lossless and supports transparency, so it suits logos, screenshots and graphics you want to edit. Files are usually larger than JPG.</p>",
 [("Will transparency stay?","Yes. PNG keeps transparent areas from the WebP picture."),("Why is the PNG bigger?","PNG keeps every detail, so photos make larger files. Use WebP to JPG for smaller files.")],
 ["Use PNG for logos and screenshots.","Use JPG for photographs to keep files small."],["convert-image","webp-to-jpg"]),
shortcut("png-to-jpg","PNG to JPG","PNG to JPG Converter - Free, No Upload","Convert PNG images to JPG","Make large PNG files much smaller by saving them as JPG. Free, private, no signup.","PNG pictures to JPG.",opt_fmt("image/jpeg"),
 "Make big PNG files much smaller by saving them as JPG.",
 "<p>PNG screenshots and exports can be several megabytes. Saving a photo as JPG usually cuts the size a lot, which helps with email and form upload limits. Transparent areas become white.</p>",
 [("Will my picture get worse?","JPG discards a little detail. At 92% quality it is hard to notice on photos, but small text can look slightly fuzzy."),("Can I keep transparency?","No. JPG has no transparency, so use PNG if you need it.")],
 ["For a specific size limit use the compress tool.","Check small text in screenshots after converting."],["compress-image","jpg-to-png"]),
shortcut("jpg-to-png","JPG to PNG","JPG to PNG Converter - Free, No Upload","Convert JPG images to PNG","Save JPG pictures as PNG for editing and sharp graphics. Free and private.","JPG pictures to PNG.",OPT_V,
 "Save a JPG as PNG for editing or sharp graphics.",
 "<p>Converting JPG to PNG cannot bring back detail that JPG already removed, but PNG stops further quality loss each time you save, and many design tools prefer it. Files will be larger.</p>",
 [("Will quality improve?","No. The picture stays the same; it is only stored without further loss."),("Why is the file larger?","PNG stores every pixel exactly, so photo files grow.")],
 ["Edit and save as PNG, then export to JPG at the very end.","Use the compress tool if the PNG becomes too large to upload."],["convert-image","png-to-jpg"]),
shortcut("jpg-to-pdf","JPG to PDF","JPG to PDF Converter - Free, No Upload","Convert JPG photos to a PDF","Turn one or many JPG photos into a single PDF file. Free, private, no signup.","JPG photos to one PDF.",OPT_P,
 "Turn JPG photos into a single PDF file.",
 "<p>Photographed certificates, receipts and forms are easier to send as one PDF. Each JPG becomes a page in the order you choose, either at the picture's own size or on an A4 page with a margin.</p>",
 [("Can I put many JPG files in one PDF?","Yes. Add them all and use the arrows to set the order."),("How do I make the PDF smaller?","Compress the photos first, then create the PDF.")],
 ["Photograph documents on a flat surface in good light.","Use A4 with margin if you plan to print."],["image-to-pdf","merge-pdf"],js="image-to-pdf",btn="Create PDF"),
]
P=lambda *a:"".join(f"<p>{x}</p>" for x in a)
ICONS["percentage-calculator"]=SV('<path d="M19 5L5 19M8 8h.01M16 16h.01"/>')
ICONS["json-formatter"]=SV('<path d="M8 4c-2 0-3 1-3 3v2c0 1-1 3-2 3 1 0 2 2 2 3v2c0 2 1 3 3 3M16 4c2 0 3 1 3 3v2c0 1 1 3 2 3-1 0-2 2-2 3v2c0 2-1 3-3 3"/>')
ICONS["base64-encoder-decoder"]=SV('<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M13 6l-2 12"/>')
ICONS["emi-calculator"]=SV('<path d="M4 7h16v11H4zM4 11h16M8 15h3"/>')
TOOLS += [
dict(s="percentage-calculator",kind="text",n="Percentage Calculator",t="Percentage Calculator - Percent of, Change and More",h="Calculate percentages in one step",
 d="Find a percentage of a number, what percent one number is of another, and percentage increase or decrease. Free and instant.",one="Percent of, percent change and more.",
 o='<div class="row"><span>What is</span><input type="number" id="p1" placeholder="10" aria-label="Percent"><span>% of</span><input type="number" id="p2" placeholder="200" aria-label="Number"><span>=</span><b id="r1">-</b></div><div class="row"><input type="number" id="q1" placeholder="25" aria-label="Part"><span>is what percent of</span><input type="number" id="q2" placeholder="200" aria-label="Whole"><span>=</span><b id="r2">-</b></div><div class="row"><span>Change from</span><input type="number" id="c1" placeholder="80" aria-label="Old value"><span>to</span><input type="number" id="c2" placeholder="100" aria-label="New value"><span>=</span><b id="r3">-</b></div>',
 intro="Type numbers into any of the three lines and the answer appears as you type. Useful for discounts, marks, tax and price changes.",
 steps=["Pick the line that matches your question.","Type the two numbers.","Read the answer at the end of the line."],
 about=P("Percentages show up in shop discounts, exam marks, interest and price changes. The three lines here cover the questions people ask most: a percentage of a number, what percent one number is of another, and how much something went up or down."),
 tips=["For a discount, find the percent of the price, then subtract it.","A rise from 80 to 100 is 25%, but a fall from 100 to 80 is 20%.","Change is measured from the first (old) number."],
 faq=[("How is percentage change calculated?","New value minus old value, divided by the old value, times 100."),("Why does the answer show a dash?","A dash appears when a number is missing, or when the starting value is zero.")],rel=["age-calculator","emi-calculator"]),
dict(s="json-formatter",kind="text",n="JSON Formatter",t="JSON Formatter and Validator - Free Online",h="Format, check and minify JSON",
 d="Paste JSON to check it for errors, make it easy to read, or shrink it to one line. Runs in your browser, nothing is uploaded.",one="Beautify, validate and minify JSON.",
 o='<textarea id="jt" rows="10" spellcheck="false" placeholder=\'{"name":"Srk Soft","tools":14}\' aria-label="JSON"></textarea><div class="row"><button class="btn" id="fmt2" type="button">Format</button><button class="btn ghost" id="fmt0" type="button">Minify</button><button class="btn ghost" id="cp" type="button">Copy</button></div>'+MSG,
 intro="Paste your JSON, press Format to make it readable or Minify to make it compact. If something is wrong, the message tells you what the parser found.",
 steps=["Paste your JSON into the box.","Press Format or Minify.","Copy the result."],
 about=P("JSON is the plain-text format that websites and apps use to exchange data. One missing comma or quote breaks it, and a long single line is hard to read. This tool checks the text with the browser's own JSON parser and prints it back neatly."),
 tips=["Keys and text values need double quotes, not single quotes.","No trailing comma is allowed after the last item.","Your data stays in this page; it is never sent anywhere."],
 faq=[("Does it fix broken JSON?","No. It tells you what is wrong so you can fix it yourself."),("Is my data uploaded?","No. Everything runs in your browser.")],rel=["base64-encoder-decoder","word-counter"]),
dict(s="base64-encoder-decoder",kind="text",n="Base64 Encoder",t="Base64 Encode and Decode Online - Free",h="Encode or decode Base64 text",
 d="Convert text to Base64 or Base64 back to text, with full Unicode support. Free, private, runs in your browser.",one="Text to Base64 and back.",
 o='<textarea id="bt" rows="8" spellcheck="false" placeholder="Type text, or paste Base64 here" aria-label="Text or Base64"></textarea><div class="row"><button class="btn" id="enc" type="button">Encode</button><button class="btn ghost" id="dec" type="button">Decode</button><button class="btn ghost" id="cp" type="button">Copy</button></div>'+MSG,
 intro="Paste text and press Encode to get Base64, or paste Base64 and press Decode to read it. Urdu, emoji and other languages work too.",
 steps=["Paste your text or Base64 into the box.","Press Encode or Decode.","Copy the result."],
 about=P("Base64 turns any text into a safe set of letters and numbers so it can travel through systems that only expect plain text, for example inside web addresses, emails or configuration files. It is an encoding, not encryption, so anyone can decode it."),
 tips=["Never treat Base64 as a way to hide passwords.","Decoding fails if the text has extra characters or is cut off.","Text is handled as UTF-8, so non-English letters survive."],
 faq=[("Is Base64 secure?","No. It only changes how data is written. Anyone can decode it, so it is not encryption."),("Why does decoding show an error?","The text is not valid Base64, for example because a part is missing.")],rel=["json-formatter","text-case-converter"]),
dict(s="emi-calculator",kind="text",n="EMI Calculator",t="EMI Calculator - Monthly Loan Payment Estimator",h="Estimate your monthly loan payment (EMI)",
 d="Work out the monthly payment, total interest and total cost of a loan from the amount, yearly interest rate and time. Free estimator.",one="Monthly payment, interest and total cost.",
 o='<div class="opts"><label>Loan amount<input type="number" id="la" min="0" placeholder="1000000"></label><label>Yearly interest rate (%)<input type="number" id="lr" min="0" step="0.01" placeholder="12"></label><label>Time<input type="number" id="lt" min="1" placeholder="5"></label><label>Time in<select id="lu"><option value="y">Years</option><option value="m">Months</option></select></label></div><div class="stats" id="res"></div>',
 intro="Enter the loan amount, the yearly interest rate and the time. The monthly payment, total interest and total cost appear instantly.",
 steps=["Type the loan amount.","Type the yearly interest rate and the time.","Read the monthly payment and the total cost."],
 about=P("An EMI is the fixed amount you pay every month until a loan is cleared. Each payment covers some interest and some of the original amount. The longer the time, the smaller the monthly payment, but the more interest you pay in total."),
 tips=["Compare a shorter and a longer time to see the total interest change.","Banks may add fees, so the real cost can be higher.","This is an estimate and not financial advice."],
 faq=[("How is EMI calculated?","The standard formula uses the loan amount, the monthly interest rate and the number of months."),("Will my bank give the same number?","It may differ slightly because of rounding, fees and how the bank counts days.")],rel=["percentage-calculator","age-calculator"]),
]
GROUP.update({"percentage-calculator":"Calculators","emi-calculator":"Calculators","age-calculator":"Calculators","json-formatter":"Text and developer tools","base64-encoder-decoder":"Text and developer tools","word-counter":"Text and developer tools","text-case-converter":"Text and developer tools","heic-to-jpg":"Image tools","passport-photo-maker":"Image tools"})
EXTRA={
"compress-image":dict(about=P("Large photos are fine for printing, but many forms, job portals and email systems reject them. Compressing re-saves the picture with detail the eye rarely notices removed, so the file shrinks while the photo stays clear.","Use a target size when a website tells you a limit, for example under 100 KB. Use the quality slider when you just want a lighter file to share."),tips=["Start with JPEG output; it gives the smallest files for photos.","If the target is not reached, set a smaller max width such as 800 px and try again.","Keep your original file; compression cannot be undone."]),
"convert-image":dict(about=P("Different websites and apps accept different image types. PNG keeps sharp edges and transparency, JPG gives small photos, and WebP is a modern format many websites use for faster loading. This tool redraws your picture in the format you choose."),tips=["Choose PNG for logos and screenshots.","Choose JPG for photos you will email or upload to forms.","A transparent PNG becomes white when saved as JPG."]),
"enhance-image":dict(about=P("Photos taken in dim light or through glass often look flat. Small changes to brightness, contrast and color can make them clearer, and gentle sharpening makes edges look crisper. All adjustments are applied on your own device and no AI is involved."),tips=["Press Auto improve, then lower any slider that looks too strong.","Too much sharpness makes pictures look grainy; stay below about 60.","The 2x option makes the picture bigger, not more detailed."]),
"resize-image":dict(about=P("Social networks, forms and websites ask for specific pixel sizes. Resizing changes the number of pixels in the picture, which changes how large it appears on screen and how heavy the file is."),tips=["Type only a width to keep the shape automatically.","Avoid enlarging small pictures much; they look blurry.","To reach a size in KB afterwards, use the compress tool."]),
"image-to-pdf":dict(about=P("A PDF is easier to send and print than a pile of photos. Each image becomes one page in the order you set, which suits scanned documents, certificates and application forms."),tips=["Hold the phone straight and use good light when photographing pages.","Use A4 with margin for printing, and Same as image for reading on a screen.","Compress large photos first if the PDF must be small."]),
"merge-pdf":dict(about=P("Applications often ask for one PDF with several documents inside. Merging copies the pages of each file, in the order you choose, into one new document without re-compressing them."),tips=["Check the order with the arrows before merging.","Password-protected files must be unlocked first.","Compress the images before making the PDFs if the merged file is too large."]),
"word-counter":dict(about=P("Word limits appear in essays, job applications, scholarship forms and social posts. This counter shows words, characters, sentences and paragraphs as you type, plus a reading-time estimate based on about 200 words per minute."),tips=["Every group of characters separated by a space counts as a word.","Use characters without spaces when a limit says no spaces.","Paste your text in parts to find where you go over the limit."]),
"password-generator":dict(about=P("Strong passwords are long and random. People tend to reuse short, predictable ones, which is how accounts get taken over. This tool creates random passwords with your browser's secure random number generator, so nothing is guessable from your name or birthday."),tips=["Use at least 14 characters.","Use a different password for every important account.","Keep passwords in a password manager, not in a photo or a chat."]),
"age-calculator":dict(about=P("Many job advertisements and admission forms state an age limit on a particular closing date. This calculator shows exact years, months and days between a date of birth and any date you pick, so you can check eligibility without counting on a calendar."),tips=["Type the closing date in the second box, not today's date.","Read the advertisement for the exact rule about the last day.","Leap years are handled automatically."]),
"qr-code-generator":dict(about=P("A QR code lets people open a link or read short text by pointing a camera at it. It is useful on posters, shop counters, menus and visiting cards. This generator makes static codes, which means the text is stored inside the picture itself."),tips=["Test the code with a phone before printing.","Keep the printed code at least 2 cm wide.","Short links make simpler codes that scan more easily."]),
"heic-to-jpg":dict(about=P("iPhones save photos as HEIC to save space, but many websites, Windows programs and forms only accept JPG. This tool converts the file in your browser, so private photos are not sent to a server."),tips=["Choose 90% quality for a good balance of size and clarity.","You can add many photos at once.","On an iPhone you can also pick Most Compatible under Settings, Camera, Formats."]),
"passport-photo-maker":dict(about=P("Passport, visa and ID forms ask for photos of an exact size on a plain background. This tool crops your picture to the size you choose at 300 DPI and can arrange copies on a 6 x 4 inch sheet that you can print at a photo shop. If your wall is plain, it can also swap the background color."),tips=["Use a front-facing photo with even light and a plain background.","Always check the official size and background rules of the office you apply to.","Background replacement works on plain walls or curtains, not on busy scenes.","This tool does not check faces or approve photos."]),
"text-case-converter":dict(about=P("Switching between capital and small letters by hand is slow. Paste your text, choose UPPERCASE, lowercase, Title Case or Sentence case, then copy the result."),tips=["Title Case capitalizes the first letter of every word.","Sentence case capitalizes the start of each sentence.","Names and abbreviations may need a manual fix afterwards."]),
"compress-image-to-20kb":dict(about=P("A 20 KB limit is common for signature and small photo uploads. The tool starts from your picture and searches for the best quality under that size, reducing the dimensions only if it must."),tips=["Crop the photo tightly first; fewer pixels fit more easily into 20 KB.","If it looks too soft, try 30 KB when the form allows it."]),
"compress-image-to-50kb":dict(about=P("Fifty kilobytes is a popular limit on job and admission portals. Add your photo and the tool finds the sharpest version that still fits under it."),tips=["Use JPEG output for the best result.","If the result is still too large, set a max width of 600 px."]),
"compress-image-to-100kb":dict(about=P("A 100 KB limit is often used for scanned documents and ID uploads. Text on documents stays readable because the tool keeps the highest quality that fits."),tips=["Scan or photograph documents straight and in good light.","Do not set the target lower than the form requires."]),
}
BY={t["s"]:t for t in TOOLS}
for _s,_e in EXTRA.items(): BY[_s].update(_e)
BY["compress-image"]["rel"]=["convert-image","resize-image","compress-image-to-50kb","image-to-pdf"]
BY["convert-image"]["rel"]=["compress-image","heic-to-jpg","webp-to-jpg","png-to-jpg"]
BY["image-to-pdf"]["rel"]=["merge-pdf","compress-image","jpg-to-pdf"]
BY["convert-image"]["faq"]+=[("Which formats can I convert from?","Any picture your browser can open (JPG, PNG, WebP, GIF, BMP, ICO, SVG, AVIF), plus iPhone HEIC photos. TIFF files cannot be opened by most browsers."),("Which formats can I convert to?","PNG, JPG, WebP, BMP and ICO. GIF, TIFF, AVIF and HEIC output need extra software that does not run reliably in a browser, so they are not offered.")]
BY["compress-image"]["tips"][0]="Start with JPEG output; it gives the smallest files for photos. PNG ignores the quality slider and only gets smaller if the picture is made smaller."
BY["convert-image"]["lazy"]="https://cdn.jsdelivr.net/npm/heic2any@0.0.4/dist/heic2any.min.js"   # loaded only if someone adds a HEIC photo
BY["resize-image"]["rel"]=["compress-image","passport-photo-maker"]

for t in TOOLS:
    t.setdefault("kind","file")                                # "file" = drop zone, "text" = your own HTML in o
    t.setdefault("js","compress-image" if t["s"].startswith("compress-image-to") else t["s"])   # script in js/
    t["g"]=GROUP.get(t["s"],"")                               # home page group ("" = not listed)
    if t["s"]=="merge-pdf":t["lib"]="https://cdnjs.cloudflare.com/ajax/libs/pdf-lib/1.17.1/pdf-lib.min.js"
