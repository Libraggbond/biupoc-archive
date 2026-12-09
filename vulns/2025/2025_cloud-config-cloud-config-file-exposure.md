---
title: 'cloud-config: Cloud Config File Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: cloud config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/cloud-config.yaml
biupoc_url: https://poc.biu.life/ti/eNiF02qDYJZC3OiMv7NmZ9J2OcGJsajCnAjXwUUmuBgwDGZpp-14kYYmz7G36TwBAH0ySkmXVGPCzA
references:
- https://zeropath.com/blog/cve-2026-40981-spring-cloud-config-gcp-secret-exposure
- https://securityonline.info/critical-spring-cloud-config-flaws-expose-arbitrary-files-and-gcp-secrets/
- https://securereading.com/spring-cloud-config-vulnerabilities/
- https://medium.com/@the_atomic_architect/spring-cloud-config-can-be-a-security-problem-you-dont-notice-until-it-is-public-d40e5b1ac72f
- https://docs.cloud-init.io/en/latest/explanation/format/cloud-config.html
- https://security.snyk.io/vuln/SNYK-UBUNTU2004-CLOUDINIT-5483030
---

# cloud-config: Cloud Config File Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eNiF02qDYJZC3OiMv7NmZ9J2OcGJsajCnAjXwUUmuBgwDGZpp-14kYYmz7G36TwBAH0ySkmXVGPCzA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：cloud config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Cloud Config file is exposed.

## PoC

```yaml
id: cloud-config

info:
  name: Cloud Config File Exposure
  author: DhiyaneshDK,Hardik-Solanki
  severity: medium
  description: Cloud Config file is exposed.
  reference:
    - https://www.exploit-db.com/ghdb/7959
  metadata:
    verified: true
    max-request: 3
    shodan-query: html:"cloud-config.yml"
  tags: exposure,cloud,devops,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/cloud-config.yml"
      - "{{BaseURL}}/core-cloud-config.yml"
      - '{{BaseURL}}/cloud-config.txt'

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'ssh_authorized_keys'
          - '#cloud-config'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502200c56649f2661020be660e76170f69f68c92c77d19a95e49782212fafe655534e022100935eac20bb1491d8af073dd8197e3e0adff665414751f43610b1786fa40ac48b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloud-config-cloud-config-file-exposure.yaml`](../../pocs/2025/2025_cloud-config-cloud-config-file-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/cloud-config.yaml
- https://zeropath.com/blog/cve-2026-40981-spring-cloud-config-gcp-secret-exposure
- https://securityonline.info/critical-spring-cloud-config-flaws-expose-arbitrary-files-and-gcp-secrets/
- https://securereading.com/spring-cloud-config-vulnerabilities/
- https://medium.com/@the_atomic_architect/spring-cloud-config-can-be-a-security-problem-you-dont-notice-until-it-is-public-d40e5b1ac72f
- https://docs.cloud-init.io/en/latest/explanation/format/cloud-config.html
- https://security.snyk.io/vuln/SNYK-UBUNTU2004-CLOUDINIT-5483030
