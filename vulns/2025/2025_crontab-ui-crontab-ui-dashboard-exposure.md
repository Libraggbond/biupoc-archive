---
title: 'crontab-ui: Crontab UI - Dashboard Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: crontab ui
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/crontab-ui.yaml
biupoc_url: https://poc.biu.life/ti/lHNa_PyYhrNU6CzMCnjDCWWPK66FC8R4pXPVXkvsPgb-FFNY1NGhW9RWZrHLwdvu0GEsw2pLlpAPJd8JpP0
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/crontab-ui.yaml
- https://github.com/alseambusher/crontab-ui
- https://zeabur.com/templates/C2P5BS
- https://dohost.us/index.php/2026/02/26/the-crontab-ui-guide-managing-server-tasks-with-a-web-interface/
- https://hub.docker.com/r/twistify/crontab-ui
- https://www.myqnap.org/product/crontabui/
- https://ostechnix.com/how-to-easily-and-safely-manage-cron-jobs-in-linux/
- https://opensource.com/article/22/5/cron-crontab-ui
- https://crontab.guru/dashboard.html
- https://en.ubunlog.com/crontab-ui-manage-cron-jobs/
---

# crontab-ui: Crontab UI - Dashboard Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lHNa_PyYhrNU6CzMCnjDCWWPK66FC8R4pXPVXkvsPgb-FFNY1NGhW9RWZrHLwdvu0GEsw2pLlpAPJd8JpP0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：crontab ui
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: crontab-ui

info:
  name: Crontab UI - Dashboard Exposure
  author: DhiyaneshDk
  severity: high
  reference:
    - https://www.facebook.com/photo/?fbid=629288492575007&set=a.467014098802448
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Crontab UI"
  tags: exposure,crontab,ui,panel,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>Crontab UI</title>'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100854a69e746852518b166c2a21d1014b03dbb025b5b3fe9c823c0c2e586cd0c3102210099619cfded89e0515736b20359489a5c82a6e3dbd6e7472f78c22307a0f7d474:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_crontab-ui-crontab-ui-dashboard-exposure.yaml`](../../pocs/2025/2025_crontab-ui-crontab-ui-dashboard-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/crontab-ui.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/crontab-ui.yaml
- https://github.com/alseambusher/crontab-ui
- https://zeabur.com/templates/C2P5BS
- https://dohost.us/index.php/2026/02/26/the-crontab-ui-guide-managing-server-tasks-with-a-web-interface/
- https://hub.docker.com/r/twistify/crontab-ui
- https://www.myqnap.org/product/crontabui/
- https://ostechnix.com/how-to-easily-and-safely-manage-cron-jobs-in-linux/
- https://opensource.com/article/22/5/cron-crontab-ui
- https://crontab.guru/dashboard.html
- https://en.ubunlog.com/crontab-ui-manage-cron-jobs/
