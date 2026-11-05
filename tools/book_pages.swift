// List every part and chapter of the book PDF with its pages: count, first page, title.
//
// Reads the PDF outline as chapter_pdf.swift does: parts at the top level, chapters one
// level down. Each entry runs to the next one, minus a trailing blank page.
//
// usage: swift tools/book_pages.swift _book/The-MLE-Interview-Handbook.pdf
import Foundation
import PDFKit

let args = CommandLine.arguments
guard args.count == 2, let doc = PDFDocument(url: URL(fileURLWithPath: args[1])) else {
    print("usage: book_pages.swift <book.pdf>")
    exit(1)
}

var entries: [(page: Int, title: String)] = []
func walk(_ node: PDFOutline, depth: Int) {
    for i in 0..<node.numberOfChildren {
        let child = node.child(at: i)!
        if let page = child.destination?.page {
            entries.append((doc.index(for: page), child.label ?? ""))
        }
        if depth < 1 { walk(child, depth: depth + 1) }
    }
}
walk(doc.outlineRoot!, depth: 0)
entries.sort { $0.page < $1.page }

for (k, e) in entries.enumerated() {
    var last = (entries.dropFirst(k + 1).first { $0.page > e.page }?.page ?? doc.pageCount) - 1
    if let text = doc.page(at: last)?.string, text.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty {
        last -= 1                               // a blank page before the next entry
    }
    print("\(last - e.page + 1)\t\(e.page + 1)\t\(e.title)")
}
print("total\t\(doc.pageCount)")
