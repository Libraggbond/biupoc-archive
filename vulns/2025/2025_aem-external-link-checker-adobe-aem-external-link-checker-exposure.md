---
title: 'aem-external-link-checker: Adobe AEM External Link Checker Exposure'
cve: ''
severity: ''
type: ''
vendor: adobe
product: Adobe AEM
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-external-link-checker.yaml
biupoc_url: https://poc.biu.life/ti/yPbO-FH7h6fhjmhXwtDXaZLnKXh2elnwpUYJ5tAvqg_cTje01ZBqUzY680onOvZIX1pnmwzOI2uRcoxSIlXoOgtAt0pOsRQnU6WxSo02zpk
references:
- https://s4e.io/tools/adobe-aem-external-link-checker-exposure-scanner
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/sites/administering/operations/external-link-checker
- https://experienceleague.adobe.com/en/docs/experience-manager-cloud-service/content/operations/link-checker
- https://www.aemcq5tutorials.com/tutorials/aem-link-checker-comprehensive-guide/
- https://experienceleaguecommunities.adobe.com/adobe-experience-manager-sites-8/aem-link-checker-comprehensive-guide-143718
- https://blog.3sharecorp.com/customizing-link-checker-in-adobe-experience-manager-aem
- https://credera.com/insights/boost-seo-performance-improve-user-experience-aem-link-checker
- https://danklco.com/posts/2019-07-cq-linkchecker-attacks/
- https://github.com/0ang3el/aem-hacker
- https://experienceleaguecommunities.adobe.com/adobe-experience-manager-sites-8/aem-cloud-service-runtime-exclusion-of-external-links-from-link-checker-32401
---

# aem-external-link-checker: Adobe AEM External Link Checker Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yPbO-FH7h6fhjmhXwtDXaZLnKXh2elnwpUYJ5tAvqg_cTje01ZBqUzY680onOvZIX1pnmwzOI2uRcoxSIlXoOgtAt0pOsRQnU6WxSo02zpk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：Adobe AEM
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: aem-external-link-checker

info:
  name: Adobe AEM External Link Checker Exposure
  author: dhiyaneshDk
  severity: unknown
  reference:
    - https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/aem2.txt
  classification:
    cpe: cpe:2.3:a:adobe:acs_aem_commons:*:*:*:*:*:*:*:*
  metadata:
    max-request: 2
    vendor: adobe
    product: acs_aem_commons
    shodan-query:
      - http.title:"AEM Sign In"
      - http.component:"Adobe Experience Manager"
  tags: misconfig,aem,adobe,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/etc/linkchecker.html"
      - "{{BaseURL}}/var/linkchecker.html"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>External Link Checker</title>'

      - type: word
        part: header
        words:
          - text/html

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100842689b8c1312704ae357f885979b622dae52038c1ec14cdb5b4f8681eb3ff72022100ef3a0c33c07cf83c99cd92da584fa25224491a129f5fe581bdfdcc2b8a5a9ea9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aem-external-link-checker-adobe-aem-external-link-checker-exposure.yaml`](../../pocs/2025/2025_aem-external-link-checker-adobe-aem-external-link-checker-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-external-link-checker.yaml
- https://s4e.io/tools/adobe-aem-external-link-checker-exposure-scanner
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/sites/administering/operations/external-link-checker
- https://experienceleague.adobe.com/en/docs/experience-manager-cloud-service/content/operations/link-checker
- https://www.aemcq5tutorials.com/tutorials/aem-link-checker-comprehensive-guide/
- https://experienceleaguecommunities.adobe.com/adobe-experience-manager-sites-8/aem-link-checker-comprehensive-guide-143718
- https://blog.3sharecorp.com/customizing-link-checker-in-adobe-experience-manager-aem
- https://credera.com/insights/boost-seo-performance-improve-user-experience-aem-link-checker
- https://danklco.com/posts/2019-07-cq-linkchecker-attacks/
- https://github.com/0ang3el/aem-hacker
- https://experienceleaguecommunities.adobe.com/adobe-experience-manager-sites-8/aem-cloud-service-runtime-exclusion-of-external-links-from-link-checker-32401
