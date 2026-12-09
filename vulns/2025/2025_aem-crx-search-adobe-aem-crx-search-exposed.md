---
title: 'aem-crx-search: Adobe AEM CRX Search Exposed'
cve: ''
severity: ''
type: ''
vendor: adobe
product: Adobe AEM CRX Search
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-crx-search.yaml
biupoc_url: https://poc.biu.life/ti/caZ1TuwnoQi-097MCgWqpm-Pk26hOgFDluSUfJ2gblndBhu7KrsOH_s5jGCUKJUTve2BvWERTw0BlzkJEfvtYZo
references:
- https://www.tenable.com/plugins/was/115055
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-crx-search.yaml
- https://s4e.io/tools/adobe-aem-crx-exposure-scanner
- https://www.tenable.com/plugins/was/families/Web%20Applications
- https://slcyber.io/research-center/finding-critical-bugs-in-adobe-experience-manager/
- https://medium.com/@husseinelturkey/how-i-found-unauthenticated-write-access-to-an-aem-instance-using-nuclei-de78706bd06b
- https://www.tarlogic.com/blog/pentesting-adobe-experience-manager-aem-applications/
- https://hacktricks.wiki/en/network-services-pentesting/pentesting-web/aem-adobe-experience-cloud.html
- https://github.com/vulnerabilitylabs/aem-hacker
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/sites/authoring/essentials/search
---

# aem-crx-search: Adobe AEM CRX Search Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/caZ1TuwnoQi-097MCgWqpm-Pk26hOgFDluSUfJ2gblndBhu7KrsOH_s5jGCUKJUTve2BvWERTw0BlzkJEfvtYZo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：Adobe AEM CRX Search
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: aem-crx-search

info:
  name: Adobe AEM CRX Search Exposed
  author: dhiyaneshDk
  severity: unknown
  reference:
    - https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/aem2.txt
  classification:
    cpe: cpe:2.3:a:adobe:acs_aem_commons:*:*:*:*:*:*:*:*
  metadata:
    max-request: 3
    vendor: adobe
    product: acs_aem_commons
    shodan-query:
      - http.title:"AEM Sign In"
      - http.component:"Adobe Experience Manager"
  tags: misconfig,aem,adobe,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/crx/explorer/ui/search.jsp"
      - "{{BaseURL}}/crx/explorer/ui/search.jsp?Path=&amp;Query="
      - "{{BaseURL}}/crx/explorer/ui/search.jsp?Path=&Query="

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>Search</title>'
          - '"/crx/explorer/ui/";'
        condition: and

      - type: word
        part: header
        words:
          - text/html

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100ab76d7ad67c9c3a469884f40fcbace45477436276d0bc89aa5abf57618b250a8022100e4318386cfa1354550b6279b6a3e811a15275ba0ca866f0c979ac39dcfaabb6f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aem-crx-search-adobe-aem-crx-search-exposed.yaml`](../../pocs/2025/2025_aem-crx-search-adobe-aem-crx-search-exposed.yaml)


## 参考链接

- https://www.tenable.com/plugins/was/115055
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-crx-search.yaml
- https://s4e.io/tools/adobe-aem-crx-exposure-scanner
- https://www.tenable.com/plugins/was/families/Web%20Applications
- https://slcyber.io/research-center/finding-critical-bugs-in-adobe-experience-manager/
- https://medium.com/@husseinelturkey/how-i-found-unauthenticated-write-access-to-an-aem-instance-using-nuclei-de78706bd06b
- https://www.tarlogic.com/blog/pentesting-adobe-experience-manager-aem-applications/
- https://hacktricks.wiki/en/network-services-pentesting/pentesting-web/aem-adobe-experience-cloud.html
- https://github.com/vulnerabilitylabs/aem-hacker
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/sites/authoring/essentials/search
