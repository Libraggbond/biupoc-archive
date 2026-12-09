---
title: 'zapier-webhook: Zapier Webhook'
cve: ''
severity: 高危
type: ''
vendor: ''
product: zapier-webhook
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/zapier-webhook.yaml
biupoc_url: https://poc.biu.life/ti/T0yvCCpxdxXgBiPveYl8IJs_6zzUTVvDcMPp4GYAgqq45nNGhskoFIyTfq_sgQ
references:
- https://zapier.com/apps/webhook/integrations
- https://zapier.com/blog/what-are-webhooks/
- https://zapier.com/features/webhooks
- https://help.zapier.com/hc/en-us/articles/8496083355661-How-to-get-started-with-Webhooks-by-Zapier
- https://help.zapier.com/hc/en-us/articles/8496288690317-Trigger-Zaps-from-webhooks
- https://help.zapier.com/hc/en-us/articles/8496326446989-Send-webhooks-in-Zaps
- https://university.mindstudio.ai/docs/building-ai-agents/blocks-reference/zapier-webhook
- https://zapier.com/apps/webhook
- https://community.zapier.com/code-webhooks-52/zapier-webhook-response-40633
---

# zapier-webhook: Zapier Webhook

> 数据来源：[BiuPoC](https://poc.biu.life/ti/T0yvCCpxdxXgBiPveYl8IJs_6zzUTVvDcMPp4GYAgqq45nNGhskoFIyTfq_sgQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：zapier-webhook
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: zapier-webhook

info:
  name: Zapier Webhook
  author: Devang-Solanki
  severity: high
  reference:
    - https://github.com/streaak/keyhacks#Zapier-Webhook-Token
    - https://docs.gitguardian.com/secrets-detection/detectors/specifics/zapier_webhook_url
  tags: file,keys,token,zapier
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - 'https://(?:www.)?hooks\.zapier\.com/hooks/catch/[A-Za-z0-9]+/[A-Za-z0-9]+/'
# digest: 4a0a0047304502202bc104b78cc4e1ca62056c6494473f3a8d5cb09a976a95370b2eb66cf12d6cc1022100c5aa8162d1117b27c3ba6b73aedcfe26faaaa114ade9a28bde3f0a36315932d9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_zapier-webhook-zapier-webhook.yaml`](../../pocs/2025/2025_zapier-webhook-zapier-webhook.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/zapier-webhook.yaml
- https://zapier.com/apps/webhook/integrations
- https://zapier.com/blog/what-are-webhooks/
- https://zapier.com/features/webhooks
- https://help.zapier.com/hc/en-us/articles/8496083355661-How-to-get-started-with-Webhooks-by-Zapier
- https://help.zapier.com/hc/en-us/articles/8496288690317-Trigger-Zaps-from-webhooks
- https://help.zapier.com/hc/en-us/articles/8496326446989-Send-webhooks-in-Zaps
- https://university.mindstudio.ai/docs/building-ai-agents/blocks-reference/zapier-webhook
- https://zapier.com/apps/webhook
- https://community.zapier.com/code-webhooks-52/zapier-webhook-response-40633
