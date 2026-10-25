import Foundation
import ImageIO
import UniformTypeIdentifiers
import PDFKit
import AppKit

// usage: prep.swift img <maxPx> <outDir> <prefix> <files...>
//        prep.swift pdf <maxPx> <outDir> <prefix> <pdfFile>
let args = Array(CommandLine.arguments.dropFirst())
let mode = args[0]
let maxPx = Int(args[1])!
let outDir = URL(fileURLWithPath: args[2])
let prefix = args[3]
try? FileManager.default.createDirectory(at: outDir, withIntermediateDirectories: true)

func writeJPEG(_ cg: CGImage, to url: URL) {
    guard let dest = CGImageDestinationCreateWithURL(url as CFURL, UTType.jpeg.identifier as CFString, 1, nil) else { return }
    CGImageDestinationAddImage(dest, cg, [kCGImageDestinationLossyCompressionQuality: 0.85] as CFDictionary)
    CGImageDestinationFinalize(dest)
}

if mode == "img" {
    for (i, f) in args[4...].enumerated() {
        let src = URL(fileURLWithPath: f)
        guard let s = CGImageSourceCreateWithURL(src as CFURL, nil) else { print("fail \(f)"); continue }
        let opts: [CFString: Any] = [kCGImageSourceCreateThumbnailFromImageAlways: true,
                                     kCGImageSourceCreateThumbnailWithTransform: true,
                                     kCGImageSourceThumbnailMaxPixelSize: maxPx]
        guard let cg = CGImageSourceCreateThumbnailAtIndex(s, 0, opts as CFDictionary) else { print("fail thumb \(f)"); continue }
        let name = String(format: "%@%03d_%@.jpg", prefix, i + 1, src.deletingPathExtension().lastPathComponent)
        writeJPEG(cg, to: outDir.appendingPathComponent(name))
    }
} else {
    let doc = PDFDocument(url: URL(fileURLWithPath: args[4]))!
    for i in 0..<doc.pageCount {
        let page = doc.page(at: i)!
        let b = page.bounds(for: .mediaBox)
        let scale = CGFloat(maxPx) / max(b.width, b.height)
        let w = Int(b.width * scale), h = Int(b.height * scale)
        let cs = CGColorSpaceCreateDeviceRGB()
        let ctx = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0, space: cs, bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue)!
        ctx.setFillColor(CGColor(red: 1, green: 1, blue: 1, alpha: 1))
        ctx.fill(CGRect(x: 0, y: 0, width: w, height: h))
        ctx.scaleBy(x: scale, y: scale)
        ctx.translateBy(x: -b.origin.x, y: -b.origin.y)
        page.draw(with: .mediaBox, to: ctx)
        let cg = ctx.makeImage()!
        let base = String(format: "%@%03d", prefix, i + 1)
        writeJPEG(cg, to: outDir.appendingPathComponent(base + ".jpg"))
        try? (page.string ?? "").write(to: outDir.appendingPathComponent(base + ".ocr.txt"), atomically: true, encoding: .utf8)
    }
}
print("done \(prefix)")
