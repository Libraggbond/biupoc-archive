---
title: 'phoenix-contact-charx-multiple-vulnerabilities: Phoenix Contact CHARX SEC-3XXX AC Controller < 1.7.3 - Multiple Vulnerabilities'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Phoenix Contact CHARX
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/phoenix-contact/phoenix-contact-charx-multiple-vulnerabilities.yaml
biupoc_url: https://poc.biu.life/ti/C6jhcFt4RCcEcznTBpb8N9eK0I1P717lcNq3EZGEXgjyVx_IUhsnTga14t0XPMLkawn1tCU1oIq1K4OcOsPVqt4AswOGNVCPceYCYk1XrmGd1vuyVe7Z9OiwNDBP0FiZbe49srURjthfDVJrGpM0iahWXFg1dxLtvKJG
references:
- https://certvde.com/en/advisories/VDE-2025-019
- https://assets.phoenixcontact.com/file/95c64b2c-4f3a-40c0-8439-31aa1f770e16/media/original?pcsa-2025-00002_vde-2025-019.pdf
- https://assets.phoenixcontact.com/file/8d9425c7-451b-48b7-9251-c67b40e255a9/media/original?pcsa-2025-00001_vde-2025-014.pdf
- https://www.runzero.com/blog/phoenix-contact/
- https://certvde.com/en/advisories/VDE-2025-014
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/vulnerabilities/phoenix-contact/phoenix-contact-charx-multiple-vulnerabilities.yaml
- https://securityonline.info/critical-flaws-in-phoenix-contact-ev-charging-controllers-expose-infrastructure-to-remote-code-execution-and-unauthorized-access/
- https://assets.phoenixcontact.com/file/1cfbd8d9-5576-4429-b310-1f54b95b6975/media/original?pcsa-2025-00015_vde-2025-074.pdf
- https://www.phoenixcontact.com/en-pc/service-and-support/psirt
---

# phoenix-contact-charx-multiple-vulnerabilities: Phoenix Contact CHARX SEC-3XXX AC Controller < 1.7.3 - Multiple Vulnerabilities

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C6jhcFt4RCcEcznTBpb8N9eK0I1P717lcNq3EZGEXgjyVx_IUhsnTga14t0XPMLkawn1tCU1oIq1K4OcOsPVqt4AswOGNVCPceYCYk1XrmGd1vuyVe7Z9OiwNDBP0FiZbe49srURjthfDVJrGpM0iahWXFg1dxLtvKJG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Phoenix Contact CHARX
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Multiple vulnerabilities exist in Phoenix Contact CHARX SEC-3XXX AC Controller versions prior to 1.7.3. Successful exploitation may allow attackers to bypass authentication, disclose sensitive information, or execute arbitrary code.

## PoC

```yaml
id: phoenix-contact-charx-multiple-vulnerabilities

info:
  name: Phoenix Contact CHARX SEC-3XXX AC Controller < 1.7.3 - Multiple Vulnerabilities
  author: inokii
  severity: critical
  description: |
    Multiple vulnerabilities exist in Phoenix Contact CHARX SEC-3XXX AC Controller versions prior to 1.7.3. Successful exploitation may allow attackers to bypass authentication, disclose sensitive information, or execute arbitrary code.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Phoenix Contact - CHARX"
  tags: phoenix-contact,charx,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/v1.0/web/retained-data"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "charging_controllers", "system")'
        condition: and

    extractors:
      - type: json
        part: body
        name: is_vulnerable_version
        json:
          - '.charging_controllers | .[].info._v_.firmware_version | capture("V(?<version>\\d+(?:\\.\\d+)*)"; "i") | .version | split(".") | map(tonumber) | if . < ("1.7.3" | split(".") | map(tonumber)) then true else false end'
# digest: 4b0a004830460221008db63ed75e49f5ec58b610116e167c1e081dad122c3a0f6d8fe058cacbc770c0022100844093b5961151af28508addea5df0ab3c285dcc53a69224fb7c6f1372f4251a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_phoenix-contact-charx-multiple-vulnerabilities-phoenix-contact-charx-sec-3xxx-ac-controlle.yaml`](../../pocs/2025/2025_phoenix-contact-charx-multiple-vulnerabilities-phoenix-contact-charx-sec-3xxx-ac-controlle.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/phoenix-contact/phoenix-contact-charx-multiple-vulnerabilities.yaml
- https://certvde.com/en/advisories/VDE-2025-019
- https://assets.phoenixcontact.com/file/95c64b2c-4f3a-40c0-8439-31aa1f770e16/media/original?pcsa-2025-00002_vde-2025-019.pdf
- https://assets.phoenixcontact.com/file/8d9425c7-451b-48b7-9251-c67b40e255a9/media/original?pcsa-2025-00001_vde-2025-014.pdf
- https://www.runzero.com/blog/phoenix-contact/
- https://certvde.com/en/advisories/VDE-2025-014
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/vulnerabilities/phoenix-contact/phoenix-contact-charx-multiple-vulnerabilities.yaml
- https://securityonline.info/critical-flaws-in-phoenix-contact-ev-charging-controllers-expose-infrastructure-to-remote-code-execution-and-unauthorized-access/
- https://assets.phoenixcontact.com/file/1cfbd8d9-5576-4429-b310-1f54b95b6975/media/original?pcsa-2025-00015_vde-2025-074.pdf
- https://www.phoenixcontact.com/en-pc/service-and-support/psirt
