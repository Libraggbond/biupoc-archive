---
title: 'sentinel-license-monitor: Sentinel License Monitor - Detect'
cve: ''
severity: ''
type: ''
vendor: trioniclabs
product: Sentinel License Monitor
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sentinel-license-monitor.yaml
biupoc_url: https://poc.biu.life/ti/NNITxx7PsgjzV91PTk8Ik4eD_pxZYRSQIN2ABMqTfeW-Ya0Pb1kLxKAK7U2ZO1iTc4hoRAYy7BWV2bdCfn77h36ZsKwz
references:
- https://www.bbs-logiciels.com/old/sentinel/SysAdminHelp/WebHelp/What_is_Sentinel_License_Monitor_.htm
- https://www.irricad.com/irricad/download/drivers/rainbow/Sentinel%20License%20Monitor.pdf
- https://trimbledx.my.site.com/trimblehelpcenter/s/article/Sentinel-License-Monitor
- https://www.bbs-logiciels.com/old/sentinel/SysAdminHelp/WebHelp/Steps_for_Launching_the_Sentinel_License_Monitor.htm
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sentinel-license-monitor.yaml
- https://www.openlm.com/blog/what-is-a-sentinel-superpro-license-manager/
- https://feqa.help.trimble.com/s/article/Unable-to-access-the-Sentinel-License-Monitor-webpage
- https://www.bbs-logiciels.com/old/sentinel/SysAdminHelp/WebHelp/Troubleshooting_Sentinel_License_Monitor.htm
---

# sentinel-license-monitor: Sentinel License Monitor - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NNITxx7PsgjzV91PTk8Ik4eD_pxZYRSQIN2ABMqTfeW-Ya0Pb1kLxKAK7U2ZO1iTc4hoRAYy7BWV2bdCfn77h36ZsKwz) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：Sentinel License Monitor
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: sentinel-license-monitor

info:
  name: Sentinel License Monitor - Detect
  author: DhiyaneshDk
  severity: unknown
  classification:
    cpe: cpe:2.3:a:trioniclabs:sentinel:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: trioniclabs
    product: sentinel
    shodan-query: html:"Sentinel License Monitor"
  tags: misconfig,sentinel,license,monitor,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/keyinfo.html"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Sentinel License Monitor"
          - "Licenses-in-use"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402207263be6b43b471ff217822b68a35d0d2576c13510006085b5f7a3b7a03eacbab022041659dda2c3174d147adb2fd78099d87605a9e56dfc7edf27f6150c8d693d400:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sentinel-license-monitor-sentinel-license-monitor-detect.yaml`](../../pocs/2025/2025_sentinel-license-monitor-sentinel-license-monitor-detect.yaml)


## 参考链接

- https://www.bbs-logiciels.com/old/sentinel/SysAdminHelp/WebHelp/What_is_Sentinel_License_Monitor_.htm
- https://www.irricad.com/irricad/download/drivers/rainbow/Sentinel%20License%20Monitor.pdf
- https://trimbledx.my.site.com/trimblehelpcenter/s/article/Sentinel-License-Monitor
- https://www.bbs-logiciels.com/old/sentinel/SysAdminHelp/WebHelp/Steps_for_Launching_the_Sentinel_License_Monitor.htm
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sentinel-license-monitor.yaml
- https://www.openlm.com/blog/what-is-a-sentinel-superpro-license-manager/
- https://feqa.help.trimble.com/s/article/Unable-to-access-the-Sentinel-License-Monitor-webpage
- https://www.bbs-logiciels.com/old/sentinel/SysAdminHelp/WebHelp/Troubleshooting_Sentinel_License_Monitor.htm
