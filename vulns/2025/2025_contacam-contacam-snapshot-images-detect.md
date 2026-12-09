---
title: 'contacam: ContaCam Snapshot Images - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ContaCam
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/contacam.yaml
biupoc_url: https://poc.biu.life/ti/ReSzFWo8UBFLKReqywajDm7JbTGsFV7u8tc0AQWyOQrJ04r1p0ku26hzuAwzBmRmgXH6lbnhKYoUZBBXGR_2Yw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/contacam.yaml
- https://www.contaware.com/software/contacam.html
- https://www.contaware.com/help/manual-faqs/17-03-contacam-settings/100-camera-basic-settings.html
- https://www.contaware.com/help/manual-faqs/17-03-contacam-settings/103-camera-advanced-settings.html
- https://www.contaware.com/software/screenshots-demos.html
- https://contacam.informer.com/
- https://www.softpedia.com/get/Internet/WebCam/ContaCam.shtml
- https://community.spiceworks.com/t/how-to-use-contacam-as-a-free-security-camera-setup/1008734
---

# contacam: ContaCam Snapshot Images - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ReSzFWo8UBFLKReqywajDm7JbTGsFV7u8tc0AQWyOQrJ04r1p0ku26hzuAwzBmRmgXH6lbnhKYoUZBBXGR_2Yw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ContaCam
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ContaCam snapshot images were detected.

## PoC

```yaml
id: contacam

info:
  name: ContaCam Snapshot Images - Detect
  author: dhiyaneshDk
  severity: medium
  description: ContaCam snapshot images were detected.
  reference:
    - https://www.exploit-db.com/ghdb/6831
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: edb,iot,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>ContaCam</title>'
        part: body

      - type: status
        status:
          - 200
# digest: 4a0a0047304502205df2e2c94e82cb1a9974d746bcbd2859e430b0ae31e37c785eb17cd3432384fb022100ca67edb8e081be2905119df44755999e1f8e30e031fe59fee89ea61f8a5b4671:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_contacam-contacam-snapshot-images-detect.yaml`](../../pocs/2025/2025_contacam-contacam-snapshot-images-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/contacam.yaml
- https://www.contaware.com/software/contacam.html
- https://www.contaware.com/help/manual-faqs/17-03-contacam-settings/100-camera-basic-settings.html
- https://www.contaware.com/help/manual-faqs/17-03-contacam-settings/103-camera-advanced-settings.html
- https://www.contaware.com/software/screenshots-demos.html
- https://contacam.informer.com/
- https://www.softpedia.com/get/Internet/WebCam/ContaCam.shtml
- https://community.spiceworks.com/t/how-to-use-contacam-as-a-free-security-camera-setup/1008734
