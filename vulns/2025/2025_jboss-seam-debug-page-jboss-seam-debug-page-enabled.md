---
title: 'jboss-seam-debug-page: Jboss Seam Debug Page Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: jboss seam debug page
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/jboss-seam-debug-page.yaml
biupoc_url: https://poc.biu.life/ti/Y5it1fpkGfxOtOdeSpjNu4CpmR_38MUpzH7_t3FrLMtLasmeH-avO1C8oe_Y5DyqLDHdMkLjibBBd-7lTx58rsEkkp-n
references:
- https://docs.redhat.com/en/documentation/jboss_enterprise_application_platform_common_criteria_certification/5/html/seam_reference_guide/ch01s06s04
- https://stackoverflow.com/questions/2453746/jboss-seam-enabling-debug-page-on-weblogic-10-3-2-11g
- https://developer.jboss.org/thread/191934
- https://web.mintransporte.gov.co/bib/debug.seam?name=_init_parameter_org.richfaces.queue.global.enabled&cid=22520
- https://docs.jboss.org/seam/latest/reference/html/tutorial.html
- https://www.seamframework.org/Seam2/Downloads.html
- https://github.com/albfernandez/jboss-seam
- https://community.ui.com/questions/JBoss-Seam-Debug-Page/a8d10e84-2a69-489b-9b86-d8bc637452c9
- https://www.exploit-db.com/exploits/36653
- https://www.rapid7.com/db/modules/exploit/multi/http/jboss_seam_upload_exec/
- https://www.acunetix.com/vulnerabilities/web/jboss-seam-framework-remote-code-execution/
---

# jboss-seam-debug-page: Jboss Seam Debug Page Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Y5it1fpkGfxOtOdeSpjNu4CpmR_38MUpzH7_t3FrLMtLasmeH-avO1C8oe_Y5DyqLDHdMkLjibBBd-7lTx58rsEkkp-n) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：jboss seam debug page
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Jboss Seam Debug Page was exposed.

## PoC

```yaml
id: jboss-seam-debug-page

info:
  name: Jboss Seam Debug Page Enabled
  author: dhiyaneshDK
  severity: medium
  description: Jboss Seam Debug Page was exposed.
  reference:
    - https://github.com/jaeles-project/jaeles-signatures/blob/master/common/jboss-seam-debug-page.yaml
  metadata:
    max-request: 1
  tags: jboss,logs,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/debug.seam"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "SeamDebugPage"
          - "org.jboss.seam"
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100c1eaed345d5725fd1af05ad5a0e7746975c651194c81d6942699fe60691940160221008a643d084113373bf04e3b3cffa8b9332647f76a9c81a796365e741605491aa8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jboss-seam-debug-page-jboss-seam-debug-page-enabled.yaml`](../../pocs/2025/2025_jboss-seam-debug-page-jboss-seam-debug-page-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/jboss-seam-debug-page.yaml
- https://docs.redhat.com/en/documentation/jboss_enterprise_application_platform_common_criteria_certification/5/html/seam_reference_guide/ch01s06s04
- https://stackoverflow.com/questions/2453746/jboss-seam-enabling-debug-page-on-weblogic-10-3-2-11g
- https://developer.jboss.org/thread/191934
- https://web.mintransporte.gov.co/bib/debug.seam?name=_init_parameter_org.richfaces.queue.global.enabled&cid=22520
- https://docs.jboss.org/seam/latest/reference/html/tutorial.html
- https://www.seamframework.org/Seam2/Downloads.html
- https://github.com/albfernandez/jboss-seam
- https://community.ui.com/questions/JBoss-Seam-Debug-Page/a8d10e84-2a69-489b-9b86-d8bc637452c9
- https://www.exploit-db.com/exploits/36653
- https://www.rapid7.com/db/modules/exploit/multi/http/jboss_seam_upload_exec/
- https://www.acunetix.com/vulnerabilities/web/jboss-seam-framework-remote-code-execution/
