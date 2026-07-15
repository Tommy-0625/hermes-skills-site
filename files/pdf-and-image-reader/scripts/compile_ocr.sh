#!/bin/bash
# Compile macOS Vision OCR tool using Swift
# Run once per macOS update. The resulting binary at /tmp/ocr
# persists across Hermes sessions.
cat > /tmp/ocr.swift << 'SWIFT'
import Vision
import Cocoa

func ocrImage(path: String) -> String? {
    guard let image = NSImage(contentsOfFile: path),
          let tiffData = image.tiffRepresentation,
          let ciImage = CIImage(data: tiffData) else {
        return nil
    }
    let request = VNRecognizeTextRequest()
    request.recognitionLevel = .accurate
    request.usesLanguageCorrection = false
    let handler = VNImageRequestHandler(ciImage: ciImage)
    try? handler.perform([request])
    guard let results = request.results else { return "" }
    return results.compactMap { $0.topCandidates(1).first?.string }.joined(separator: "\n")
}
if CommandLine.arguments.count > 1 {
    let path = CommandLine.arguments[1]
    if let text = ocrImage(path: path) {
        print(text)
    }
}
SWIFT

swiftc -o /tmp/ocr /tmp/ocr.swift
if [ -f /tmp/ocr ]; then
    echo "✅ /tmp/ocr compiled successfully"
else
    echo "❌ Compilation failed"
    exit 1
fi
