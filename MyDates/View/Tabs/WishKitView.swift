//
//  WishKitView.swift
//  MyDates
//
//  Created by Jin on 10/6/23.
//

import SwiftUI

struct WishKitView: View {
    var body: some View {
        ContentUnavailableView(
            "No Feedback Yet",
            systemImage: "lightbulb",
            description: Text("Feature requests are temporarily unavailable.")
        )
        .onAppear {
            MyAnalytics.view(self)
        }
    }
}

#Preview {
    WishKitView()
}
