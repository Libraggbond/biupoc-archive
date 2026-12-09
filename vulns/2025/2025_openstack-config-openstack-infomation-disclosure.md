---
title: 'openstack-config: Openstack - Infomation Disclosure'
cve: ''
severity: 低危
type: ''
vendor: openstack
product: Openstack
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/openstack-config.yaml
biupoc_url: https://poc.biu.life/ti/fYEeywfu2rlkb-GttmQikGGl7qjLrLeb_LpGfyyHQF93PhjNUDTYBsWdPT6bhaAFI3eN40vBbpCCWNtZ3ebQ5K9JFVS_
references:
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.openstack.org/security-guide/
- https://www.sentinelone.com/vulnerability-database/cve-2023-2088/
- https://docs.openstack.org/python-openstackclient/pike/configuration/index.html
---

# openstack-config: Openstack - Infomation Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fYEeywfu2rlkb-GttmQikGGl7qjLrLeb_LpGfyyHQF93PhjNUDTYBsWdPT6bhaAFI3eN40vBbpCCWNtZ3ebQ5K9JFVS_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Openstack
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Openstack exposing Configuration or settings related to the Swift object storage system.

## PoC

```yaml
id: openstack-config

info:
  name: Openstack - Infomation Disclosure
  author: MayankPandey01
  severity: low
  description: |
    Openstack exposing Configuration or settings related to the Swift object storage system.
  reference:
    - https://docs.openstack.org/python-cloudkittyclient/stein/api_reference/info.html
  classification:
    cpe: cpe:2.3:a:openstack:swift:*:*:*:*:*:*:*:*
  metadata:
    max-request: 2
    vendor: openstack
    product: swift
    shodan-query: http.favicon.hash:786533217
  tags: exposure,misconfig,openstack,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/info"
      - "{{BaseURL}}/v1/info"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '{"formpost"'
          - '"bulk_'
        condition: and

      - type: word
        part: header
        words:
          - 'application/json'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100ac0d6d5d548fb27272fdeec226c19c20b878f2533ee559311868a61bd1e72529022100f3c3d1e3b8d347a5a09986edd9de16155d1abff5895c5943b11695287ba002dd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_openstack-config-openstack-infomation-disclosure.yaml`](../../pocs/2025/2025_openstack-config-openstack-infomation-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/openstack-config.yaml
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.openstack.org/security-guide/
- https://www.sentinelone.com/vulnerability-database/cve-2023-2088/
- https://docs.openstack.org/python-openstackclient/pike/configuration/index.html
