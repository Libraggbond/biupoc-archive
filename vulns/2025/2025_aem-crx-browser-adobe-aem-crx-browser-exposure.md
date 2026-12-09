---
title: 'aem-crx-browser: Adobe AEM CRX Browser Exposure'
cve: ''
severity: ''
type: ''
vendor: adobe
product: Adobe AEM CRX Browser
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-crx-browser.yaml
biupoc_url: https://poc.biu.life/ti/nfypMIdhanGjrWXZske5jhpQfflTZkX1TsA8_JZp_gQ7aCI7C1CxVz0aNZzzs55QFQv_6eswNv-CZ2DwG5UysXS90Q
references:
- https://s4e.io/tools/adobe-aem-crx-browser-exposure-scanner
- https://experienceleaguecommunities.adobe.com/adobe-experience-manager-sites-8/aem-publish-block-access-to-crx-23711
- https://medium.com/@husseinelturkey/how-i-found-unauthenticated-write-access-to-an-aem-instance-using-nuclei-de78706bd06b
- https://www.tarlogic.com/blog/pentesting-adobe-experience-manager-aem-applications/
- https://www.tenable.com/plugins/was/115055
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-crx-search.yaml
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/security/security-checklist
- https://www.tenable.com/plugins/was/115060
- https://4thoughtmarketing.com/wp-content/uploads/2023/07/Detectify_Coverage_July_2018.pdf
---

# aem-crx-browser: Adobe AEM CRX Browser Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nfypMIdhanGjrWXZske5jhpQfflTZkX1TsA8_JZp_gQ7aCI7C1CxVz0aNZzzs55QFQv_6eswNv-CZ2DwG5UysXS90Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：Adobe AEM CRX Browser
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: aem-crx-browser

info:
  name: Adobe AEM CRX Browser Exposure
  author: dhiyaneshDk
  severity: unknown
  reference:
    - https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/aem2.txt
  metadata:
    max-request: 1
    shodan-query:
      - http.title:"AEM Sign In"
      - http.component:"Adobe Experience Manager"
  tags: misconfig,aem,adobe,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/crx/explorer/browser/index.jsp"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>Content Explorer - UserID: anonymous | Workspace: crx.default</title>'

      - type: word
        part: header
        words:
          - text/html

      - type: status
        status:
          - 200
# digest: 490a00463044022058a5ef73245eae4e86e7581aa40c1675ae298d8ae767a39f902d3a78ed913ee4022051580096ebe858b5580d99f3d7c1255e86e415ed5894fcc3c37f260cd506c193:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aem-crx-browser-adobe-aem-crx-browser-exposure.yaml`](../../pocs/2025/2025_aem-crx-browser-adobe-aem-crx-browser-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-crx-browser.yaml
- https://s4e.io/tools/adobe-aem-crx-browser-exposure-scanner
- https://experienceleaguecommunities.adobe.com/adobe-experience-manager-sites-8/aem-publish-block-access-to-crx-23711
- https://medium.com/@husseinelturkey/how-i-found-unauthenticated-write-access-to-an-aem-instance-using-nuclei-de78706bd06b
- https://www.tarlogic.com/blog/pentesting-adobe-experience-manager-aem-applications/
- https://www.tenable.com/plugins/was/115055
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-crx-search.yaml
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/security/security-checklist
- https://www.tenable.com/plugins/was/115060
- https://4thoughtmarketing.com/wp-content/uploads/2023/07/Detectify_Coverage_July_2018.pdf
