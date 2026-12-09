---
title: 'slack-api: Slack API Key'
cve: ''
severity: 高危
type: ''
vendor: ''
product: slack api
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/slack-api.yaml
biupoc_url: https://poc.biu.life/ti/StDDh2R1gCllt54HkTxOipfnUCWz-0LRNDOL60XUViCc3Af2eatNp5yoAZtJ
references:
- https://api.slack.com/apps
- https://api.slack.com/tokens
- https://docs.slack.dev/authentication/tokens
- https://stackoverflow.com/questions/67793807/get-slack-user-token-for-slack-api
- https://docs.slack.dev/apis/web-api/
- https://api.slack.com/apps/
- https://medium.com/@hugolu87/how-to-properly-interact-with-slacks-api-the-slack-way-efbd74856991
---

# slack-api: Slack API Key

> 数据来源：[BiuPoC](https://poc.biu.life/ti/StDDh2R1gCllt54HkTxOipfnUCWz-0LRNDOL60XUViCc3Af2eatNp5yoAZtJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：slack api
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: slack-api

info:
  name: Slack API Key
  author: gaurang
  severity: high
  tags: file,keys,token,slack
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "xox[baprs]-([0-9a-zA-Z]{10,48})?"
# digest: 4a0a00473045022100f107e87871c02f69dfff132231fb7c28c32645c60b0e4d1b3d7919f3a64f1b1302207b547fd07187b17bec1d7811e3dab7f877643dcdb5738a572f59312f85b0ed50:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_slack-api-slack-api-key.yaml`](../../pocs/2025/2025_slack-api-slack-api-key.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/slack-api.yaml
- https://api.slack.com/apps
- https://api.slack.com/tokens
- https://docs.slack.dev/authentication/tokens
- https://stackoverflow.com/questions/67793807/get-slack-user-token-for-slack-api
- https://docs.slack.dev/apis/web-api/
- https://api.slack.com/apps/
- https://medium.com/@hugolu87/how-to-properly-interact-with-slacks-api-the-slack-way-efbd74856991
