import Foundation
import PDFKit

for path in CommandLine.arguments.dropFirst() {
    let url = URL(fileURLWithPath: path)
    guard let doc = PDFDocument(url: url) else { print("FAILED: \(path)"); continue }
    let n = doc.pageCount
    var textChars = 0
    var sizes: [String: Int] = [:]
    for i in 0..<n {
        if let p = doc.page(at: i) {
            let b = p.bounds(for: .mediaBox)
            let key = "\(Int(b.width))x\(Int(b.height))"
            sizes[key, default: 0] += 1
            if i < 30 { textChars += (p.string ?? "").count }
        }
    }
    let attrs = doc.documentAttributes ?? [:]
    print("\(url.lastPathComponent): pages=\(n) textCharsFirst30=\(textChars) sizes=\(sizes) creator=\(attrs[PDFDocumentAttribute.creatorAttribute] ?? "-") producer=\(attrs[PDFDocumentAttribute.producerAttribute] ?? "-") created=\(attrs[PDFDocumentAttribute.creationDateAttribute] ?? "-")")
}
