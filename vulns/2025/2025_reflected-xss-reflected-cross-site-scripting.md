---
title: 'reflected-xss: Reflected Cross-Site Scripting'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Reflected XSS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/dast/vulnerabilities/xss/reflected-xss.yaml
biupoc_url: https://poc.biu.life/ti/U4tkjqEw4KgxHHce8v9WHVyYrToiNIXAxLGbs2BmKKB1ReVlhu3zjJEvS5z_Ztk_TytayvnW8D3sRvWnFhg
references:
- https://portswigger.net/web-security/cross-site-scripting/reflected
- https://owasp.org/www-community/attacks/xss/
- https://brightsec.com/blog/reflected-xss/
- https://www.invicti.com/learn/reflected-xss-non-persistent-cross-site-scripting
- https://owasp.org/www-community/Types_of_Cross-Site_Scripting
- https://www.imperva.com/learn/application-security/reflected-xss-attacks/
- https://www.geeksforgeeks.org/ethical-hacking/reflected-xss-vulnerability-in-depth/
- https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/XSS
- https://www.legitsecurity.com/aspm-knowledge-base/what-is-reflected-xss
- https://www.fortinet.com/resources/cyberglossary/cross-site-scripting
---

# reflected-xss: Reflected Cross-Site Scripting

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U4tkjqEw4KgxHHce8v9WHVyYrToiNIXAxLGbs2BmKKB1ReVlhu3zjJEvS5z_Ztk_TytayvnW8D3sRvWnFhg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Reflected XSS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: reflected-xss

info:
  name: Reflected Cross-Site Scripting
  author: pdteam,0xKayala,AmirHossein Raeisi
  severity: medium
  metadata:
    max-request: 1
  tags: xss,rxss,dast,vuln

variables:
  first: "{{rand_int(10000, 99999)}}"

http:
  - pre-condition:
      - type: dsl
        dsl:
          - 'method == "GET"'

    payloads:
      reflection:
        - "'\"><{{first}}>"

    fuzzing:
      - part: query
        type: postfix
        mode: single
        fuzz:
          - "{{reflection}}"

      - part: path
        type: postfix
        mode: single
        fuzz:
          - "{{reflection}}"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "{{reflection}}"

      - type: word
        part: content_type
        words:
          - "text/html"
# digest: 4b0a00483046022100bf20f268b32c7daccedce1eb8b5beb2674ded85bb13a890ce443427a31e1ff56022100e4644cb486993488b6c838232c9112de2b50c4d5cb3df6d90d7d8a189944c8de:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_reflected-xss-reflected-cross-site-scripting.yaml`](../../pocs/2025/2025_reflected-xss-reflected-cross-site-scripting.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/dast/vulnerabilities/xss/reflected-xss.yaml
- https://portswigger.net/web-security/cross-site-scripting/reflected
- https://owasp.org/www-community/attacks/xss/
- https://brightsec.com/blog/reflected-xss/
- https://www.invicti.com/learn/reflected-xss-non-persistent-cross-site-scripting
- https://owasp.org/www-community/Types_of_Cross-Site_Scripting
- https://www.imperva.com/learn/application-security/reflected-xss-attacks/
- https://www.geeksforgeeks.org/ethical-hacking/reflected-xss-vulnerability-in-depth/
- https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/XSS
- https://www.legitsecurity.com/aspm-knowledge-base/what-is-reflected-xss
- https://www.fortinet.com/resources/cyberglossary/cross-site-scripting
