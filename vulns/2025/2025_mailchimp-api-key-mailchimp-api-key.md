---
title: 'mailchimp-api-key: Mailchimp API Key'
cve: ''
severity: 高危
type: ''
vendor: ''
product: mailchimp-api-key
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/mailchimp-api.yaml
biupoc_url: https://poc.biu.life/ti/r6py9PdVJkIDXcEv6IFfeDtMwmfBQKWNkF6WDhbBtu5PzRIrRcZx8wQpxIwHA6E776Yw32Q9
references:
- https://mailchimp.com/help/about-api-keys/
- https://mailchimp.com/developer/marketing/guides/quick-start/
- https://www.merge.dev/blog/mailchimp-api-key
- https://help.keragon.com/hc/en-us/articles/22157547502994-How-to-find-your-Mailchimp-API-Key
- https://trgarts.com/knowledge/how-to-provide-your-mailchimp-api-key
- https://mailchimp.com/resources/api-keys/
- https://help.feature.fm/articles/31898789524365-Generate-and-Retrieve-API-Keys-from-MailChimp-or-Active-Campaign-for-Email-Integration
- https://support.manatal.com/docs/finding-mailchimp-api-key
---

# mailchimp-api-key: Mailchimp API Key

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r6py9PdVJkIDXcEv6IFfeDtMwmfBQKWNkF6WDhbBtu5PzRIrRcZx8wQpxIwHA6E776Yw32Q9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：mailchimp-api-key
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: mailchimp-api-key

info:
  name: Mailchimp API Key
  author: gaurang
  severity: high
  tags: keys,file,token,mailchimp
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "[0-9a-f]{32}-us[0-9]{1,2}"
# digest: 490a00463044022059b272668ba46de1a14799f6eea3a44aa2136d540e266b10c6b42716410121fa02202c2f06723df6d3f249d9843498d1c05f1cf84362a339415a7b30576546c20544:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mailchimp-api-key-mailchimp-api-key.yaml`](../../pocs/2025/2025_mailchimp-api-key-mailchimp-api-key.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/mailchimp-api.yaml
- https://mailchimp.com/help/about-api-keys/
- https://mailchimp.com/developer/marketing/guides/quick-start/
- https://www.merge.dev/blog/mailchimp-api-key
- https://help.keragon.com/hc/en-us/articles/22157547502994-How-to-find-your-Mailchimp-API-Key
- https://trgarts.com/knowledge/how-to-provide-your-mailchimp-api-key
- https://mailchimp.com/resources/api-keys/
- https://help.feature.fm/articles/31898789524365-Generate-and-Retrieve-API-Keys-from-MailChimp-or-Active-Campaign-for-Email-Integration
- https://support.manatal.com/docs/finding-mailchimp-api-key
