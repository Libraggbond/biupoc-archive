---
title: 'aem-crx-namespace: Adobe AEM CRX Namespace Editor Exposure'
cve: ''
severity: 低危
type: ''
vendor: adobe
product: Adobe AEM CRX Namespace
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-crx-namespace.yaml
biupoc_url: https://poc.biu.life/ti/Qo74_S_Vi42YGQ0QZZ16JlKgbpo1V8HF2PLLwUpfzf-ycxh-FwKqsAj-Pl1NA00k1aCqUQSQsqQVR_jEN1rR6HJEXfiUK9DUrhJImg
references:
- https://www.tenable.com/plugins/was/115052
- https://s4e.io/tools/adobe-aem-crx-namespace-editor-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-crx-namespace.yaml
- https://medium.com/@husseinelturkey/how-i-found-unauthenticated-write-access-to-an-aem-instance-using-nuclei-de78706bd06b
- https://experienceleaguecommunities.adobe.com/t5/adobe-experience-manager/creating-new-namespaces-and-mixins/m-p/674843
- https://techrevel.blog/2020/01/23/aem-custom-namespace/
- https://aemconcepts.com/home/custom-namespace-in-aem/
- https://aem4beginner.blogspot.com/2020/04/how-to-add-custom-namespace-in-crx.html
- https://experienceleague.adobe.com/en/docs/experience-manager-learn/cloud-service/developing/advanced/custom-namespaces
---

# aem-crx-namespace: Adobe AEM CRX Namespace Editor Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Qo74_S_Vi42YGQ0QZZ16JlKgbpo1V8HF2PLLwUpfzf-ycxh-FwKqsAj-Pl1NA00k1aCqUQSQsqQVR_jEN1rR6HJEXfiUK9DUrhJImg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Adobe AEM CRX Namespace
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Adobe AEM CRX Namespace Editor is exposed.

## PoC

```yaml
id: aem-crx-namespace

info:
  name: Adobe AEM CRX Namespace Editor Exposure
  author: dhiyaneshDk
  severity: low
  description: Adobe AEM CRX Namespace Editor is exposed.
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
  tags: exposure,aem,adobe,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/crx/explorer/ui/namespace_editor.jsp"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>Namespaces</title>'
          - 'The following namespaces are registered in the repository:'
        condition: and

      - type: word
        part: header
        words:
          - text/html

      - type: status
        status:
          - 200
# digest: 4b0a004830460221008cca1766a3443f56aed26c5a3a5387d9994c1616a11ac20a1039a43bb9be1920022100952c819474fb84d58f40d827c570432d7972da1b09dc36f2ab5a46da20925814:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aem-crx-namespace-adobe-aem-crx-namespace-editor-exposure.yaml`](../../pocs/2025/2025_aem-crx-namespace-adobe-aem-crx-namespace-editor-exposure.yaml)


## 参考链接

- https://www.tenable.com/plugins/was/115052
- https://s4e.io/tools/adobe-aem-crx-namespace-editor-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-crx-namespace.yaml
- https://medium.com/@husseinelturkey/how-i-found-unauthenticated-write-access-to-an-aem-instance-using-nuclei-de78706bd06b
- https://experienceleaguecommunities.adobe.com/t5/adobe-experience-manager/creating-new-namespaces-and-mixins/m-p/674843
- https://techrevel.blog/2020/01/23/aem-custom-namespace/
- https://aemconcepts.com/home/custom-namespace-in-aem/
- https://aem4beginner.blogspot.com/2020/04/how-to-add-custom-namespace-in-crx.html
- https://experienceleague.adobe.com/en/docs/experience-manager-learn/cloud-service/developing/advanced/custom-namespaces
