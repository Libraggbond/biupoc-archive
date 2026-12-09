---
title: 'unauthenticated-netdata: Unauthenticated Netdata'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Netdata
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-netdata.yaml
biupoc_url: https://poc.biu.life/ti/aF8U6sZ_Bu36VZxGLQQ6Iqkp4A8WGMGOnX1rDnR_qBWAQ_04Gdfbj9_kYpp51jg6W738N4kcwXI
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-netdata.yaml
- https://github.com/Elsfa7-110/kenzer-templates/blob/main/nuclei/vulnscan/medium/unauthenticated-netdata.yaml
- https://learn.netdata.cloud/docs/security-and-privacy-design/netdata-agent
- https://github.com/netdata/netdata/security/advisories/GHSA-jx85-39cw-66f2
- https://nvd.nist.gov/vuln/detail/CVE-2023-22496
- https://www.rapid7.com/db/modules/exploit/linux/local/ndsudo_cve_2024_32019/
---

# unauthenticated-netdata: Unauthenticated Netdata

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aF8U6sZ_Bu36VZxGLQQ6Iqkp4A8WGMGOnX1rDnR_qBWAQ_04Gdfbj9_kYpp51jg6W738N4kcwXI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Netdata
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Netdata is exposed.

## PoC

```yaml
id: unauthenticated-netdata

info:
  name: Unauthenticated Netdata
  author: dhiyaneshDk
  severity: medium
  description: Netdata is exposed.
  reference:
    - https://github.com/netdata/netdata
  metadata:
    max-request: 1
  tags: netdata,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/v1/data?chart=system.cpu&format=json&points=125&group=average&gtime=0&options=ms%7Cflip%7Cjsonwrap%7Cnonzero&after=-120&dimensions=iowait"

    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: word
        words:
          - "view_update_every"
          - "dimensions"
        condition: and

      - type: word
        words:
          - "application/json"
        part: header
# digest: 4a0a0047304502201ab5520f26e6af575cd30640d512322215c76e0cc5ca338c03dee946020e5aca022100f9f787a6f3092181c0f77fa358c3004d3901cfc13be082703b0f9a2dc2210bfa:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauthenticated-netdata-unauthenticated-netdata.yaml`](../../pocs/2025/2025_unauthenticated-netdata-unauthenticated-netdata.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-netdata.yaml
- https://github.com/Elsfa7-110/kenzer-templates/blob/main/nuclei/vulnscan/medium/unauthenticated-netdata.yaml
- https://learn.netdata.cloud/docs/security-and-privacy-design/netdata-agent
- https://github.com/netdata/netdata/security/advisories/GHSA-jx85-39cw-66f2
- https://nvd.nist.gov/vuln/detail/CVE-2023-22496
- https://www.rapid7.com/db/modules/exploit/linux/local/ndsudo_cve_2024_32019/
