---
title: 'slack-webhook: Slack Webhook'
cve: ''
severity: 高危
type: ''
vendor: ''
product: slack webhook
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/slack-webhook.yaml
biupoc_url: https://poc.biu.life/ti/2vSqw_THuDxz_7OgUh0T9EWMmGOYuIlMLcn8braCjUr0CVHOKc06A9sDR9dm
references:
- https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks
- https://slack.com/marketplace/A0F7XDUAZ-incoming-webhooks
- https://api.slack.com/apps
- https://help.zscaler.com/zdx/slack-webhook-configuration-guide
- https://amanranjanverma.medium.com/how-to-create-a-webhook-url-for-a-slack-channel-b5b58b1d208a
- https://www.svix.com/resources/guides/how-to-get-slack-webhook-url/
- https://docs.netapp.com/us-en/data-infrastructure-insights/task_webhook_example_slack.html
- https://docs.slack.dev/tools/node-slack-sdk/webhook
- https://hookdeck.com/webhooks/platforms/guide-to-slack-webhooks-features-and-best-practices
- https://www.m.io/blog/slack-webhooks
---

# slack-webhook: Slack Webhook

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2vSqw_THuDxz_7OgUh0T9EWMmGOYuIlMLcn8braCjUr0CVHOKc06A9sDR9dm) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：slack webhook
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: slack-webhook

info:
  name: Slack Webhook
  author: gaurang
  severity: high
  tags: file,keys,token,slack
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "https://hooks.slack.com/services/T[0-9A-Za-z\\-_]{8}/B[0-9A-Za-z\\-_]{8}/[0-9A-Za-z\\-_]{24}"
# digest: 4a0a00473045022100acb1e0ad730ac7275e36239cac95b6afc5ce2b08a40352f8ab1f1f6ff8f122bd022057bc99041ec061901a6b292a8eee7104dcb6b01e1cb38a19b0c87dfc3ddeff20:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_slack-webhook-slack-webhook.yaml`](../../pocs/2025/2025_slack-webhook-slack-webhook.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/slack-webhook.yaml
- https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks
- https://slack.com/marketplace/A0F7XDUAZ-incoming-webhooks
- https://api.slack.com/apps
- https://help.zscaler.com/zdx/slack-webhook-configuration-guide
- https://amanranjanverma.medium.com/how-to-create-a-webhook-url-for-a-slack-channel-b5b58b1d208a
- https://www.svix.com/resources/guides/how-to-get-slack-webhook-url/
- https://docs.netapp.com/us-en/data-infrastructure-insights/task_webhook_example_slack.html
- https://docs.slack.dev/tools/node-slack-sdk/webhook
- https://hookdeck.com/webhooks/platforms/guide-to-slack-webhooks-features-and-best-practices
- https://www.m.io/blog/slack-webhooks
