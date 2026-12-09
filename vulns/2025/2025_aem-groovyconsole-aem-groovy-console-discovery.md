---
title: 'aem-groovyconsole: AEM Groovy Console Discovery'
cve: ''
severity: 高危
type: ''
vendor: adobe
product: AEM Groovy Console
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-groovyconsole.yaml
biupoc_url: https://poc.biu.life/ti/uGypBFpg6jgI2CIF98a_JiVsnYG--AinEZyZIysx-7XLx3bECKLF3mfyUauUUz3CpbLMhwYezpEfe-r8MQoD
references:
- https://github.com/orbinson/aem-groovy-console
- https://github.com/CID15/aem-groovy-console
- https://github.com/icfnext/aem-groovy-console
- https://experienceleaguecommunities.adobe.com/adobe-experience-manager-sites-8/groovy-console-installation-on-aem-as-a-cloud-28846
- https://satyamblogs.medium.com/groovy-script-in-adobe-experience-manager-aem-d8071223627d
- https://www.tothenew.com/blog/getting-started-with-aem-groovy-console-exploring-aem-scripting-with-a-practical-example/
- https://lucanerlich.com/aem/groovy-console/
- https://plugins.jetbrains.com/plugin/10893-aem-groovy-console
- https://stackoverflow.com/questions/74960990/aem-cloud-how-do-you-install-groovy-console
- https://central.sonatype.com/artifact/be.orbinson.aem/aem-groovy-console/18.0.3
---

# aem-groovyconsole: AEM Groovy Console Discovery

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uGypBFpg6jgI2CIF98a_JiVsnYG--AinEZyZIysx-7XLx3bECKLF3mfyUauUUz3CpbLMhwYezpEfe-r8MQoD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：AEM Groovy Console
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

An Adobe Experience Manager Groovy console was discovered. This can possibly lead to remote code execution.

## PoC

```yaml
id: aem-groovyconsole

info:
  name: AEM Groovy Console Discovery
  author: Dheerajmadhukar
  severity: critical
  description: An Adobe Experience Manager Groovy console was discovered. This can possibly lead to remote code execution.
  reference:
    - https://hackerone.com/reports/672243
    - https://twitter.com/XHackerx007/status/1435139576314671105
  classification:
    cpe: cpe:2.3:a:adobe:experience_manager_cloud_service:*:*:*:*:*:*:*:*
  metadata:
    max-request: 2
    vendor: adobe
    product: experience_manager_cloud_service
    shodan-query: http.component:"Adobe Experience Manager"
  tags: aem,adobe,hackerone,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/groovyconsole"
      - "{{BaseURL}}/etc/groovyconsole.html"

    headers:
      Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9
      Accept-Language: en-US,en;q=0.9,hi;q=0.8
    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<title>Groovy Console</title>"
          - "Run Script"
          - "Groovy Web Console"
        part: body
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502205fe10cb80e5c9060c89739509147b69a02a0bccf6a6e1876c99b7c21e9b0e72e022100c6f2e8d435d928fcc1fab8589a45286368ffead120d745fb19f9e15c1b0316a5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aem-groovyconsole-aem-groovy-console-discovery.yaml`](../../pocs/2025/2025_aem-groovyconsole-aem-groovy-console-discovery.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-groovyconsole.yaml
- https://github.com/orbinson/aem-groovy-console
- https://github.com/CID15/aem-groovy-console
- https://github.com/icfnext/aem-groovy-console
- https://experienceleaguecommunities.adobe.com/adobe-experience-manager-sites-8/groovy-console-installation-on-aem-as-a-cloud-28846
- https://satyamblogs.medium.com/groovy-script-in-adobe-experience-manager-aem-d8071223627d
- https://www.tothenew.com/blog/getting-started-with-aem-groovy-console-exploring-aem-scripting-with-a-practical-example/
- https://lucanerlich.com/aem/groovy-console/
- https://plugins.jetbrains.com/plugin/10893-aem-groovy-console
- https://stackoverflow.com/questions/74960990/aem-cloud-how-do-you-install-groovy-console
- https://central.sonatype.com/artifact/be.orbinson.aem/aem-groovy-console/18.0.3
