---
title: 'xss-uri-reflected: Reflected XSS'
cve: ''
severity: 低危
type: ''
vendor: ''
product: xss-uri-reflected
published: '2025-11-07'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/xss-uri-reflected.yaml
biupoc_url: https://poc.biu.life/ti/nNYcL-1D9-pYz5OLyos6rszz8GielBs4Ac9-Xv7ZMS9L2NSiO9HN4oIznPT-STAZ1g
references:
- https://portswigger.net/web-security/cross-site-scripting/reflected
- https://www.legitsecurity.com/aspm-knowledge-base/what-is-reflected-xss
- https://www.imperva.com/learn/application-security/reflected-xss-attacks/
- https://www.intigriti.com/researchers/blog/hacking-tools/hunting-for-reflected-xss-vulnerabilities
- https://www.invicti.com/blog/web-security/reflected-xss-attack
- https://brightsec.com/blog/reflected-xss/
- https://www.aptive.co.uk/blog/what-is-reflected-xss/
- https://owasp.org/www-community/attacks/xss/
- https://capec.mitre.org/data/definitions/591.html
- https://www.invicti.com/learn/reflected-xss-non-persistent-cross-site-scripting
---

# xss-uri-reflected: Reflected XSS

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nNYcL-1D9-pYz5OLyos6rszz8GielBs4Ac9-Xv7ZMS9L2NSiO9HN4oIznPT-STAZ1g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：xss-uri-reflected
- **收录日期**：2025-11-07
- **PoC 状态**：Public

## 描述

Reflected cross-site scripting vulnerability was discovered via generic testing. Manual testing is needed to verify exploitation.

## PoC

```yaml
id: xss-uri-reflected

info:
  name: Reflected XSS
  author: nadino,geeknik,matejsmycka
  severity: low
  description: |
    Reflected cross-site scripting vulnerability was discovered via generic testing. Manual testing is needed to verify exploitation.
  classification:
    cwe-id: CWE-79
  metadata:
    max-request: 1
  tags: xss,generic,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/a%22%3E%3Cinjectable%3E"
      - "{{BaseURL}}/a%27%3E%3Cinjectable%3E"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "\"><injectable>"
          - "'><injectable>"
        condition: or

      - type: word
        part: content_type
        words:
          - "text/html"

      - type: status
        status:
          - 200

      - type: word
        part: body
        condition: or
        words:
          - "<title>Access Denied</title>"
          - "You don't have permission to access"
        negative: true
# digest: 4a0a0047304502201fd22e8f19f1d75bc70167dd8b61ebfdfc0baaa910c6ea898aa2505c47c3fbc9022100a49d0084e5053012f8facecbde381d5a24988ca4027da3da3558262001971d39:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_xss-uri-reflected-reflected-xss.yaml`](../../pocs/2025/2025_xss-uri-reflected-reflected-xss.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/xss-uri-reflected.yaml
- https://portswigger.net/web-security/cross-site-scripting/reflected
- https://www.legitsecurity.com/aspm-knowledge-base/what-is-reflected-xss
- https://www.imperva.com/learn/application-security/reflected-xss-attacks/
- https://www.intigriti.com/researchers/blog/hacking-tools/hunting-for-reflected-xss-vulnerabilities
- https://www.invicti.com/blog/web-security/reflected-xss-attack
- https://brightsec.com/blog/reflected-xss/
- https://www.aptive.co.uk/blog/what-is-reflected-xss/
- https://owasp.org/www-community/attacks/xss/
- https://capec.mitre.org/data/definitions/591.html
- https://www.invicti.com/learn/reflected-xss-non-persistent-cross-site-scripting
