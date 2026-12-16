import SwiftUI

@main
struct HelloTestApp: App {
    var body: some Scene {
        WindowGroup { ContentView() }
    }
}

struct ContentView: View {
    var body: some View {
        VStack(spacing: 16) {
            Text("老大，空包测试成功")
                .font(.title)
                .multilineTextAlignment(.center)
            Text(Date(), style: .time)
                .font(.headline)
            Text(Date(), style: .date)
        }
        .padding()
    }
}
