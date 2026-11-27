-- Exports a .docx to PDF with Microsoft Word.
-- Usage: osascript export_pdf.applescript /abs/in.docx /abs/out.pdf
-- Word's sandbox asks once per folder ("Grant File Access"): choose the
-- folder shown (~/Avahi/invoices) and click Grant Access.
on run argv
    set docxPath to item 1 of argv
    set pdfPath to item 2 of argv
    tell application "Microsoft Word"
        open POSIX file docxPath
        set d to active document
        save as d file name pdfPath file format format PDF
        close d saving no
    end tell
end run
