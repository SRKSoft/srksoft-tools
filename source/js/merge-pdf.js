// Merge PDF: the pdf-lib library (loaded before this file) copies the pages into one new document.
Core.start({ pdf: true, all: async files => {
  if (files.length < 2) throw new Error('Add at least two PDF files to merge.');
  if (!window.PDFLib) throw new Error('PDF engine failed to load. Check your connection and reload.');
  const out = await PDFLib.PDFDocument.create();
  for (const f of files) {
    const doc = await PDFLib.PDFDocument.load(await f.arrayBuffer());
    (await out.copyPages(doc, doc.getPageIndices())).forEach(p => out.addPage(p));
  }
  return { blob: new Blob([await out.save()], { type: 'application/pdf' }), name: 'merged.pdf' };
} });
