# UI test: failure

```
Test Case '-[PanelSnapUITests.ReaderUITests testMakeShelf]' started.
2026-11-30 04:41:42.937 xcodebuild[14237:48378] [MT] IDELaunchParametersSnapshot: debugger version lookup failed for path '<nil>': noURL
Tests/UI/ReaderUITests.swift:169: error: -[PanelSnapUITests.ReaderUITests testMakeShelf] : XCTAssertTrue failed - holding a comic on another should open the new-shelf naming sheet
Test Case '-[PanelSnapUITests.ReaderUITests testMakeShelf]' failed (110.774 seconds).
Test Case '-[PanelSnapUITests.ReaderUITests testOmnibusCompanion]' started.
2026-11-30 04:43:32.543 xcodebuild[14237:48378] [MT] IDELaunchParametersSnapshot: debugger version lookup failed for path '<nil>': noURL
UITEST: banner at the start: (no banner)
Tests/UI/ReaderUITests.swift:240: error: -[PanelSnapUITests.ReaderUITests testOmnibusCompanion] : XCTAssertTrue failed - page 2 onwards is issue #1, got: (no banner)
Test Case '-[PanelSnapUITests.ReaderUITests testOmnibusCompanion]' failed (203.375 seconds).
Test Case '-[PanelSnapUITests.ReaderUITests testPageSwipes]' started.
2026-11-30 04:46:56.287 xcodebuild[14237:48378] [MT] IDELaunchParametersSnapshot: debugger version lookup failed for path '<nil>': noURL
Test Case '-[PanelSnapUITests.ReaderUITests testPageSwipes]' passed (47.526 seconds).
Test Case '-[PanelSnapUITests.ReaderUITests testPinchFromSnappedPanelIsContinuous]' started.
2026-11-30 04:47:42.568 xcodebuild[14237:48378] [MT] IDELaunchParametersSnapshot: debugger version lookup failed for path '<nil>': noURL
UITEST: pinch continuity diff: 0.12229212055192447
Tests/UI/ReaderUITests.swift:193: error: -[PanelSnapUITests.ReaderUITests testPinchFromSnappedPanelIsContinuous] : XCTAssertLessThan failed: ("0.12229212055192447") is not less than ("0.1") - a small pinch on a snapped panel should look like the same view, slightly larger
Test Case '-[PanelSnapUITests.ReaderUITests testPinchFromSnappedPanelIsContinuous]' failed (39.881 seconds).
Test Case '-[PanelSnapUITests.ReaderUITests testReaderGestures]' started.
2026-11-30 04:48:24.306 xcodebuild[14237:48378] [MT] IDELaunchParametersSnapshot: debugger version lookup failed for path '<nil>': noURL
UITEST: glide movement after release: 0.11496459694989107
Test Case '-[PanelSnapUITests.ReaderUITests testReaderGestures]' passed (52.089 seconds).
Test Case '-[PanelSnapUITests.ReaderUITests testVerticalScroll]' started.
2026-11-30 04:49:14.285 xcodebuild[14237:48378] [MT] IDELaunchParametersSnapshot: debugger version lookup failed for path '<nil>': noURL
Test Case '-[PanelSnapUITests.ReaderUITests testVerticalScroll]' passed (48.060 seconds).
Test Suite 'ReaderUITests' failed at 2026-11-30 04:50:01.232.
	 Executed 6 tests, with 3 failures (0 unexpected) in 501.705 (501.731) seconds
Test Suite 'PanelSnapUITests.xctest' failed at 2026-11-30 04:50:01.239.
	 Executed 6 tests, with 3 failures (0 unexpected) in 501.705 (501.738) seconds
Test Suite 'All tests' failed at 2026-11-30 04:50:01.239.
	 Executed 6 tests, with 3 failures (0 unexpected) in 501.705 (501.747) seconds
```
