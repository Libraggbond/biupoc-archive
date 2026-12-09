---
title: 'n8n-config: N8n - Config'
cve: ''
severity: 中危
type: ''
vendor: n8n
product: N8n
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/n8n-config.yaml
biupoc_url: https://poc.biu.life/ti/EbL10Slh4PbVt2wE9rdyhe6vyBwZxwVQ_AM5ZK3-5GDcjtlWn_h-L2PHPjM
references:
- https://docs.n8n.io/hosting/configuration/configuration-methods/
- https://docs.n8n.io/hosting/configuration/environment-variables/
- https://community.n8n.io/t/n8n-config-file-options/6976
- https://www.npmjs.com/package/@n8n/config
- https://github.com/n8n-io/n8n/blob/master/packages/%40n8n/config/src/index.ts
- https://docs.n8n.io/hosting/configuration/configuration-examples/
- https://community.n8n.io/t/config-file/49112
- https://github.com/DarkhorseOne/n8n-config
- https://docs.n8n.io/hosting/
---

# n8n-config: N8n - Config

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EbL10Slh4PbVt2wE9rdyhe6vyBwZxwVQ_AM5ZK3-5GDcjtlWn_h-L2PHPjM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：N8n
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The `/rest/settings` endpoint in N8n was publicly exposed, which could have disclosed internal configuration details and sensitive application information.

## PoC

```yaml
id: n8n-config

info:
  name: N8n - Config
  author: icarot
  severity: medium
  description: |
    The `/rest/settings` endpoint in N8n was publicly exposed, which could have disclosed internal configuration details and sensitive application information.
  reference:
    - https://github.com/n8n-io/n8n
  classification:
    cpe: cpe:2.3:a:n8n:n8n:*:*:*:*:*:node.js:*:*
  metadata:
    max-request: 1
    vendor: n8n
    product: n8n
    shodan-query: http.html:"N8n"
  tags: n8n,config,exposed,vuln

http:
  - raw:
      - |
        GET /rest/settings HTTP/1.1
        Host: {{Hostname}}
        Content-Type: application/json

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'isDocker'
          - 'databaseType'
          - 'nodeJsVersion'
          - 'versionCli'
          - 'instanceId'
        condition: and

      - type: word
        part: content_type
        words:
          - 'application/json'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100c09abba60686832e468046c62e7ad40b0e60065dd7e7b9db668c821bffc5aed7022063dc70bbc40792e2069589dd0e2060515bc5e1e6728a9ee9aab2d6bec1e1efdd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_n8n-config-n8n-config.yaml`](../../pocs/2025/2025_n8n-config-n8n-config.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/n8n-config.yaml
- https://docs.n8n.io/hosting/configuration/configuration-methods/
- https://docs.n8n.io/hosting/configuration/environment-variables/
- https://community.n8n.io/t/n8n-config-file-options/6976
- https://www.npmjs.com/package/@n8n/config
- https://github.com/n8n-io/n8n/blob/master/packages/%40n8n/config/src/index.ts
- https://docs.n8n.io/hosting/configuration/configuration-examples/
- https://community.n8n.io/t/config-file/49112
- https://github.com/DarkhorseOne/n8n-config
- https://docs.n8n.io/hosting/
