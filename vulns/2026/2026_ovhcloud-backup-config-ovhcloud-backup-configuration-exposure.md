---
title: 'ovhcloud-backup-config: OVHcloud Backup Configuration - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: OVHcloud Backup Config
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/ovhcloud-backup-config.yaml
biupoc_url: https://poc.biu.life/ti/1m6H6c8XAOlhPz3n2bPly9Kt6KI2ISkAveP7bKYs-cKzXIt3Ufz4_jKpHfpvuxQkIs-Eo2fW1M6qZ-NTxcVK13Uv-Vk6NR4s9d58oB_p
references:
- https://pentest-tools.com/vulnerabilities-exploits/ovhcloud-backup-configuration-exposure_28722
- https://cve.imfht.com/poc_detail/e1f4a90f75b57544761f7c0077e7eb1212b29c67
- https://t3rry1ng.com/blog/nuclei-poc-2026-01-20
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
---

# ovhcloud-backup-config: OVHcloud Backup Configuration - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1m6H6c8XAOlhPz3n2bPly9Kt6KI2ISkAveP7bKYs-cKzXIt3Ufz4_jKpHfpvuxQkIs-Eo2fW1M6qZ-NTxcVK13Uv-Vk6NR4s9d58oB_p) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：OVHcloud Backup Config
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected exposed OVHcloud backup configuration files (ovh-backups.json) containing sensitive credentials such as OpenStack/Swift authentication details, API keys, and storage configuration.

## PoC

```yaml
id: ovhcloud-backup-config

info:
  name: OVHcloud Backup Configuration - Exposure
  author: pussycat0x
  severity: high
  description: |
    Detected exposed OVHcloud backup configuration files (ovh-backups.json) containing sensitive credentials such as OpenStack/Swift authentication details, API keys, and storage configuration.
  reference:
    - https://docs.ovh.com/gb/en/storage/
    - https://docs.ovh.com/gb/en/public-cloud/access_and_security_in_horizon/
  metadata:
    max-request: 4
    verified: true
  tags: ovh,ovhcloud,backup,config,exposure,cloud,openstack,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/ovh-backups.json"
      - "{{BaseURL}}/config/ovh-backups.json"
      - "{{BaseURL}}/backup/ovh-backups.json"
      - "{{BaseURL}}/storage/ovh-backups.json"

    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - "status_code == 200"
          - "contains_all(body,'accessKey','secretKey')"
          - "contains(content_type,'application/json')"
        condition: and

    extractors:
      - type: regex
        name: accesskey
        part: body
        group: 1
        regex:
          - 'accessKey":"([0-9a-z ]+)'
        internal: true

      - type: regex
        name: secretkey
        part: body
        group: 1
        regex:
          - 'secretKey":"([a-z0-9]+)'
        internal: true

      - type: dsl
        dsl:
          - '"accessKey: " + accesskey + " secretKey: "+ secretkey'
# digest: 490a00463044021f35a530b791ca7bb7c3b6a005b01ec22e3997a76f0b09f077f8dfc352c5fdaf022100ddea2cfcf5659298131b5aeb9340a102ae82cd833f7512487ac64c72b5924c56:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_ovhcloud-backup-config-ovhcloud-backup-configuration-exposure.yaml`](../../pocs/2026/2026_ovhcloud-backup-config-ovhcloud-backup-configuration-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/ovhcloud-backup-config.yaml
- https://pentest-tools.com/vulnerabilities-exploits/ovhcloud-backup-configuration-exposure_28722
- https://cve.imfht.com/poc_detail/e1f4a90f75b57544761f7c0077e7eb1212b29c67
- https://t3rry1ng.com/blog/nuclei-poc-2026-01-20
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
