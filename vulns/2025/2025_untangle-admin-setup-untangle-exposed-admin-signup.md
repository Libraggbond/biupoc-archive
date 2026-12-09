---
title: 'untangle-admin-setup: Untangle Exposed Admin Signup'
cve: ''
severity: 中危
type: ''
vendor: untangle
product: untangleadminsetup
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/untangle-admin-setup.yaml
biupoc_url: https://poc.biu.life/ti/h8IBEU66jYq1SXb0suPDmxp6vitYSHl_Mm2h8T1bP9Jz9pxSdi2D5SniyQi67W0r9eisoZ7c8TtVdJMrisTAhl1R3w
references:
- https://github.com/projectdiscovery/nuclei-templates/issues/7583
- https://www.scribd.com/document/750003702/nykaa
- https://mygit.osfipin.com/release/128888642
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/untangle-admin-setup.yaml
- https://support.edge.arista.com/hc/en-us/articles/360004404833-Restricting-access-to-NG-Firewall-s-admin-GUI
- https://forums.edge.arista.com/forum/ng-firewall/networking/34625-accessing-untangle-admin-on-port-443-externally
- https://wiki.edge.arista.com/index.php/User_Management
- https://support.edge.arista.com/hc/en-us/articles/200683738-I-just-inherited-an-NG-Firewall-server-what-should-I-do
---

# untangle-admin-setup: Untangle Exposed Admin Signup

> 数据来源：[BiuPoC](https://poc.biu.life/ti/h8IBEU66jYq1SXb0suPDmxp6vitYSHl_Mm2h8T1bP9Jz9pxSdi2D5SniyQi67W0r9eisoZ7c8TtVdJMrisTAhl1R3w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：untangleadminsetup
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Untangle Exposed Admin Signup is exposed publicly.

## PoC

```yaml
id: untangle-admin-setup

info:
  name: Untangle Exposed Admin Signup
  author: ritikchaddha
  severity: medium
  description: Untangle Exposed Admin Signup is exposed publicly.
  classification:
    cpe: cpe:2.3:a:untangle:ng_firewall:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: untangle
    product: ng_firewall
    shodan-query: title:"Setup Wizard" html:"untangle"
    fofa-query: title="Setup Wizard" && "untangle"
  tags: misconfig,untangle,admin,setup,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup/setup.do"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>Setup Wizard</title>'
          - 'java.untangle.com'
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100e8e454d5443af3a7d59ea4027eb2b2c05dc99a2e287cb90ae6634a48d199c76d022100b7592442ab5099ddb8a2e9d1224728eaded8a9cd6a63f9db648fd07476fd9da3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_untangle-admin-setup-untangle-exposed-admin-signup.yaml`](../../pocs/2025/2025_untangle-admin-setup-untangle-exposed-admin-signup.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/issues/7583
- https://www.scribd.com/document/750003702/nykaa
- https://mygit.osfipin.com/release/128888642
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/untangle-admin-setup.yaml
- https://support.edge.arista.com/hc/en-us/articles/360004404833-Restricting-access-to-NG-Firewall-s-admin-GUI
- https://forums.edge.arista.com/forum/ng-firewall/networking/34625-accessing-untangle-admin-on-port-443-externally
- https://wiki.edge.arista.com/index.php/User_Management
- https://support.edge.arista.com/hc/en-us/articles/200683738-I-just-inherited-an-NG-Firewall-server-what-should-I-do
