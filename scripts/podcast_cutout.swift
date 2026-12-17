import Foundation
import Vision
import CoreImage
import AppKit
let a = CommandLine.arguments
let inp = URL(fileURLWithPath: a[1]), out = URL(fileURLWithPath: a[2])
let ci = CIImage(contentsOf: inp)!
let h = VNImageRequestHandler(ciImage: ci)
let seg = VNGenerateForegroundInstanceMaskRequest()
let face = VNDetectFaceRectanglesRequest()
try h.perform([seg, face])
guard let r = seg.results?.first else { print("no mask"); exit(1) }
let buf = try r.generateMaskedImage(ofInstances: r.allInstances, from: h, croppedToInstancesExtent: false)
let cimg = CIImage(cvPixelBuffer: buf)
let ctx = CIContext()
try ctx.writePNGRepresentation(of: cimg, to: out, format: .RGBA8, colorSpace: CGColorSpace(name: CGColorSpace.sRGB)!)
let W: Double = Double(ci.extent.width)
let H: Double = Double(ci.extent.height)
if let fr = face.results, let f = fr.first {
  let b: CGRect = f.boundingBox
  print("face x0=\(Int(Double(b.minX)*W)) y0=\(Int((1-Double(b.maxY))*H)) w=\(Int(Double(b.width)*W)) h=\(Int(Double(b.height)*H)) imgW=\(Int(W)) imgH=\(Int(H))")
}
