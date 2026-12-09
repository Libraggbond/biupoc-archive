---
title: 'gcloud-unrestricted-ftp-access: Check for Unrestricted FTP Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-ftp-access.yaml
biupoc_url: https://poc.biu.life/ti/zymd-hl4sRf-QHDPQyiho6ItisrUs-iZR_0dx0U5c_lFjXUSLloW9y95wKvTjb0a0l9n-Sv87E_-3cciCnPopieD-8nTsBAWO85NVok
references:
- https://cve.imfht.com/poc_detail/d2cc3c88d904803f0ba13c9517987eb03f3990ff
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/gcp/firewall_ingress_allows_unrestricted_ftp_access/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-networking-policies/ensure-gcp-google-compute-firewall-ingress-does-not-allow-ftp-port-20-access
- https://cloud-kb.sentinelone.com/open-ftp
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-smtp-access.yaml
---

# gcloud-unrestricted-ftp-access: Check for Unrestricted FTP Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zymd-hl4sRf-QHDPQyiho6ItisrUs-iZR_0dx0U5c_lFjXUSLloW9y95wKvTjb0a0l9n-Sv87E_-3cciCnPopieD-8nTsBAWO85NVok) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Virtual Private Cloud (VPC) firewall rules do not allow unrestricted access (0.0.0.0/0) on TCP ports 20 and 21. Restrict FTP traffic to trusted IP addresses or IP ranges to reduce the attack surface and enhance security.

## PoC

```yaml
id: gcloud-unrestricted-ftp-access

info:
  name: Check for Unrestricted FTP Access
  author: princechaddha
  severity: high
  description: |
    Ensure that Virtual Private Cloud (VPC) firewall rules do not allow unrestricted access (0.0.0.0/0) on TCP ports 20 and 21. Restrict FTP traffic to trusted IP addresses or IP ranges to reduce the attack surface and enhance security.
  impact: |
    Allowing unrestricted access to TCP ports 20 and 21 exposes FTP servers to potential brute-force or unauthorized access attacks.
  remediation: |
    Update your VPC firewall rules to allow FTP traffic only from trusted IP addresses or ranges.
  reference:
    - https://cloud.google.com/vpc/docs/firewalls
  tags: cloud,devops,gcp,gcloud,vpc,firewall,ftp,security,networking,gcp-cloud-config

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
            (allowed.ports.includes("20") || allowed.ports.includes("21"))
          )
        ) {
          insecureRules.push(rule.name);
        }
      }

      if (insecureRules.length > 0) {
        Export(`The firewall rules in network ${template.networkName} of project ${template.projectId} allow unrestricted FTP access: ${insecureRules.join(", ")}`);
      }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a004730450221009ff90f4d2816e588838d8b778987c09086ddbfddc2f9c7b4d131273bb177ab000220074b72e56a715b53ad84a576b95059770f0dda952d2385900db8182ab6c67675:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-unrestricted-ftp-access-check-for-unrestricted-ftp-access.yaml`](../../pocs/2025/2025_gcloud-unrestricted-ftp-access-check-for-unrestricted-ftp-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-ftp-access.yaml
- https://cve.imfht.com/poc_detail/d2cc3c88d904803f0ba13c9517987eb03f3990ff
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/gcp/firewall_ingress_allows_unrestricted_ftp_access/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-networking-policies/ensure-gcp-google-compute-firewall-ingress-does-not-allow-ftp-port-20-access
- https://cloud-kb.sentinelone.com/open-ftp
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-smtp-access.yaml
