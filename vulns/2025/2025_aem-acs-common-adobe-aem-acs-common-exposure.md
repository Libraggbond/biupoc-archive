---
title: 'aem-acs-common: Adobe AEM ACS Common Exposure'
cve: ''
severity: 中危
type: ''
vendor: adobe
product: Adobe AEM ACS Common
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-acs-common.yaml
biupoc_url: https://poc.biu.life/ti/gcdcy-YNmBGiBDY-f1SQR1H-8doyC151k3ugwd2DH82evJm30u33i-np1lpfmS9xUL4o0Aa27w88zGzTXajzJN0d
references:
- https://adobe-consulting-services.github.io/acs-aem-commons/
- https://github.com/Adobe-Consulting-Services/acs-aem-commons
- https://github.com/Adobe-Consulting-Services/acs-aem-commons/releases
- https://central.sonatype.com/artifact/com.adobe.acs/acs-aem-commons
- https://mvnrepository.com/artifact/com.adobe.acs/acs-aem-commons
- https://aemcorner.com/an-overview-on-acs-aem-commons/
- https://www.tothenew.com/blog/extending-acs-aem-commons-reporting/
- https://suman-shekhar.medium.com/aem-acs-aem-commons-sort-reports-e56ac22fe49a
- https://experienceleaguecommunities.adobe.com/adobe-experience-manager-sites-8/acs-aem-commons-implementation-for-inhouse-aem-6-5-instance-227391
- https://adobe-consulting-services.github.io/acs-aem-commons/pages/releases/4-0-0.html
---

# aem-acs-common: Adobe AEM ACS Common Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gcdcy-YNmBGiBDY-f1SQR1H-8doyC151k3ugwd2DH82evJm30u33i-np1lpfmS9xUL4o0Aa27w88zGzTXajzJN0d) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Adobe AEM ACS Common
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Adobe AEM ACS Common pages exposed.

## PoC

```yaml
id: aem-acs-common

info:
  name: Adobe AEM ACS Common Exposure
  author: dhiyaneshDk
  severity: medium
  description: Adobe AEM ACS Common pages exposed.
  reference:
    - https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/aem2.txt
  classification:
    cpe: cpe:2.3:a:adobe:acs_aem_commons:*:*:*:*:*:*:*:*
  metadata:
    max-request: 4
    vendor: adobe
    product: acs_aem_commons
    shodan-query:
      - http.title:"AEM Sign In"
      - http.component:"Adobe Experience Manager"
  tags: misconfig,aem,adobe,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/etc/acs-commons/jcr-compare.html"
      - "{{BaseURL}}/etc/acs-commons/workflow-remover.html"
      - "{{BaseURL}}/etc/acs-commons/version-compare.html"
      - "{{BaseURL}}/etc/acs-commons/oak-index-manager.html"

    stop-at-first-match: true
    matchers:
      - type: word
        part: body
        words:
          - '<title>Version Compare | ACS AEM Commons</title>'
          - '<title>Oak Index Manager | ACS AEM Commons</title>'
          - '<title>JCR Compare | ACS AEM Commons</title>'
          - '<title>Workflow Remover | ACS AEM Commons</title>'
        condition: or
# digest: 4a0a0047304502205c297a0251257ccdbd997d14a86b2f34188df57a93f37f5c8a7f2c29136d04cf022100ec8263d1f1d01a729c8e8d2a394135070a2341b541406563a9af2576ab445123:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aem-acs-common-adobe-aem-acs-common-exposure.yaml`](../../pocs/2025/2025_aem-acs-common-adobe-aem-acs-common-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-acs-common.yaml
- https://adobe-consulting-services.github.io/acs-aem-commons/
- https://github.com/Adobe-Consulting-Services/acs-aem-commons
- https://github.com/Adobe-Consulting-Services/acs-aem-commons/releases
- https://central.sonatype.com/artifact/com.adobe.acs/acs-aem-commons
- https://mvnrepository.com/artifact/com.adobe.acs/acs-aem-commons
- https://aemcorner.com/an-overview-on-acs-aem-commons/
- https://www.tothenew.com/blog/extending-acs-aem-commons-reporting/
- https://suman-shekhar.medium.com/aem-acs-aem-commons-sort-reports-e56ac22fe49a
- https://experienceleaguecommunities.adobe.com/adobe-experience-manager-sites-8/acs-aem-commons-implementation-for-inhouse-aem-6-5-instance-227391
- https://adobe-consulting-services.github.io/acs-aem-commons/pages/releases/4-0-0.html
