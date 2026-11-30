# Simulator build: FAILED

- Branch: `tmpcheck`
- Commit: `9c4324f44b8377700877d99cd4f8c9a5d19f7291`
- Build type: lite (lite = without the RAR/7z libraries)
- Errors: 4   Warnings: 34

## Errors
```
    |                                                                     `- error: use of local variable 'surrounding' before its declaration
    |                    `- error: the compiler is unable to type-check this expression in reasonable time; try breaking up the expression into distinct sub-expressions
/Users/runner/work/PanelSnap/PanelSnap/PanelSnap/Services/Companion/CompanionModel.swift:488:20: error: the compiler is unable to type-check this expression in reasonable time; try breaking up the expression into distinct sub-expressions
/Users/runner/work/PanelSnap/PanelSnap/PanelSnap/Services/Companion/CompanionModel.swift:488:69: error: use of local variable 'surrounding' before its declaration
```
## Warnings
```
    |                                                                           `- warning: 'init(url:accessMode:preferredEncoding:)' is deprecated: Please use the throwing initializer. [#DeprecatedDeclaration]
    |                                                                      `- warning: no calls to throwing functions occur within 'try' expression [#UnnecessaryEffectMarker]
    |                                                           `- warning: main actor-isolated static property 'folder' can not be referenced from a nonisolated context; this is an error in the Swift 6 language mode
    |                                               `- warning: reference to captured var 'self' in concurrently-executing code; this is an error in the Swift 6 language mode [#SendableClosureCaptures]
    |                                       |- warning: 'weak' ownership of capture 'self' differs from implicitly-captured strong reference in outer scope [#ImplicitStrongCapture]
    |                                      `- warning: instance method 'makeIterator' is unavailable from asynchronous contexts; this is an error in the Swift 6 language mode
    |                                      `- warning: reference to captured var 'self' in concurrently-executing code; this is an error in the Swift 6 language mode [#SendableClosureCaptures]
    |                                     |- warning: 'weak' ownership of capture 'self' differs from implicitly-captured strong reference in outer scope [#ImplicitStrongCapture]
    |                                    `- warning: capture of 'src' with non-Sendable type 'any ComicSource' in a '@Sendable' closure [#SendableClosureCaptures]
    |                                  `- warning: reference to captured var 'self' in concurrently-executing code; this is an error in the Swift 6 language mode [#SendableClosureCaptures]
    |                            `- warning: no 'async' operations occur within 'await' expression [#UnnecessaryEffectMarker]
    |                       `- warning: no calls to throwing functions occur within 'try' expression [#UnnecessaryEffectMarker]
    |                      `- warning: consider using asynchronous alternative function
    |                      `- warning: no 'async' operations occur within 'await' expression [#UnnecessaryEffectMarker]
    |                `- warning: main actor-isolated static property 'folder' can not be referenced from a nonisolated context; this is an error in the Swift 6 language mode
    |             `- warning: capture of 'cache' with non-Sendable type 'PanelCache' in a '@Sendable' closure [#SendableClosureCaptures]
PanelSnap/Services/BrowserModel.swift:491:22: warning: consider using asynchronous alternative function
PanelSnap/Services/BrowserModel.swift:498:39: warning: 'weak' ownership of capture 'self' differs from implicitly-captured strong reference in outer scope [#ImplicitStrongCapture]
PanelSnap/Services/BrowserModel.swift:501:37: warning: 'weak' ownership of capture 'self' differs from implicitly-captured strong reference in outer scope [#ImplicitStrongCapture]
PanelSnap/Services/ComicCompressor.swift:49:70: warning: no calls to throwing functions occur within 'try' expression [#UnnecessaryEffectMarker]
PanelSnap/Services/ComicCompressor.swift:49:75: warning: 'init(url:accessMode:preferredEncoding:)' is deprecated: Please use the throwing initializer. [#DeprecatedDeclaration]
PanelSnap/Services/Companion/CompanionAsk.swift:49:23: warning: no calls to throwing functions occur within 'try' expression [#UnnecessaryEffectMarker]
PanelSnap/Services/Companion/CompanionAsk.swift:49:28: warning: no 'async' operations occur within 'await' expression [#UnnecessaryEffectMarker]
PanelSnap/Services/Companion/CompanionModel.swift:143:34: warning: reference to captured var 'self' in concurrently-executing code; this is an error in the Swift 6 language mode [#SendableClosureCaptures]
PanelSnap/Services/Companion/CompanionModel.swift:491:22: warning: no 'async' operations occur within 'await' expression [#UnnecessaryEffectMarker]
PanelSnap/Services/DiscoverCovers.swift:86:16: warning: main actor-isolated static property 'folder' can not be referenced from a nonisolated context; this is an error in the Swift 6 language mode
PanelSnap/Services/DiscoverCovers.swift:92:59: warning: main actor-isolated static property 'folder' can not be referenced from a nonisolated context; this is an error in the Swift 6 language mode
PanelSnap/Services/LibraryStore.swift:202:38: warning: instance method 'makeIterator' is unavailable from asynchronous contexts; this is an error in the Swift 6 language mode
PanelSnap/Services/ReaderModel.swift:126:38: warning: reference to captured var 'self' in concurrently-executing code; this is an error in the Swift 6 language mode [#SendableClosureCaptures]
PanelSnap/Services/ReaderModel.swift:142:34: warning: reference to captured var 'self' in concurrently-executing code; this is an error in the Swift 6 language mode [#SendableClosureCaptures]
PanelSnap/Services/ReaderModel.swift:189:47: warning: reference to captured var 'self' in concurrently-executing code; this is an error in the Swift 6 language mode [#SendableClosureCaptures]
PanelSnap/Services/ReaderModel.swift:200:38: warning: reference to captured var 'self' in concurrently-executing code; this is an error in the Swift 6 language mode [#SendableClosureCaptures]
PanelSnap/Services/ReaderModel.swift:294:36: warning: capture of 'src' with non-Sendable type 'any ComicSource' in a '@Sendable' closure [#SendableClosureCaptures]
PanelSnap/Services/ReaderModel.swift:64:13: warning: capture of 'cache' with non-Sendable type 'PanelCache' in a '@Sendable' closure [#SendableClosureCaptures]
```
