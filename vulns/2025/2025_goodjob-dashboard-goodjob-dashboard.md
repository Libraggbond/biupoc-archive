---
title: 'goodjob-dashboard: goodjob-dashboard'
cve: ''
severity: 中危
type: ''
vendor: ''
product: goodjob-dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/goodjob-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/n5U-sRa8qN8YcnDQwzu47nTFpxgaHEdWDDY2D-2tz6R3GHCq8pwY64PInlOdPg
references:
- https://github.com/bensheldon/good_job
- https://goodjob-demo.herokuapp.com/good_job/jobs
- https://island94.org/2020/10/goodjob-v1-3-web-dashboard-and-full-documentation
- https://www.rubydoc.info/gems/good_job/1.3.4
- https://goodjob-demo.herokuapp.com/
- https://www.getgoodjob.app/
- https://good-job.app/
---

# goodjob-dashboard: goodjob-dashboard

> 数据来源：[BiuPoC](https://poc.biu.life/ti/n5U-sRa8qN8YcnDQwzu47nTFpxgaHEdWDDY2D-2tz6R3GHCq8pwY64PInlOdPg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：goodjob-dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Rails GoodJob Dashboard panel was detected.

## PoC

```yaml
id: goodjob-dashboard

info:
  name: goodjob-dashboard
  author: hahwul
  severity: medium
  description: |
    Rails GoodJob Dashboard panel was detected.
  reference:
    - https://github.com/bensheldon/good_job
  metadata:
    verified: true
    max-request: 2
  tags: unauth,panel,goodjob,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/jobs"
      - "{{BaseURL}}/good_job/jobs"

    redirects: true
    max-redirects: 2
    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        words:
          - <title>Good Job Dashboard</title>
        part: body

      - type: status
        status:
          - 200
# digest: 490a0046304402201f6034fecd428f521bcd84406d5c8db7e65d0044f75d99d6d3254998deae2eef0220667ff654ec3b5b51b65afd1968e7213f6bc399dc9add7d8bf21840ae90f58efa:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_goodjob-dashboard-goodjob-dashboard.yaml`](../../pocs/2025/2025_goodjob-dashboard-goodjob-dashboard.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/goodjob-dashboard.yaml
- https://github.com/bensheldon/good_job
- https://goodjob-demo.herokuapp.com/good_job/jobs
- https://island94.org/2020/10/goodjob-v1-3-web-dashboard-and-full-documentation
- https://www.rubydoc.info/gems/good_job/1.3.4
- https://goodjob-demo.herokuapp.com/
- https://www.getgoodjob.app/
- https://good-job.app/
