---
title: 'crxde-lite: CRXDE Lite - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: CRXDE Lite
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/crxde-lite.yaml
biupoc_url: https://poc.biu.life/ti/AgCGQqIKcYUexnwfw_WTgTH_KQGvplP7c63tOJEB7_l6Yuehd3l8_mX4YEOgmgGfa2QM8Cnvng
references:
- https://pentest-tools.com/vulnerabilities-exploits/crxde-lite-exposure_26070
- https://hackerone.com/reports/1095830
- https://experienceleague.adobe.com/en/docs/experience-manager-cloud-service/content/implementing/developer-tools/crxde
- https://www.tarlogic.com/blog/pentesting-adobe-experience-manager-aem-applications/
- https://medium.com/merge-build-deliver/crxde-lite-the-plague-of-aem-bba28bc2c23f
- https://s4e.io/tools/crxde-lite-panel-detection-scanner
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/implementing/developing/devtools/developing-with-crxde-lite
- https://github.com/AdobeDocs/experience-manager-65.en/blob/main/help/sites-developing/developing-with-crxde-lite.md
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/security/enabling-crxde-lite
- https://vulners.com/hackerone/H1:1095830
---

# crxde-lite: CRXDE Lite - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AgCGQqIKcYUexnwfw_WTgTH_KQGvplP7c63tOJEB7_l6Yuehd3l8_mX4YEOgmgGfa2QM8Cnvng) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：CRXDE Lite
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

CRXDE Lite exposure was detected.

## PoC

```yaml
id: crxde-lite

info:
  name: CRXDE Lite - Exposure
  author: nadino
  severity: low
  description: |
    CRXDE Lite exposure was detected.
  reference:
    - https://github.com/Az0x7/vulnerability-Checklist/blob/main/Aem%20misconfiguration/aem.md
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:N
    cwe-id: CWE-200
  metadata:
    max-request: 1
    verified: true
  tags: aem,crxde,exposure,adobe,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/crx/de/index.jsp"

    matchers:
      - type: word
        words:
          - "<title>CRXDE Lite</title>"
# digest: 4a0a00473045022100bede246c4adc5f1ecaae120a77daa31563e4f1fb2f7fcb8c7ca3889570c8d21502201cd4dc3373ccece47a355e66a09f5f767aef51a5f4a2c2c697ecaa6eb3c6505d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_crxde-lite-crxde-lite-exposure.yaml`](../../pocs/2025/2025_crxde-lite-crxde-lite-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aem/crxde-lite.yaml
- https://pentest-tools.com/vulnerabilities-exploits/crxde-lite-exposure_26070
- https://hackerone.com/reports/1095830
- https://experienceleague.adobe.com/en/docs/experience-manager-cloud-service/content/implementing/developer-tools/crxde
- https://www.tarlogic.com/blog/pentesting-adobe-experience-manager-aem-applications/
- https://medium.com/merge-build-deliver/crxde-lite-the-plague-of-aem-bba28bc2c23f
- https://s4e.io/tools/crxde-lite-panel-detection-scanner
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/implementing/developing/devtools/developing-with-crxde-lite
- https://github.com/AdobeDocs/experience-manager-65.en/blob/main/help/sites-developing/developing-with-crxde-lite.md
- https://experienceleague.adobe.com/en/docs/experience-manager-65/content/security/enabling-crxde-lite
- https://vulners.com/hackerone/H1:1095830
