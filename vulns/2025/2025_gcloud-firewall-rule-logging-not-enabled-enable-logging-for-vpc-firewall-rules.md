---
title: 'gcloud-firewall-rule-logging-not-enabled: Enable Logging for VPC Firewall Rules'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-firewall-rule-logging-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/oq5isPzcUPeHPYc_87FgHFSLt1qDuT1KBLRGBWOfM9J0Ep7gvhtYedLQl6aOGTVliOrMIYKnJ_iSGI0tRhqKxnDUbrHce0e3LMznl5FRwwKTbH82XdnMrRY
references:
- https://docs.cloud.google.com/vpc/docs/firewall-rules-logging
- https://docs.cloud.google.com/firewall/docs/manage-firewall-policy-rules-logging
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudVPC/enable-firewall-rule-logging.html
- https://cloud.google.com/blog/products/identity-security/google-cloud-firewall-rules-logging-how-and-why-you-should-use-it
- https://docs.cloud.google.com/firewall/docs/troubleshoot/firewall-policies-logs
- https://serverfault.com/questions/850269/does-google-cloud-firewall-log-allows-and-denies
- https://www.binadox.com/blog/binadox-article-enable-firewall-rule-logging/
- https://turbot.com/guardrails/guardrails/blog/2021/05/gcp-firewall-rule-logging
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/google/logging/vpc-firewall-rule-logging.md
- https://cloud-kb.sentinelone.com/firewall-rule-logs-disabled
---

# gcloud-firewall-rule-logging-not-enabled: Enable Logging for VPC Firewall Rules

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oq5isPzcUPeHPYc_87FgHFSLt1qDuT1KBLRGBWOfM9J0Ep7gvhtYedLQl6aOGTVliOrMIYKnJ_iSGI0tRhqKxnDUbrHce0e3LMznl5FRwwKTbH82XdnMrRY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Enable Virtual Private Cloud (VPC) firewall rule logging for each firewall rule whose connections you need to log. Firewall rule logging provides valuable insights into the source and destination of traffic, protocols, ports, and actions taken by the rules.

## PoC

```yaml
id: gcloud-firewall-rule-logging-not-enabled

info:
  name: Enable Logging for VPC Firewall Rules
  author: princechaddha
  severity: medium
  description: |
    Enable Virtual Private Cloud (VPC) firewall rule logging for each firewall rule whose connections you need to log. Firewall rule logging provides valuable insights into the source and destination of traffic, protocols, ports, and actions taken by the rules.
  impact: |
    Without firewall rule logging, it is difficult to analyze and monitor network traffic, making it challenging to troubleshoot and ensure compliance with security policies.
  remediation: |
    Enable logging for your VPC firewall rules to capture connection details, including traffic source, destination, and actions taken by the rules.
  reference:
    - https://cloud.google.com/vpc/docs/using-firewall-rules-logging
  tags: cloud,devops,gcp,gcloud,google-cloud-vpc,firewall-logging,security,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let network of iterate(template.networks)){
      set("networkName", network)
      code(3)
    }
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      gcloud projects list --format="json(projectId)"

    extractors:
      - type: json
        name: projectIds
        internal: true
        json:
          - '.[].projectId'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute networks list --project $projectId --format="json(name)"

    extractors:
      - type: json
        name: networks
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute firewall-rules list --filter="network=$networkName" --sort-by="priority" --format="json(name,disabled,direction,logConfig)"

    matchers:
      - type: word
        words:
          - '"enable": false'
          - '"disabled": false'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - '"The firewall rule " + name + " in network " + networkName + " in project " + projectId + " does not have logging enabled."'
# digest: 4b0a00483046022100d5031c3dce754710cfcafe6f799a9421188b95c712f5d77b1b35c6783f1e22ad022100f9a2fbc7b3b8384572f1e2885ea08397e6567d15ead3f3208344aa4884d56f45:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-firewall-rule-logging-not-enabled-enable-logging-for-vpc-firewall-rules.yaml`](../../pocs/2025/2025_gcloud-firewall-rule-logging-not-enabled-enable-logging-for-vpc-firewall-rules.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-firewall-rule-logging-not-enabled.yaml
- https://docs.cloud.google.com/vpc/docs/firewall-rules-logging
- https://docs.cloud.google.com/firewall/docs/manage-firewall-policy-rules-logging
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudVPC/enable-firewall-rule-logging.html
- https://cloud.google.com/blog/products/identity-security/google-cloud-firewall-rules-logging-how-and-why-you-should-use-it
- https://docs.cloud.google.com/firewall/docs/troubleshoot/firewall-policies-logs
- https://serverfault.com/questions/850269/does-google-cloud-firewall-log-allows-and-denies
- https://www.binadox.com/blog/binadox-article-enable-firewall-rule-logging/
- https://turbot.com/guardrails/guardrails/blog/2021/05/gcp-firewall-rule-logging
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/google/logging/vpc-firewall-rule-logging.md
- https://cloud-kb.sentinelone.com/firewall-rule-logs-disabled
