---
title: 'nsq-admin-panel: NSQ Admin Panel - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: NSQ Admin Panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/nsq-admin-panel.yaml
biupoc_url: https://poc.biu.life/ti/Iuxt7cyqV6ATQm1oToJtat_HXtM8BC7G_Lnm9Ms0gCZwGD4uSh_BQV-ENxulTlFwlmyyrcFvAV5-Z7yX
references:
- https://nsq.io/components/nsqadmin.html
- https://s4e.io/tools/nsq-panel-detection-scanner
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/nsq-admin-panel.yaml
- https://github.com/nsqio/nsq
- https://nsq.io/
- https://dev.to/vguleaev/nsq-tutorial-build-a-simple-message-queue-using-nsq-43eh
- https://nuclei-templates.com/vulnerability/dast/
---

# nsq-admin-panel: NSQ Admin Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Iuxt7cyqV6ATQm1oToJtat_HXtM8BC7G_Lnm9Ms0gCZwGD4uSh_BQV-ENxulTlFwlmyyrcFvAV5-Z7yX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：NSQ Admin Panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

NSQ admin panel was detected.

## PoC

```yaml
id: nsq-admin-panel

info:
  name: NSQ Admin Panel - Detect
  author: random-robbie
  severity: medium
  description: NSQ admin panel was detected.
  reference:
    - https://nsq.io/components/nsqd.html
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:L/A:N
    cvss-score: 6.5
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"nsqadmin"
  tags: nsq,admin,panel,exposure,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>nsqadmin</title>'

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - "nsqadmin/v([0-9.]+)"
# digest: 490a00463044022010fe0abada44296601eff856073ed634b9eebde08a41deb3b5f54f70eab1aebd02202576e5159f9c6eb5fa513ebff56a5fc475d6e091bc5fb3b6fddcac22839e6ca2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_nsq-admin-panel-nsq-admin-panel-detect.yaml`](../../pocs/2025/2025_nsq-admin-panel-nsq-admin-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/nsq-admin-panel.yaml
- https://nsq.io/components/nsqadmin.html
- https://s4e.io/tools/nsq-panel-detection-scanner
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/nsq-admin-panel.yaml
- https://github.com/nsqio/nsq
- https://nsq.io/
- https://dev.to/vguleaev/nsq-tutorial-build-a-simple-message-queue-using-nsq-43eh
- https://nuclei-templates.com/vulnerability/dast/
