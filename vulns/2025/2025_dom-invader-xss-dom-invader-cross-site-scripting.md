---
title: 'dom-invader-xss: DOM Invader - Cross-Site Scripting'
cve: ''
severity: 高危
type: ''
vendor: ''
product: DOM Invader
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/xss/dom-invader-xss.yaml
biupoc_url: https://poc.biu.life/ti/H6jPDbW7lWDG-8pAa3_IefE9AtwToqaWcm3h4zyUfIR5ZKK3Vt_DvPPQ5J3u7QCBP9SwEGzjuIfuNcOjIy_Ea24jsdZR0ic
references:
- https://portswigger.net/burp/documentation/desktop/tools/dom-invader
- https://portswigger.net/burp/documentation/desktop/tools/dom-invader/dom-xss
- https://portswigger.net/web-security/cross-site-scripting/dom-based
- https://hacktricks.wiki/en/pentesting-web/xss-cross-site-scripting/dom-invader.html
- https://www.youtube.com/watch?v=nDUjp4m39hg
- https://rodelllemit.medium.com/web-app-pentesting-dom-based-xss-test-case-f9ac4c2a804d
- https://portswigger.net/burp/documentation/desktop/testing-workflow/vulnerabilities/input-validation/xss/dom-xss
- https://turingpoint.de/en/blog/dom-invader-the-new-feature-of-burp-suite/
- https://cybersecveillance.com/the-threat-of-dom-based-xss-and-the-power-of-dom-invader/
---

# dom-invader-xss: DOM Invader - Cross-Site Scripting

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H6jPDbW7lWDG-8pAa3_IefE9AtwToqaWcm3h4zyUfIR5ZKK3Vt_DvPPQ5J3u7QCBP9SwEGzjuIfuNcOjIy_Ea24jsdZR0ic) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：DOM Invader
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

DOM Invader contains a cross-site scripting vulnerability in Sources & Sinks functionality.

## PoC

```yaml
id: dom-invader-xss

info:
  name: DOM Invader - Cross-Site Scripting
  author: geeknik
  severity: high
  description: DOM Invader contains a cross-site scripting vulnerability in Sources & Sinks functionality.
  reference:
    - Inspired by https://portswigger.net/blog/introducing-dom-invader
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:C/C:L/I:L/A:N
    cvss-score: 7.2
    cwe-id: CWE-79
  tags: xss,file
file:
  - extensions:
      - js
      - ts
      - html
      - htm
      - php
      - cs
      - rb
      - py

    extractors:
      - type: regex
        name: sink
        part: body
        regex:
          - 'jQuery(\.globalEval|\.\$|\.constructor|\.parseHTML|\.has|\.init|\.index|\.add|\.append|\.appendTo|\.after|\.insertAfter|\.before|\.insertBefore|\.html|\.prepend|\.prependTo|\.replaceWith|\.replaceAll|\.wrap|\.wrapALL|\.wrapInner|\.prop\.innerHTML|\.prop\.outerHTML|\.attr\.onclick|\.attr\.onmouseover|\.attr.onmousedown|\.attr\.onmouseup|\.attr\.onkeydown|\.attr\.onkeypress|\.attr\.onkeyup|\.attr\.href|\.attr\.src|\.attr\.data|\.attr\.action|\.attr\.formaction|\.prop\.href|\.prop\.src|\.prop\.data|\.prop\.action|\.prop\.formaction)'
          - 'eval|Function|execScript|msSetImmediate|fetch(\.body)?|form\.action|websocket|RegExp|javascriptURL|createContextualFragment|webdatabase\.executeSql|JSON\.parse'
          - 'fetch(\.body)?'
          - 'history(\.pushState|\.replaceState)'
          - '(session|local)Storage(\.setItem(\.name|\.value))'
          - 'anchor(\.href|\.target)'
          - 'button(\.formaction|\.value)'
          - 'set(Timeout|Interval|Immediate)'
          - 'script(\.src|\.textContent|\.innerText|\.innerHTML|\.appendChild|\.append)'
          - 'document(\.write|\.writeln|\.implementation\.createHTMLDocument|\.domain|\.cookie|\.evaluate)'
          - 'element(\.outerText|\.innerText|\.textContent|\.style\.cssText|\.innerHTML|\.outerHTML|\.insertAdjacentHTML|\.setAttribute(\.onclick|\.onmouseover|\.onmousedown|\.onmouseup|\.onkeydown|\.onkeypress|\.onkeyup|\.href|\.src|\.data|\.action|\.formaction))'
          - 'location(\.href|\.replace|\.assign|\.pathname|\.protocol|\.host|\.hostname|\.hash|\.search)?'
          - 'iframe(\.srcdoc|\.src)'
          - 'xhr(\.open|\.send|\.setRequestHeader(\.name|\.value)?)'

      - type: regex
        name: source
        part: body
        regex:
          - 'location(\.href|\.hash|\.search|\.pathname)?'
          - 'window\.name'
          - 'document(\.URL|\.referrer|\.documentURI|\.baseURI|\.cookie)'
# digest: 4b0a00483046022100f7aa531d29242ab604c285362380648ed959b930e7455e45edc6fdd0bbcdb5700221009f7c2686b717aa0c437f053c8faf77708640701bffefe663a4c24fbcabdfe34e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dom-invader-xss-dom-invader-cross-site-scripting.yaml`](../../pocs/2025/2025_dom-invader-xss-dom-invader-cross-site-scripting.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/xss/dom-invader-xss.yaml
- https://portswigger.net/burp/documentation/desktop/tools/dom-invader
- https://portswigger.net/burp/documentation/desktop/tools/dom-invader/dom-xss
- https://portswigger.net/web-security/cross-site-scripting/dom-based
- https://hacktricks.wiki/en/pentesting-web/xss-cross-site-scripting/dom-invader.html
- https://www.youtube.com/watch?v=nDUjp4m39hg
- https://rodelllemit.medium.com/web-app-pentesting-dom-based-xss-test-case-f9ac4c2a804d
- https://portswigger.net/burp/documentation/desktop/testing-workflow/vulnerabilities/input-validation/xss/dom-xss
- https://turingpoint.de/en/blog/dom-invader-the-new-feature-of-burp-suite/
- https://cybersecveillance.com/the-threat-of-dom-based-xss-and-the-power-of-dom-invader/
