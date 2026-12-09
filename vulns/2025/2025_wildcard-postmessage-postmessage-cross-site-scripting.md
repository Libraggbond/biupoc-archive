---
title: 'wildcard-postmessage: postMessage - Cross-Site Scripting'
cve: ''
severity: ''
type: ''
vendor: ''
product: wildcard postmessage
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/wildcard-postmessage.yaml
biupoc_url: https://poc.biu.life/ti/SVDsBGg7k69Ox2QaSg5ca07RqKYMDHhmyLvWiX45s7tp4pZAMi9ShRYkvl4XHUsX8w8rsgE2RTRDbapa2w179Zo4bfBrnj4I5g
references:
- https://medium.com/@spideyyy/understanding-window-postmessage-and-its-xss-risks-5a96bcd90428
- https://infosecwriteups.com/postmessage-misconfiguration-ai-prompt-injection-sandbox-escape-xss-data-exfiltration-d1d29821a2de
- https://github.com/excalidraw/excalidraw/issues/9651
- https://stackoverflow.com/questions/32703034/why-is-using-as-the-targetorigin-for-postmessage-a-security-risk
- https://cybercx.com/blog/postmessage-vulnerabilities/
- https://developer.mozilla.org/en-US/docs/Web/API/Window/postMessage
- https://www.tenable.com/plugins/was/113837
- https://akimbocore.com/article/html5-cross-domain-messaging-postmessage-vulnerabilities/
- https://hacktricks.wiki/en/pentesting-web/postmessage-vulnerabilities/index.html
- https://book.jorianwoltjer.com/web/client-side/cross-site-scripting-xss/postmessage-exploitation
- https://medium.com/@instatunnel/postmessage-vulnerabilities-when-cross-window-communication-goes-wrong-4c82a5e8da63
- https://www.intigriti.com/researchers/blog/hacking-tools/exploiting-postmessage-vulnerabilities
- https://jlajara.gitlab.io/Dom_XSS_PostMessage_2
---

# wildcard-postmessage: postMessage - Cross-Site Scripting

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SVDsBGg7k69Ox2QaSg5ca07RqKYMDHhmyLvWiX45s7tp4pZAMi9ShRYkvl4XHUsX8w8rsgE2RTRDbapa2w179Zo4bfBrnj4I5g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：wildcard postmessage
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

postMessage contains a cross-site scripting vulnerability. An attacker can execute arbitrary script and therefore steal cookie-based authentication credentials and launch other attacks.

## PoC

```yaml
id: wildcard-postmessage

info:
  name: postMessage - Cross-Site Scripting
  author: pdteam
  severity: unknown
  description: postMessage contains a cross-site scripting vulnerability. An attacker can execute arbitrary script and therefore steal cookie-based authentication credentials and launch other attacks.
  reference:
    - https://jlajara.gitlab.io/web/2020/06/12/Dom_XSS_PostMessage.html
    - https://payatu.com/blog/anubhav.singh/postmessage-vulnerabilities
    - https://developer.mozilla.org/en-US/docs/Web/API/Window/postMessage
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:C/C:L/I:L/A:N
    cvss-score: 7.2
    cwe-id: CWE-346
  metadata:
    max-request: 1
  tags: xss,postmessage,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers:
      - type: regex
        regex:
          - postMessage\([a-zA-Z]+,["']\*["']\)
# digest: 490a00463044022033f0057ace389213678cfdb790c3eecbdd29268e5063ddffec3a1e622d7b9ee002200152dad8b2d53a1e785a0bf39409f70cfb3e6326ca746e027801b7c089c5909c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wildcard-postmessage-postmessage-cross-site-scripting.yaml`](../../pocs/2025/2025_wildcard-postmessage-postmessage-cross-site-scripting.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/wildcard-postmessage.yaml
- https://medium.com/@spideyyy/understanding-window-postmessage-and-its-xss-risks-5a96bcd90428
- https://infosecwriteups.com/postmessage-misconfiguration-ai-prompt-injection-sandbox-escape-xss-data-exfiltration-d1d29821a2de
- https://github.com/excalidraw/excalidraw/issues/9651
- https://stackoverflow.com/questions/32703034/why-is-using-as-the-targetorigin-for-postmessage-a-security-risk
- https://cybercx.com/blog/postmessage-vulnerabilities/
- https://developer.mozilla.org/en-US/docs/Web/API/Window/postMessage
- https://www.tenable.com/plugins/was/113837
- https://akimbocore.com/article/html5-cross-domain-messaging-postmessage-vulnerabilities/
- https://hacktricks.wiki/en/pentesting-web/postmessage-vulnerabilities/index.html
- https://book.jorianwoltjer.com/web/client-side/cross-site-scripting-xss/postmessage-exploitation
- https://medium.com/@instatunnel/postmessage-vulnerabilities-when-cross-window-communication-goes-wrong-4c82a5e8da63
- https://www.intigriti.com/researchers/blog/hacking-tools/exploiting-postmessage-vulnerabilities
- https://jlajara.gitlab.io/Dom_XSS_PostMessage_2
