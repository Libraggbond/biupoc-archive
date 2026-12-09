---
title: 'docmosis-tornado-server: Docmosis Tornado Server Exposure'
cve: ''
severity: 低危
type: ''
vendor: docmosis
product: Docmosis Tornado Server
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/docmosis-tornado-server.yaml
biupoc_url: https://poc.biu.life/ti/2Nx-gatzwfScVigK9IJEcU_5zmfeDUTv2S9nRr0nlXNtXAx-SVmYtTNqSJc08XbVvISvth9xV6N94pyNMcyr3MfRRnM
references:
- https://frycos.github.io/vulns4free/2023/01/24/0days-united-nations.html
- https://github.com/Docmosis/tornado-docker/issues/14
- https://resources.docmosis.com/Documentation/Tornado/2.10.2/Tornado-Deployment-Security-Guide-2.10.2.pdf
- https://resources.docmosis.com/Documentation/Tornado/2.9.5/Tornado-Deployment-Security-Guide.pdf
- https://www.scribd.com/document/750003702/nykaa
- https://resources.docmosis.com/documentation/tornado-v2-9-6-deployment-security-guide
- https://www.docmosis.com/document-generation-software/tornado/
---

# docmosis-tornado-server: Docmosis Tornado Server Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2Nx-gatzwfScVigK9IJEcU_5zmfeDUTv2S9nRr0nlXNtXAx-SVmYtTNqSJc08XbVvISvth9xV6N94pyNMcyr3MfRRnM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Docmosis Tornado Server
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Docmosis Tornado Server is exposed.

## PoC

```yaml
id: docmosis-tornado-server

info:
  name: Docmosis Tornado Server Exposure
  author: tess
  severity: low
  description: Docmosis Tornado Server is exposed.
  classification:
    cpe: cpe:2.3:a:docmosis:tornado:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: docmosis
    product: tornado
    shodan-query: title:"Docmosis Tornado"
  tags: misconfig,tornado,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Docmosis Tornado"
          - 'href="WebServerDownload.css'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450220107ca833f981fcbebd2e4fa717e31791dd9bd5d481f73296da1754cfff38a165022100fef19be49f4151e0a219d5a453b3d133a74484d385877823c12786af19c82aa2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_docmosis-tornado-server-docmosis-tornado-server-exposure.yaml`](../../pocs/2025/2025_docmosis-tornado-server-docmosis-tornado-server-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/docmosis-tornado-server.yaml
- https://frycos.github.io/vulns4free/2023/01/24/0days-united-nations.html
- https://github.com/Docmosis/tornado-docker/issues/14
- https://resources.docmosis.com/Documentation/Tornado/2.10.2/Tornado-Deployment-Security-Guide-2.10.2.pdf
- https://resources.docmosis.com/Documentation/Tornado/2.9.5/Tornado-Deployment-Security-Guide.pdf
- https://www.scribd.com/document/750003702/nykaa
- https://resources.docmosis.com/documentation/tornado-v2-9-6-deployment-security-guide
- https://www.docmosis.com/document-generation-software/tornado/
