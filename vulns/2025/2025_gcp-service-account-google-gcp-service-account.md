---
title: 'gcp-service-account: Google (GCP) Service-account'
cve: ''
severity: 低危
type: ''
vendor: ''
product: gcp service account
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/gcp-service-account.yaml
biupoc_url: https://poc.biu.life/ti/VaXAo31NMqxyTORFcM1GnR88WoH57MSclTx7tPttypGYOHyf_WYp82HeCUti33zKnuifzDipWIfdTg18VQ
references:
- https://docs.cloud.google.com/iam/docs/service-account-overview
- https://docs.cloud.google.com/iam/docs/service-accounts-create
- https://cloud.google.com/blog/products/identity-security/understanding-gcp-service-accounts-three-common-use-cases
- https://orca.security/resources/blog/service-account-with-administrative-privileges-within-project-scope/
- https://www.skills.google/focuses/1038?parent=catalog
- https://docs.trendmicro.com/en-us/documentation/article/trend-micro-cloud-one-workload-security-gcp-account-create
- https://stackoverflow.com/questions/59114241/what-are-the-differences-between-gcp-service-accounts-and-user-accounts
- https://medium.com/@gcp.akp/the-best-practices-for-gcp-service-accounts-579195fb7764
- https://developers.google.com/shopping-content/guides/how-tos/service-accounts
- https://cloud.google.com/iam/docs/service-accounts
---

# gcp-service-account: Google (GCP) Service-account

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VaXAo31NMqxyTORFcM1GnR88WoH57MSclTx7tPttypGYOHyf_WYp82HeCUti33zKnuifzDipWIfdTg18VQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：gcp service account
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: gcp-service-account

info:
  name: Google (GCP) Service-account
  author: gaurang
  severity: low
  tags: file,keys,token,google
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "\"type\": \"service_account\""
# digest: 4a0a00473045022059deb57c0ed0d42ece8aa401d3c0123746bc4f4013e04027a4ea696edd4886b4022100c784792dcdc96f6ed342de6b99f9c015a414dcb48f1e94372ec9fba68ac60771:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcp-service-account-google-gcp-service-account.yaml`](../../pocs/2025/2025_gcp-service-account-google-gcp-service-account.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/gcp-service-account.yaml
- https://docs.cloud.google.com/iam/docs/service-account-overview
- https://docs.cloud.google.com/iam/docs/service-accounts-create
- https://cloud.google.com/blog/products/identity-security/understanding-gcp-service-accounts-three-common-use-cases
- https://orca.security/resources/blog/service-account-with-administrative-privileges-within-project-scope/
- https://www.skills.google/focuses/1038?parent=catalog
- https://docs.trendmicro.com/en-us/documentation/article/trend-micro-cloud-one-workload-security-gcp-account-create
- https://stackoverflow.com/questions/59114241/what-are-the-differences-between-gcp-service-accounts-and-user-accounts
- https://medium.com/@gcp.akp/the-best-practices-for-gcp-service-accounts-579195fb7764
- https://developers.google.com/shopping-content/guides/how-tos/service-accounts
- https://cloud.google.com/iam/docs/service-accounts
