---
title: 'aem-explorer-nodetypes: Adobe AEM Explorer NodeTypes Exposure'
cve: ''
severity: 高危
type: ''
vendor: adobe
product: Adobe AEM
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-explorer-nodetypes.yaml
biupoc_url: https://poc.biu.life/ti/u4EZTMeWmdCaZk9J0SP1-xFxNIXppmU2hO4F7jrxljiQNQhnUk1x7DFxuS4yMWsIVvS978U0h7c2X80m0X7ZBfbPanSV2MSwBeI
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/adobe/aem-explorer-nodetypes.yaml
- https://x.com/DhiyaneshDK/status/1565785561222512641
- https://www.scribd.com/document/750003702/nykaa
- https://experienceleague.adobe.com/en/docs/experience-manager-cloud-service/content/implementing/developing/full-stack/node-types
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/implementing/developing/platform/custom-nodetypes
- https://medium.com/@husseinelturkey/how-i-found-unauthenticated-write-access-to-an-aem-instance-using-nuclei-de78706bd06b
---

# aem-explorer-nodetypes: Adobe AEM Explorer NodeTypes Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/u4EZTMeWmdCaZk9J0SP1-xFxNIXppmU2hO4F7jrxljiQNQhnUk1x7DFxuS4yMWsIVvS978U0h7c2X80m0X7ZBfbPanSV2MSwBeI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Adobe AEM
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Adobe AEM Explorer NodeTypes is exposed.

## PoC

```yaml
id: aem-explorer-nodetypes

info:
  name: Adobe AEM Explorer NodeTypes Exposure
  author: dhiyaneshDk
  severity: high
  description: Adobe AEM Explorer NodeTypes is exposed.
  reference:
    - https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/aem2.txt
  classification:
    cpe: cpe:2.3:a:adobe:experience_manager_cloud_service:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    vendor: adobe
    product: experience_manager_cloud_service
    shodan-query:
      - http.title:"AEM Sign In"
      - http.component:"Adobe Experience Manager"
  tags: misconfig,aem,adobe,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/crx/explorer/nodetypes/index.jsp"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'nodetypeadmin'
          - 'Registered Node Types'
        condition: and

      - type: word
        part: header
        words:
          - text/html

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100e4ecdb1a45d78f8e340e37b82ee4440a62b472ecd68e0d5b34ddf980312fb191022059faca8af5b1b5cd9f739684bc5fa81d7d70303862de95d8f0a9f62ba4e427dc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aem-explorer-nodetypes-adobe-aem-explorer-nodetypes-exposure.yaml`](../../pocs/2025/2025_aem-explorer-nodetypes-adobe-aem-explorer-nodetypes-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-explorer-nodetypes.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/adobe/aem-explorer-nodetypes.yaml
- https://x.com/DhiyaneshDK/status/1565785561222512641
- https://www.scribd.com/document/750003702/nykaa
- https://experienceleague.adobe.com/en/docs/experience-manager-cloud-service/content/implementing/developing/full-stack/node-types
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/implementing/developing/platform/custom-nodetypes
- https://medium.com/@husseinelturkey/how-i-found-unauthenticated-write-access-to-an-aem-instance-using-nuclei-de78706bd06b
