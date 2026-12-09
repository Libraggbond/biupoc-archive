---
title: 'aem-osgi-bundles: Adobe AEM Installed OSGI Bundles'
cve: ''
severity: 低危
type: ''
vendor: adobe
product: AEM OSGI Bundles
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-osgi-bundles.yaml
biupoc_url: https://poc.biu.life/ti/6Lz7Jx4CToxJVlCSTXJTtRV8XV303WtV_dwqgaPQ0NUVpw4IXJJbGE7doyyrQVJiUZkRZsdweJGWmYZMg6TAyVh3uAPwAA
references:
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/implementing/developing/bestpractices/osgi-bundles
- https://experienceleague.adobe.com/en/docs/experience-manager-learn/forms/creating-your-first-osgi-bundle/create-your-first-osgi-bundle
- https://www.aemtutorial.info/2014/06/aem-osgi-bundles.html
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/implementing/deploying/configuring/configuring-osgi
- https://aem4beginner.blogspot.com/p/osgi.html
- https://axamit.com/glossary/aem/aem-bundles/
- https://github.com/AdobeDocs/experience-manager-cloud-service.en/blob/main/help/implementing/deploying/configuring-osgi.md
- https://techinnovia.com/osgi-bundles/
- https://experienceleague.adobe.com/en/docs/experience-manager-learn/forms/creating-your-first-osgi-bundle/include-third-party-jars
- https://www.aemcq5tutorials.com/tag/osgi-bundles/
---

# aem-osgi-bundles: Adobe AEM Installed OSGI Bundles

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6Lz7Jx4CToxJVlCSTXJTtRV8XV303WtV_dwqgaPQ0NUVpw4IXJJbGE7doyyrQVJiUZkRZsdweJGWmYZMg6TAyVh3uAPwAA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：AEM OSGI Bundles
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Adobe AEM Installed OSGI Bundles leaked.

## PoC

```yaml
id: aem-osgi-bundles

info:
  name: Adobe AEM Installed OSGI Bundles
  author: dhiyaneshDk
  severity: low
  description: Adobe AEM Installed OSGI Bundles leaked.
  reference:
    - https://www.slideshare.net/0ang3el/hacking-aem-sites
  classification:
    cpe: cpe:2.3:a:adobe:acs_aem_commons:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    vendor: adobe
    product: acs_aem_commons
    shodan-query:
      - http.title:"AEM Sign In"
      - http.component:"Adobe Experience Manager"
  tags: misconfig,aem,adobe,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/bin.tidy.infinity.json"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"jcr:primaryType":'
          - '"jcr:uuid":'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a004630440220201e7d97b7a5bd0eb6d827853f22a1322d723a2da138165751e46bf73b78141302201171a9001af7d12a30bdafb37703a5b6c58e88c447e4235688376870678b398d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aem-osgi-bundles-adobe-aem-installed-osgi-bundles.yaml`](../../pocs/2025/2025_aem-osgi-bundles-adobe-aem-installed-osgi-bundles.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-osgi-bundles.yaml
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/implementing/developing/bestpractices/osgi-bundles
- https://experienceleague.adobe.com/en/docs/experience-manager-learn/forms/creating-your-first-osgi-bundle/create-your-first-osgi-bundle
- https://www.aemtutorial.info/2014/06/aem-osgi-bundles.html
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/implementing/deploying/configuring/configuring-osgi
- https://aem4beginner.blogspot.com/p/osgi.html
- https://axamit.com/glossary/aem/aem-bundles/
- https://github.com/AdobeDocs/experience-manager-cloud-service.en/blob/main/help/implementing/deploying/configuring-osgi.md
- https://techinnovia.com/osgi-bundles/
- https://experienceleague.adobe.com/en/docs/experience-manager-learn/forms/creating-your-first-osgi-bundle/include-third-party-jars
- https://www.aemcq5tutorials.com/tag/osgi-bundles/
