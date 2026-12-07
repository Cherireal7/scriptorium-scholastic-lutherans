import Foundation
import Vision
import ImageIO
let args = CommandLine.arguments
if args.count != 4 { fatalError("usage: ocr-pages SOURCE OUTPUT START-END") }
let src = URL(fileURLWithPath: args[1]), out = URL(fileURLWithPath: args[2])
try FileManager.default.createDirectory(at: out, withIntermediateDirectories: true)
let bounds = args[3].split(separator: "-").map { Int($0)! }
for n in bounds[0]...bounds[1] {
  let name = String(format: "%04d", n)
  let dest = out.appendingPathComponent(name + ".txt")
  if FileManager.default.fileExists(atPath: dest.path) { continue }
  do {
    try autoreleasepool {
      let req = VNRecognizeTextRequest()
      req.recognitionLevel = .accurate
      req.usesLanguageCorrection = false
      req.recognitionLanguages = ["en-US"]
      let handler = VNImageRequestHandler(url: src.appendingPathComponent(name + ".jpg"))
      try handler.perform([req])
      let rows = (req.results ?? []).compactMap { ob -> [String: Any]? in
        guard let t = ob.topCandidates(1).first else { return nil }
        return ["text":t.string, "confidence":t.confidence, "x":ob.boundingBox.minX, "y":ob.boundingBox.minY, "width":ob.boundingBox.width, "height":ob.boundingBox.height]
      }
      let txt = rows.map { $0["text"] as! String }.joined(separator: "\n")
      try txt.write(to:dest, atomically:true, encoding:.utf8)
      let data = try JSONSerialization.data(withJSONObject: rows, options: [.prettyPrinted, .sortedKeys])
      try data.write(to:out.appendingPathComponent(name + ".json"), options:.atomic)
      print("\(name): \(rows.count) OCR lines")
      fflush(stdout)
    }
  } catch { fputs("\(name): \(error)\n",stderr) }
}
