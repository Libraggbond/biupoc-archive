---
title: 'lucee-unset-credentials: Lucee - Unset Credentials'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Lucee
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/lucee-unset-credentials.yaml
biupoc_url: https://poc.biu.life/ti/hds4Kwtfc2Su_DkISouHMwmkV9rtXtpIXuSRGJ8CEOOewwtfl2_0gzPNLXki5uKm_vAO65MZDKb1KeXRtw
references:
- https://www.tenable.com/plugins/was/115029
- https://www.tenable.com/plugins/was/release-notes/202511171010
- https://mygit.osfipin.com/release/145033776
- https://www.scribd.com/document/750003702/nykaa
- https://www.tenable.com/plugins/was/families/Web%20Applications
- https://dev.lucee.org/t/after-lucee-restart-all-lucee-web-contexts-use-server-admin-password/14720
- https://docs.lucee.org/recipes/admin-password.html
---

# lucee-unset-credentials: Lucee - Unset Credentials

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hds4Kwtfc2Su_DkISouHMwmkV9rtXtpIXuSRGJ8CEOOewwtfl2_0gzPNLXki5uKm_vAO65MZDKb1KeXRtw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Lucee
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Lucee admin panel has a first-time setup page which allows any user to set the administrator password.

## PoC

```yaml
id: lucee-unset-credentials

info:
  name: Lucee - Unset Credentials
  author: jpg0mez
  severity: high
  description: |
    The Lucee admin panel has a first-time setup page which allows any user to set the administrator password.
  reference:
    - https://luceeserver.atlassian.net/browse/LDEV-926
    - https://www.petefreitag.com/blog/lucee-admin-password-box/
  classification:
    cwe-id: CWE-798
  metadata:
    verified: true
    max-request: 2
    shodan-query: "html:\"Lucee\""
    fofa-query: "app=\"Lucee-Engine\""
  tags: lucee,default-login,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/lucee/admin/web.cfm"
      - "{{BaseURL}}/lucee/admin/server.cfm"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Lucee'
          - 'box">New Password</div>'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502202625ce9d0732f0a4f66e9820c84a60641bbb1c1db0017a46d2a970062ece1bdb022100bb62129470ae82b58890be84673ff8b1d4b63e695805c163a09ad37c419e6a8d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_lucee-unset-credentials-lucee-unset-credentials.yaml`](../../pocs/2025/2025_lucee-unset-credentials-lucee-unset-credentials.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/lucee-unset-credentials.yaml
- https://www.tenable.com/plugins/was/115029
- https://www.tenable.com/plugins/was/release-notes/202511171010
- https://mygit.osfipin.com/release/145033776
- https://www.scribd.com/document/750003702/nykaa
- https://www.tenable.com/plugins/was/families/Web%20Applications
- https://dev.lucee.org/t/after-lucee-restart-all-lucee-web-contexts-use-server-admin-password/14720
- https://docs.lucee.org/recipes/admin-password.html
