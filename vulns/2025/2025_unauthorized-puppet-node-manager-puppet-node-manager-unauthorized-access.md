---
title: 'unauthorized-puppet-node-manager: Puppet Node Manager - Unauthorized Access'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Puppet Node Manager
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthorized-puppet-node-manager-detect.yaml
biupoc_url: https://poc.biu.life/ti/KuuByKwlfBkn4iSo8qiRyVQwK8Pd9i5eABprNyXBMl9lft6QOpv0SMcNs3s4XYlZ0UBSOR3Cu37POHUp8w51wN1N4CZqtqkZPw1hlCW4PoFO
references:
- https://www.scribd.com/document/750003702/nykaa
- https://www.ddosi.org/one-fox-v5/
- https://github.com/projectdiscovery/nuclei-templates
- https://projectdiscovery.io/blog/ultimate-nuclei-guide
---

# unauthorized-puppet-node-manager: Puppet Node Manager - Unauthorized Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KuuByKwlfBkn4iSo8qiRyVQwK8Pd9i5eABprNyXBMl9lft6QOpv0SMcNs3s4XYlZ0UBSOR3Cu37POHUp8w51wN1N4CZqtqkZPw1hlCW4PoFO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Puppet Node Manager
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Pupper Node Manager is exposed to external users.

## PoC

```yaml
id: unauthorized-puppet-node-manager

info:
  name: Puppet Node Manager - Unauthorized Access
  author: pussycat0x
  severity: medium
  description: Pupper Node Manager is exposed to external users.
  metadata:
    max-request: 1
    fofa-query: 'app="puppet-Node-Manager"'
  tags: node,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<a href="/nodes">Nodes</a>'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100acac17f8f4c5f44ab12a585c4dcab398eb7ece9c153ee97015a47e45caa3aa10022100e61dccb205db3bda60290982a256de2fc533a38a18ca556de7a89ddbcdf01079:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauthorized-puppet-node-manager-puppet-node-manager-unauthorized-access.yaml`](../../pocs/2025/2025_unauthorized-puppet-node-manager-puppet-node-manager-unauthorized-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthorized-puppet-node-manager-detect.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://www.ddosi.org/one-fox-v5/
- https://github.com/projectdiscovery/nuclei-templates
- https://projectdiscovery.io/blog/ultimate-nuclei-guide
