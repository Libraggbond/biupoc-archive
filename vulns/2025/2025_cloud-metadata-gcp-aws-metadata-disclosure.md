---
title: 'cloud-metadata: GCP/AWS Metadata Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: cloud metadata
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cloud-metadata.yaml
biupoc_url: https://poc.biu.life/ti/MoZBVY_X7du_khVxd_4ueMrg_bUo5x8p7KZr4funWq8-aaEGR-ePs6dSOMI4Y5JaM17n70IFeevaj1housk
references:
- https://beaglesecurity.com/blog/vulnerability/cloud-metadata-disclosure.html
- https://medium.com/@zoningxtr/%EF%B8%8F-understanding-cloud-metadata-ssrf-exposure-danger-exploitation-8ac0db7eb030
- https://cloud.google.com/blog/topics/threat-intelligence/cloud-metadata-abuse-unc2903/
- https://coroot.com/blog/cloud-metadata/
- https://www.zaproxy.org/docs/alerts/90034/
- https://www.resecurity.com/blog/article/ssrf-to-aws-metadata-exposure-how-attackers-steal-cloud-credentials
- https://gist.github.com/jhaddix/78cece26c91c6263653f31ba453e273b
- https://www.sysdig.com/learn-cloud-native/what-is-cloud-metadata
- https://sourcery.ai/vulnerabilities/insecure-cloud-metadata-access
- https://attack.mitre.org/techniques/T1552/005/
- https://www.wiz.io/blog/imds-anomaly-hunting-zero-day
- https://www.aptive.co.uk/blog/what-is-cloud-metadata-exposure/
- https://aristidebouix.cloud/en/2020/03/aws-cloud-metadata-service-abuse/index.html/
---

# cloud-metadata: GCP/AWS Metadata Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MoZBVY_X7du_khVxd_4ueMrg_bUo5x8p7KZr4funWq8-aaEGR-ePs6dSOMI4Y5JaM17n70IFeevaj1housk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：cloud metadata
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

GCP/AWS Metadata is exposed.

## PoC

```yaml
id: cloud-metadata

info:
  name: GCP/AWS Metadata Disclosure
  author: DhiyaneshDk
  severity: low
  description: GCP/AWS Metadata is exposed.
  reference:
    - https://www.facebook.com/ExWareLabs/photos/pcb.5605494709514357/5605493856181109/
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"instance_metadata"
  tags: misconfig,exposure,devops,cloud,aws,gcp,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"instance_metadata":'
          - '"cloud":'
        condition: and

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - '"cloud":"([A-Z]+)",'
# digest: 4a0a0047304502203de23208d11d97e5882564993fdcd515107eed8b61e5492265f758fec9a319330221009acb24bd412bc5a777274553da061df5bdc3dc1fc814459ef1dbe233229c563c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloud-metadata-gcp-aws-metadata-disclosure.yaml`](../../pocs/2025/2025_cloud-metadata-gcp-aws-metadata-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/cloud-metadata.yaml
- https://beaglesecurity.com/blog/vulnerability/cloud-metadata-disclosure.html
- https://medium.com/@zoningxtr/%EF%B8%8F-understanding-cloud-metadata-ssrf-exposure-danger-exploitation-8ac0db7eb030
- https://cloud.google.com/blog/topics/threat-intelligence/cloud-metadata-abuse-unc2903/
- https://coroot.com/blog/cloud-metadata/
- https://www.zaproxy.org/docs/alerts/90034/
- https://www.resecurity.com/blog/article/ssrf-to-aws-metadata-exposure-how-attackers-steal-cloud-credentials
- https://gist.github.com/jhaddix/78cece26c91c6263653f31ba453e273b
- https://www.sysdig.com/learn-cloud-native/what-is-cloud-metadata
- https://sourcery.ai/vulnerabilities/insecure-cloud-metadata-access
- https://attack.mitre.org/techniques/T1552/005/
- https://www.wiz.io/blog/imds-anomaly-hunting-zero-day
- https://www.aptive.co.uk/blog/what-is-cloud-metadata-exposure/
- https://aristidebouix.cloud/en/2020/03/aws-cloud-metadata-service-abuse/index.html/
