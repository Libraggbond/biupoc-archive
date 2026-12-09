---
title: 'docker-registry: Docker Registry Listing'
cve: ''
severity: 中危
type: ''
vendor: ''
product: docker-registry
published: '2025-09-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/docker-registry.yaml
biupoc_url: https://poc.biu.life/ti/eFdaZxoFHTGE2XkaVZNrUQaJ8Zs_iQMupUsNIOiaSxlobu_vgdsW1OQ87XxlBrFkRYC0_aPK
references:
- https://hub.docker.com/_/registry
- https://forums.docker.com/t/docker-private-registry-how-to-list-all-images/21136
- https://stackoverflow.com/questions/31251356/how-to-get-a-list-of-images-on-docker-registry-v2
- https://docs.docker.com/registry/spec/api/
- https://gist.github.com/windsting/f823dcea5ad460aa1caa6d47b2390aad
- https://www.baeldung.com/ops/docker-registry-api-list-images-tags
- https://www.dash0.com/faq/how-to-list-docker-images-in-a-remote-registry
- https://distribution.github.io/distribution/spec/api/
---

# docker-registry: Docker Registry Listing

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eFdaZxoFHTGE2XkaVZNrUQaJ8Zs_iQMupUsNIOiaSxlobu_vgdsW1OQ87XxlBrFkRYC0_aPK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：docker-registry
- **收录日期**：2025-09-01
- **PoC 状态**：Public

## 描述

Docker Registry Listing enabled.

## PoC

```yaml
id: docker-registry

info:
  name: Docker Registry Listing
  author: puzzlepeaches
  severity: medium
  description: Docker Registry Listing enabled.
  reference:
    - https://notsosecure.com/anatomy-of-a-hack-docker-registry
  metadata:
    max-request: 1
  tags: misconfig,docker,devops,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/v2/_catalog"

    host-redirects: true
    max-redirects: 1

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"repositories":'

      - type: word
        part: header
        words:
          - "application/json"
# digest: 4a0a0047304502201b803e8a003d148d754bfc98a31bbce89e665eb375eca21dd326bb387065cb9a0221008a35dbc7610b98bc654ccd1a2eb36e4833cbd3d035f934a9acc219c19602c134:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_docker-registry-docker-registry-listing.yaml`](../../pocs/2025/2025_docker-registry-docker-registry-listing.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/docker-registry.yaml
- https://hub.docker.com/_/registry
- https://forums.docker.com/t/docker-private-registry-how-to-list-all-images/21136
- https://stackoverflow.com/questions/31251356/how-to-get-a-list-of-images-on-docker-registry-v2
- https://docs.docker.com/registry/spec/api/
- https://gist.github.com/windsting/f823dcea5ad460aa1caa6d47b2390aad
- https://www.baeldung.com/ops/docker-registry-api-list-images-tags
- https://www.dash0.com/faq/how-to-list-docker-images-in-a-remote-registry
- https://distribution.github.io/distribution/spec/api/
