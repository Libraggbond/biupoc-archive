---
title: 'gcloud-unrestricted-smtp-access: Check for Unrestricted SMTP Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-smtp-access.yaml
biupoc_url: https://poc.biu.life/ti/MKt9Mh5nDx1gSgF_K-6t_TkhlV_R02S9m3QP9Sxl5lq7x2kE6pxxrxTeKQKAvf5EMc3U9j4DoL0Zf-VJnTO1KZKvJCLZgvSOVOYaI1SrKg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-smtp-access.yaml
---

# gcloud-unrestricted-smtp-access: Check for Unrestricted SMTP Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MKt9Mh5nDx1gSgF_K-6t_TkhlV_R02S9m3QP9Sxl5lq7x2kE6pxxrxTeKQKAvf5EMc3U9j4DoL0Zf-VJnTO1KZKvJCLZgvSOVOYaI1SrKg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Google Cloud VPC network firewall rules do not allow unrestricted access (0.0.0.0/0 on TCP port 25). Restrict access to trusted IP addresses or ranges to reduce the risk of security threats for the SMTP server instances associated with these firewall rules.

## PoC

```yaml
id: gcloud-unrestricted-smtp-access

info:
  name: Check for Unrestricted SMTP Access
  author: princechaddha
  severity: high
  description: |
    Ensure that Google Cloud VPC network firewall rules do not allow unrestricted access (0.0.0.0/0 on TCP port 25). Restrict access to trusted IP addresses or ranges to reduce the risk of security threats for the SMTP server instances associated with these firewall rules.
  impact: |
    Allowing unrestricted access to TCP port 25 exposes SMTP servers to potential brute-force or unauthorized access attacks.
  remediation: |
    Update your VPC firewall rules to allow SMTP traffic only from trusted IP addresses or ranges.
  reference:
    - https://cloud.google.com/vpc/docs/firewalls
  tags: cloud,devops,gcp,gcloud,vpc,firewall,security,smtp,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let networkName of iterate(template.networks)){
      set("networkName", networkName)
      code(3)
      set("firewallRules", template.firewallRules)
      javascript(1)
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
      gcloud compute firewall-rules list --filter network=$networkName --sort-by priority --format="json(name,disabled,direction,sourceRanges,allowed[].ports)"

    extractors:
      - type: json
        name: firewallRules
        internal: true
        json:
          - '.[]'

javascript:
  - code: |
      let firewallRules = template.firewallRules;
      if (typeof firewallRules === "string") {
        firewallRules = JSON.parse(firewallRules);
      }

      let insecureRules = [];
      for (let rule of firewallRules) {
        if (
          rule.disabled === false &&
          rule.direction === "INGRESS" &&
          Array.isArray(rule.sourceRanges) && rule.sourceRanges.includes("0.0.0.0/0") &&
          Array.isArray(rule.allowed) &&
          rule.allowed.some(allowed =>
            Array.isArray(allowed.ports) &&
            (allowed.ports.includes("25"))
          )
        ) {
          insecureRules.push(rule.name);
        }
      }

      if (insecureRules.length > 0) {
        Export(`The firewall rules in network ${template.networkName} of project ${template.projectId} allow unrestricted SMTP access: ${insecureRules.join(", ")}`);
      }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 490a004630440220629e7d3ee3ebe84f18f4fb00672217da932d1923766dfe3dc4038fee4c4aa008022010253d017d266970e3367246c29940b28086f50c6758ed8bc49cf02ded58db0b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-unrestricted-smtp-access-check-for-unrestricted-smtp-access.yaml`](../../pocs/2025/2025_gcloud-unrestricted-smtp-access-check-for-unrestricted-smtp-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-smtp-access.yaml
