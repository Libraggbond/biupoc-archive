---
title: 'aem-security-users: Adobe AEM Security Users Exposure'
cve: ''
severity: 中危
type: ''
vendor: adobe
product: Adobe AEM
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-security-users.yaml
biupoc_url: https://poc.biu.life/ti/q8j_kaRbpcYHd7orQAzFTEG0i0UVoOwc1aZ9CobweL3m3brMgY94SfolKLQS1XyocLlKRLPJNuoGv2YQtS7lOcJ4cifC
references:
- https://s4e.io/tools/adobe-aem-security-users-exposure-scanner
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/security/security
- https://s4e.io/tools/adobe-aem-jcr-compare-exposure-detection-scanner
- https://experienceleague.adobe.com/en/docs/experience-manager-learn/assets/advanced/closed-user-groups
- https://thehackernews.com/2025/10/cisa-flags-adobe-aem-flaw-with-perfect.html
- https://slcyber.io/research-center/finding-critical-bugs-in-adobe-experience-manager/
- https://github.com/vulnerabilitylabs/aem-hacker
---

# aem-security-users: Adobe AEM Security Users Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/q8j_kaRbpcYHd7orQAzFTEG0i0UVoOwc1aZ9CobweL3m3brMgY94SfolKLQS1XyocLlKRLPJNuoGv2YQtS7lOcJ4cifC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Adobe AEM
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Adobe AEM Security Users are exposed.

## PoC

```yaml
id: aem-security-users

info:
  name: Adobe AEM Security Users Exposure
  author: dhiyaneshDk
  severity: medium
  description: Adobe AEM Security Users are exposed.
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
      - "{{BaseURL}}/libs/granite/security/content/useradmin.html"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'AEM Security | Users'
          - 'trackingelement="create user"'
        condition: and

      - type: word
        part: header
        words:
          - text/html

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100ab2e9be448cfd08db601443d17fd68a61ed5bb4ed7b908783c04ccb6cf7e9ce30220188484fa09371bbc309badde1d00c18165af767f97660d21f236eac02b232217:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aem-security-users-adobe-aem-security-users-exposure.yaml`](../../pocs/2025/2025_aem-security-users-adobe-aem-security-users-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/aem-security-users.yaml
- https://s4e.io/tools/adobe-aem-security-users-exposure-scanner
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/security/security
- https://s4e.io/tools/adobe-aem-jcr-compare-exposure-detection-scanner
- https://experienceleague.adobe.com/en/docs/experience-manager-learn/assets/advanced/closed-user-groups
- https://thehackernews.com/2025/10/cisa-flags-adobe-aem-flaw-with-perfect.html
- https://slcyber.io/research-center/finding-critical-bugs-in-adobe-experience-manager/
- https://github.com/vulnerabilitylabs/aem-hacker
