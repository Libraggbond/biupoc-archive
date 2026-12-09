---
title: 'docker-compose-config: Docker Compose - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: docker-compose
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/docker-compose-config.yaml
biupoc_url: https://poc.biu.life/ti/sjPyyhyUXVhCxsJMc7n8v2Yb_xbFrz0wckVikeScYTqm592BQ3nrMY1SNdMBbblBJrD8eFnVKnyRPm18rg
references:
- https://docs.docker.com/reference/cli/docker/compose/config/
- https://docs.docker.com/compose/
- https://github.com/docker/compose/issues/13567
- https://www.tenable.com/plugins/was/113168
- https://stackoverflow.com/questions/53876859/docker-compose-display-effective-configuration
- https://docs.docker.com/compose/gettingstarted/
- https://hub.docker.com/r/docker/compose
- https://stackoverflow.com/questions/70256928/docker-compose-prompted-error-no-configuration-file-provided-not-found
---

# docker-compose-config: Docker Compose - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sjPyyhyUXVhCxsJMc7n8v2Yb_xbFrz0wckVikeScYTqm592BQ3nrMY1SNdMBbblBJrD8eFnVKnyRPm18rg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：docker-compose
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Multiple Docker Compose configuration files were detected. The configuration allows deploy, combine and configure operations on multiple containers at the same time. The default is to outsource each process to its own container, which is then publicly accessible.

## PoC

```yaml
id: docker-compose-config

info:
  name: Docker Compose - Detect
  author: meme-lord,blckraven,geeknik
  severity: medium
  description: Multiple Docker Compose configuration files were detected. The configuration allows deploy, combine and configure operations on multiple containers at the same time. The default is to outsource each process to its own container, which is then publicly accessible.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 7
  tags: config,exposure,devops,vuln

http:
  - method: GET
    host-redirects: true
    max-redirects: 3
    path:
      - "{{BaseURL}}/docker-compose.yml"
      - "{{BaseURL}}/docker-compose.prod.yml"
      - "{{BaseURL}}/docker-compose.production.yml"
      - "{{BaseURL}}/docker-compose.staging.yml"
      - "{{BaseURL}}/docker-compose.dev.yml"
      - "{{BaseURL}}/docker-compose-dev.yml"
      - "{{BaseURL}}/docker-compose.override.yml"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - 'regex("^version: ", body) && contains(body, "services:")'

      - type: status
        status:
          - 200
# digest: 490a0046304402204eca9a276bd21dbcfa497a66fd256e5ab587dd679885b685dcb1e10c74d94c1602201ab20179b059adf6f3cbe3525f95d75503f4a765a437496d90d4bdf136469523:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_docker-compose-config-docker-compose-detect.yaml`](../../pocs/2025/2025_docker-compose-config-docker-compose-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/docker-compose-config.yaml
- https://docs.docker.com/reference/cli/docker/compose/config/
- https://docs.docker.com/compose/
- https://github.com/docker/compose/issues/13567
- https://www.tenable.com/plugins/was/113168
- https://stackoverflow.com/questions/53876859/docker-compose-display-effective-configuration
- https://docs.docker.com/compose/gettingstarted/
- https://hub.docker.com/r/docker/compose
- https://stackoverflow.com/questions/70256928/docker-compose-prompted-error-no-configuration-file-provided-not-found
