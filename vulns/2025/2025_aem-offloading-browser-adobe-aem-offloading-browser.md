---
title: 'aem-offloading-browser: Adobe AEM Offloading Browser'
cve: ''
severity: 中危
type: ''
vendor: adobe
product: Adobe AEM Offloading Browser
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-offloading-browser.yaml
biupoc_url: https://poc.biu.life/ti/kFc_BtZ688jKSRm6sy6lMZvrB_2VBxUf40CLAKU1wcqWSf2KFffk-Vx6Wpn3v6ZMC9yLGF8i_rqupi-r6aT3tw
references:
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/implementing/deploying/configuring/offloading
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/implementing/developing/platform/dev-offloading
- https://developer.adobe.com/experience-manager/reference-materials/6-5/javadoc/com/adobe/granite/offloading/api/package-summary.html
- https://github.com/AdobeDocs/experience-manager-64.en/blob/master/help/sites-administering/workflow-offloader.md
- https://experience-aem.blogspot.com/2015/06/aem-61-offloading-dam-upload-assets-workflow.html
- https://www.albinsblog.com/2019/06/how-to-setup-job-offloading-in-aem-asset-offloading.html
- https://experienceleaguecommunities.adobe.com/t5/adobe-experience-manager/offloader-aem-6-0-sp1/td-p/247944
- https://aem4beginner.blogspot.com/2020/03/aem-asset-off-loading.html
- https://github.com/AdobeDocs/experience-manager-64.en/blob/main/help/assets/assets-offloading-best-practices.md
---

# aem-offloading-browser: Adobe AEM Offloading Browser

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kFc_BtZ688jKSRm6sy6lMZvrB_2VBxUf40CLAKU1wcqWSf2KFffk-Vx6Wpn3v6ZMC9yLGF8i_rqupi-r6aT3tw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Adobe AEM Offloading Browser
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Adobe AEM Offloading Browser is exposed.

## PoC

```yaml
id: aem-offloading-browser

info:
  name: Adobe AEM Offloading Browser
  author: dhiyaneshDk
  severity: medium
  description: Adobe AEM Offloading Browser is exposed.
  reference:
    - https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/aem2.txt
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
      - "{{BaseURL}}/libs/granite/offloading/content/view.html"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'Offloading Browser'
          - '>CLUSTER</th>'
        condition: and

      - type: word
        part: header
        words:
          - text/html

      - type: status
        status:
          - 200
# digest: 4a0a00473045022065ebcb218f0deede4990dea65dacfd34052a4ce926df76980b8ef11edb45af1d022100b2bfda92af8b47afd406b7a329f284ee94bfd5bb99cda88f911409b0ded75297:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aem-offloading-browser-adobe-aem-offloading-browser.yaml`](../../pocs/2025/2025_aem-offloading-browser-adobe-aem-offloading-browser.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-offloading-browser.yaml
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/implementing/deploying/configuring/offloading
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/implementing/developing/platform/dev-offloading
- https://developer.adobe.com/experience-manager/reference-materials/6-5/javadoc/com/adobe/granite/offloading/api/package-summary.html
- https://github.com/AdobeDocs/experience-manager-64.en/blob/master/help/sites-administering/workflow-offloader.md
- https://experience-aem.blogspot.com/2015/06/aem-61-offloading-dam-upload-assets-workflow.html
- https://www.albinsblog.com/2019/06/how-to-setup-job-offloading-in-aem-asset-offloading.html
- https://experienceleaguecommunities.adobe.com/t5/adobe-experience-manager/offloader-aem-6-0-sp1/td-p/247944
- https://aem4beginner.blogspot.com/2020/03/aem-asset-off-loading.html
- https://github.com/AdobeDocs/experience-manager-64.en/blob/main/help/assets/assets-offloading-best-practices.md
