---
title: 'aem-jcr-exposure: Adobe AEM JCR Compare Exposure'
cve: ''
severity: 中危
type: ''
vendor: adobe
product: Adobe AEM JCR
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-jcr-exposure.yaml
biupoc_url: https://poc.biu.life/ti/V2TpbKkasjP62sQXRwM9h3RuiSFMFWaf6mSekYF13nhdvPMgcZY9qZn4Bab940YMa40k8cm_OBucZF-LSijLRpYcBw
references:
- https://adobe-consulting-services.github.io/acs-aem-commons/features/jcr-compare/index.html
- https://s4e.io/tools/adobe-aem-jcr-compare-exposure-detection-scanner
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/aem/aem-jcr-exposure.yaml
- https://experienceleaguecommunities.adobe.com/adobe-experience-manager-sites-8/two-aem-instances-comparision-217111
- https://github.com/Adobe-Consulting-Services/acs-aem-commons/issues/1913
- https://experienceleaguecommunities.adobe.com/adobe-experience-manager-sites-8/compare-two-instances-40433
---

# aem-jcr-exposure: Adobe AEM JCR Compare Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/V2TpbKkasjP62sQXRwM9h3RuiSFMFWaf6mSekYF13nhdvPMgcZY9qZn4Bab940YMa40k8cm_OBucZF-LSijLRpYcBw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Adobe AEM JCR
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detected an exposed Adobe AEM JCR compare functionality that was accessible without proper authorization. This exposure may have allowed attackers to infer repository structure or sensitive content through comparison operations.

## PoC

```yaml
id: aem-jcr-exposure

info:
  name: Adobe AEM JCR Compare Exposure
  author: pussycat0x
  severity: medium
  description: |
    Detected an exposed Adobe AEM JCR compare functionality that was accessible without proper authorization. This exposure may have allowed attackers to infer repository structure or sensitive content through comparison operations.
  reference:
    - https://experienceleague.adobe.com/docs/experience-manager-65/administering/security/security-checklist.html
    - https://medium.com/@vsr061/adobe-experience-manager-security-issues-9b5bd24e0eb0
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.component:"Adobe Experience Manager"
  tags: aem,adobe,exposure,misconfiguration,jcr,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/jcr:content.json"
      - "{{BaseURL}}/etc/replication/agents.author/publish/jcr:content.json"

    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - status_code == 200
          - contains(content_type, "application/json")
          - contains_all(body, "jcr:createdBy", "cq:template")
        condition: and
# digest: 4a0a00473045022078822eb9dc4da01e3549353cbb9d5d83b17876a655be6700b9e6f2f7c850bec202210098772a15cdc1d9a016eb8e10ce1257e1c588b98a464f9f93eda74912447f120d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_aem-jcr-exposure-adobe-aem-jcr-compare-exposure.yaml`](../../pocs/2026/2026_aem-jcr-exposure-adobe-aem-jcr-compare-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-jcr-exposure.yaml
- https://adobe-consulting-services.github.io/acs-aem-commons/features/jcr-compare/index.html
- https://s4e.io/tools/adobe-aem-jcr-compare-exposure-detection-scanner
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/aem/aem-jcr-exposure.yaml
- https://experienceleaguecommunities.adobe.com/adobe-experience-manager-sites-8/two-aem-instances-comparision-217111
- https://github.com/Adobe-Consulting-Services/acs-aem-commons/issues/1913
- https://experienceleaguecommunities.adobe.com/adobe-experience-manager-sites-8/compare-two-instances-40433
