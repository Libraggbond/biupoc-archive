---
title: 'aem-bulkeditor: AEM BulkEditor'
cve: ''
severity: ''
type: ''
vendor: adobe
product: aem-bulkeditor
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-bulkeditor.yaml
biupoc_url: https://poc.biu.life/ti/kjewOTQJANODSrNbR_0GnjLknBUxHWghHya-vVBksASKzts45IGBFbfy6UTl5p4OIg
references:
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/sites/administering/operations/bulk-editor
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/implementing/developing/platform/dev-bulk-editor
- https://www.linkedin.com/pulse/aem-bulk-editor-ashish-mishra
- https://www.youtube.com/watch?v=DVWqAD842ac
- https://www.dlighthouse.co/2018/11/using-aem-bulk-editor.html
- https://stackoverflow.com/questions/54760358/aem-6-0-bulk-editor-query-paramaters-to-get-all-the-damassets-images-from
- https://experienceleague.adobe.com/en/docs/experience-manager-cloud-service/content/implementing/configuring-and-extending/bulk-editor
- https://www.aemguide.in/2016/06/bulk-editor-in-aem.html
- https://www.tothenew.com/blog/aemcq5-6-bulk-editor-extension-part-1/
- https://www.argildx.us/innovation/bulk-editor-extension-for-aem/
- https://aem6solutions.blogspot.com/2016/08/bulk-editor-searching-pages-based-on.html
- https://sumanthlive.wordpress.com/2016/07/14/bulk-editor-in-aem/
- https://aem4beginner.blogspot.com/2020/04/bulk-editor-in-aem.html
- https://experienceleaguecommunities.adobe.com/adobe-experience-manager-sites-8/aem-bulkeditor-tool-41155
- https://github.com/drginm/aem-bulk-changes-examples
- https://stackoverflow.com/questions/33886491/how-to-query-specific-properties-on-aems-bulk-editor
---

# aem-bulkeditor: AEM BulkEditor

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kjewOTQJANODSrNbR_0GnjLknBUxHWghHya-vVBksASKzts45IGBFbfy6UTl5p4OIg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：aem-bulkeditor
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: aem-bulkeditor

info:
  name: AEM BulkEditor
  author: DhiyaneshDK
  severity: unknown
  reference:
    - https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/aem2.txt
  classification:
    cpe: cpe:2.3:a:adobe:experience_manager:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    vendor: adobe
    product: experience_manager
    shodan-query:
      - http.title:"AEM Sign In"
      - http.component:"Adobe Experience Manager"
  tags: misconfig,aem,adobe,editor,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/etc/importers/bulkeditor.html"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>AEM BulkEditor</title>'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100ad333103c38d089bba057c1fba3d73145d34a6d3e2d770d7f3dffde72a632a3a022100a0b1dddbc1ac95da513d460ddfb1162bee926f72e46b5bc27d79885429aa31c1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aem-bulkeditor-aem-bulkeditor.yaml`](../../pocs/2025/2025_aem-bulkeditor-aem-bulkeditor.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-bulkeditor.yaml
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/sites/administering/operations/bulk-editor
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/implementing/developing/platform/dev-bulk-editor
- https://www.linkedin.com/pulse/aem-bulk-editor-ashish-mishra
- https://www.youtube.com/watch?v=DVWqAD842ac
- https://www.dlighthouse.co/2018/11/using-aem-bulk-editor.html
- https://stackoverflow.com/questions/54760358/aem-6-0-bulk-editor-query-paramaters-to-get-all-the-damassets-images-from
- https://experienceleague.adobe.com/en/docs/experience-manager-cloud-service/content/implementing/configuring-and-extending/bulk-editor
- https://www.aemguide.in/2016/06/bulk-editor-in-aem.html
- https://www.tothenew.com/blog/aemcq5-6-bulk-editor-extension-part-1/
- https://www.argildx.us/innovation/bulk-editor-extension-for-aem/
- https://aem6solutions.blogspot.com/2016/08/bulk-editor-searching-pages-based-on.html
- https://sumanthlive.wordpress.com/2016/07/14/bulk-editor-in-aem/
- https://aem4beginner.blogspot.com/2020/04/bulk-editor-in-aem.html
- https://experienceleaguecommunities.adobe.com/adobe-experience-manager-sites-8/aem-bulkeditor-tool-41155
- https://github.com/drginm/aem-bulk-changes-examples
- https://stackoverflow.com/questions/33886491/how-to-query-specific-properties-on-aems-bulk-editor
