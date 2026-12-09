---
title: 'campaignmonitor-takeover: CampaignMonitor Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: CampaignMonitor
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/campaignmonitor-takeover.yaml
biupoc_url: https://poc.biu.life/ti/siBIhz6WGNnlHHTFuFgEaP3VIbuV_puyotQSun18ByUBJ0XcNLESafukuX30n6xnQckFSdGvUS8ZOo0VIDL_NJQXBOuF
references:
- https://beaglesecurity.com/blog/vulnerability/campaignmonitor-takeover-detection.html
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/275
- https://s4e.io/tools/campaignmonitor-takeover-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/campaignmonitor-takeover.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/campaignmonitor.yaml
- https://beaglesecurity.com/blog/web-application-vulnerabilities-index.html
---

# campaignmonitor-takeover: CampaignMonitor Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/siBIhz6WGNnlHHTFuFgEaP3VIbuV_puyotQSun18ByUBJ0XcNLESafukuX30n6xnQckFSdGvUS8ZOo0VIDL_NJQXBOuF) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：CampaignMonitor
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

CampaignMonitor takeover was detected.

## PoC

```yaml
id: campaignmonitor-takeover

info:
  name: CampaignMonitor Takeover Detection
  author: pdteam
  severity: high
  description: CampaignMonitor takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/275
  metadata:
    max-request: 1
  tags: takeover,campaignmonitor,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"
    redirects: true
    max-redirects: 1
    matchers:
      - type: word
        words:
          - 'Email Newsletter Software'
          - 'css.createsend1.com'
        condition: and
# digest: 490a0046304402204dc648ef912bbfb1ff123253ca199bd2c1850ef76fb3153fe8dacc4e1b5d1e250220129a3d4ae11b4e4a0d6af3f661f6ebd937dc87b4f0ba6ffcf3651e9be082d61b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_campaignmonitor-takeover-campaignmonitor-takeover-detection.yaml`](../../pocs/2025/2025_campaignmonitor-takeover-campaignmonitor-takeover-detection.yaml)


## 参考链接

- https://beaglesecurity.com/blog/vulnerability/campaignmonitor-takeover-detection.html
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/275
- https://s4e.io/tools/campaignmonitor-takeover-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/campaignmonitor-takeover.yaml
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/campaignmonitor.yaml
- https://beaglesecurity.com/blog/web-application-vulnerabilities-index.html
