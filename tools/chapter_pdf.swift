// Save one chapter of the book PDF as its own PDF, for review.
//
// Finds the chapter in the PDF outline by the start of its title, takes its pages up
// to the next chapter or part, and drops a trailing blank page.
//
// usage: swift tools/chapter_pdf.swift _book/The-MLE-Interview-Handbook.pdf "Decision trees" out.pdf
import Foundation
import PDFKit

let args = CommandLine.arguments
guard args.count == 4, let doc = PDFDocument(url: URL(fileURLWithPath: args[1])) else {
    print("usage: chapter_pdf.swift <book.pdf> <chapter title prefix> <out.pdf>")
    exit(1)
}

// Parts are at the top level of the outline and chapters one level down.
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

guard let k = entries.firstIndex(where: { $0.title.hasPrefix(args[2]) }) else {
    print("no chapter starting with \"\(args[2])\" in the outline")
    exit(1)
}
let first = entries[k].page
var last = (entries.dropFirst(k + 1).first { $0.page > first }?.page ?? doc.pageCount) - 1
if let text = doc.page(at: last)?.string, text.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty {
    last -= 1                                   // a blank page before the next chapter
}

let out = PDFDocument()
for i in first...last { out.insert(doc.page(at: i)!, at: out.pageCount) }
if out.write(to: URL(fileURLWithPath: args[3])) {
    print("wrote \(out.pageCount) pages (book PDF pages \(first + 1)–\(last + 1)) to \(args[3])")
} else {
    print("failed to write \(args[3])")
    exit(1)
}
