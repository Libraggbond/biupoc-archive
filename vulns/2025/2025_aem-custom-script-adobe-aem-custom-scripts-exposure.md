---
title: 'aem-custom-script: Adobe AEM Custom Scripts Exposure'
cve: ''
severity: ''
type: ''
vendor: adobe
product: Adobe AEM
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-custom-script.yaml
biupoc_url: https://poc.biu.life/ti/U_Uk_ZiivZo8hHt2p6WsTh-KDPshjL3VJvTVjTKAVYV4SzropAYfa3qDPmVTFCbzBSfkKRZCsSyZze_y3x8Efz3hADNz
references:
- https://s4e.io/tools/adobe-aem-custom-scripts-exposure-scanner
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://www.slideshare.net/0ang3el/hacking-aem-sites
- https://github.com/vulnerabilitylabs/aem-hacker
---

# aem-custom-script: Adobe AEM Custom Scripts Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U_Uk_ZiivZo8hHt2p6WsTh-KDPshjL3VJvTVjTKAVYV4SzropAYfa3qDPmVTFCbzBSfkKRZCsSyZze_y3x8Efz3hADNz) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：Adobe AEM
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: aem-custom-script

info:
  name: Adobe AEM Custom Scripts Exposure
  author: DhiyaneshDK
  severity: unknown
  reference:
    - https://www.slideshare.net/0ang3el/hacking-aem-sites
  classification:
    cpe: cpe:2.3:a:adobe:experience_manager:*:*:*:*:*:*:*:*
  metadata:
    max-request: 2
    vendor: adobe
    product: experience_manager
    shodan-query:
      - http.title:"AEM Sign In"
      - http.component:"Adobe Experience Manager"
  tags: misconfig,aem,adobe,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/apps.tidy.infinity.json"
      - "{{BaseURL}}{{path}}"

    iterate-all: true

    extractors:
      - type: json
        part: body
        name: path
        json:
          - '.[]'
        internal: true
    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"jcr:primaryType":'
          - '"jcr:createdBy":'
        condition: and

      - type: word
        part: header
        words:
          - application/json

      - type: status
        status:
          - 200
# digest: 4a0a0047304502203629462ee3143ba9b2854bbcc5389d0bc5b4498d48836e551638a25557a403460221008cb6affcb5267313535ff6b3018fbd150ece2c06d9a87ae0f2f67d5ad234a39e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aem-custom-script-adobe-aem-custom-scripts-exposure.yaml`](../../pocs/2025/2025_aem-custom-script-adobe-aem-custom-scripts-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-custom-script.yaml
- https://s4e.io/tools/adobe-aem-custom-scripts-exposure-scanner
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://www.slideshare.net/0ang3el/hacking-aem-sites
- https://github.com/vulnerabilitylabs/aem-hacker
