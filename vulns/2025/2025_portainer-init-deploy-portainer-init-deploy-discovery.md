---
title: 'portainer-init-deploy: Portainer - Init Deploy Discovery'
cve: ''
severity: 中危
type: ''
vendor: ''
product: portainer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/portainer-init-deploy.yaml
biupoc_url: https://poc.biu.life/ti/a_wtJuQsAAWH3Lu3_fyn2yuFgV3xQt4U-iJ8SFGoEPjTi1frRYOqrgZF-toGxYoiefbAtr4nMj5jlrLo-gtTFaHVifci
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/vulnerabilities/portainer-init-deploy.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/portainer-init-deploy.yaml
- https://github.com/emadshanab/goby-poc1/blob/goby-poc/Portainer_Init_Deploy_CVE_2018_19367.json
---

# portainer-init-deploy: Portainer - Init Deploy Discovery

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a_wtJuQsAAWH3Lu3_fyn2yuFgV3xQt4U-iJ8SFGoEPjTi1frRYOqrgZF-toGxYoiefbAtr4nMj5jlrLo-gtTFaHVifci) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：portainer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Portainer initialization deployment files were discovered.

## PoC

```yaml
id: portainer-init-deploy

info:
  name: Portainer - Init Deploy Discovery
  author: princechaddha
  severity: medium
  description: Portainer initialization deployment files were discovered.
  reference:
    - https://documentation.portainer.io/v2.0/deploy/initial/
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Portainer"
  tags: portainer,exposure,docker,devops,disclosure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/users/admin/check"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "No administrator account found inside the database"

      - type: word
        words:
          - "application/json"
        part: header

      - type: status
        status:
          - 404
# digest: 4a0a00473045022100c1861845b620f6b3c90044d678ff140fcb848a20708392c888e479caba7b104a02204d29309f1452f18423b46b3dffb31cd7e94fbb76d1ff34abbdce65e16adbc291:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_portainer-init-deploy-portainer-init-deploy-discovery.yaml`](../../pocs/2025/2025_portainer-init-deploy-portainer-init-deploy-discovery.yaml)


## 参考链接

- https://github.com/runZeroInc/nuclei-templates/blob/main/http/vulnerabilities/portainer-init-deploy.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/portainer-init-deploy.yaml
- https://github.com/emadshanab/goby-poc1/blob/goby-poc/Portainer_Init_Deploy_CVE_2018_19367.json
