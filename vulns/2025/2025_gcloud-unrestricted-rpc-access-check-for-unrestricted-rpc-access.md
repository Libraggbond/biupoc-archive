---
title: 'gcloud-unrestricted-rpc-access: Check for Unrestricted RPC Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-rpc-access.yaml
biupoc_url: https://poc.biu.life/ti/vCwI2lxV3OGJ7KCAb84QCguhfTTdHFLHwUbuYO1MNY3TxzdYkilAAGCdCuumjFJZFjVK7O7yuPuGJRoPuTx-xaKp_F_Jrl2OLbxj16I
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-rpc-access.yaml
- https://cloud-kb.sentinelone.com/migration/open-rpc
- https://cve.imfht.com/poc_detail/0e2410521b24cd6017f05119dac55e1bd4092587
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudVPC/unrestricted-smtp-access.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-smtp-access.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-outbound-access.yaml
---

# gcloud-unrestricted-rpc-access: Check for Unrestricted RPC Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vCwI2lxV3OGJ7KCAb84QCguhfTTdHFLHwUbuYO1MNY3TxzdYkilAAGCdCuumjFJZFjVK7O7yuPuGJRoPuTx-xaKp_F_Jrl2OLbxj16I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Google Cloud VPC network firewall rules do not allow unrestricted access (0.0.0.0/0 on TCP port 135). Restrict access to trusted IP addresses or ranges to reduce the attack surface and protect virtual machine (VM) instances targeted by these firewall rules.

## PoC

```yaml
id: gcloud-unrestricted-rpc-access

info:
  name: Check for Unrestricted RPC Access
  author: princechaddha
  severity: high
  description: |
    Ensure that Google Cloud VPC network firewall rules do not allow unrestricted access (0.0.0.0/0 on TCP port 135). Restrict access to trusted IP addresses or ranges to reduce the attack surface and protect virtual machine (VM) instances targeted by these firewall rules.
  impact: |
    Allowing unrestricted access to TCP port 135 exposes resources to potential brute-force or unauthorized access attacks leveraging RPC communications.
  remediation: |
    Update your VPC firewall rules to allow RPC traffic only from trusted IP addresses or ranges.
  reference:
    - https://cloud.google.com/vpc/docs/firewalls
  tags: cloud,devops,gcp,gcloud,vpc,firewall,security,rpc,gcp-cloud-config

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
            allowed.ports.includes("135")
          )
        ) {
          insecureRules.push(rule.name);
        }
      }

      if (insecureRules.length > 0) {
        Export(`The firewall rules in network ${template.networkName} of project ${template.projectId} allow unrestricted RPC access: ${insecureRules.join(", ")}`);
      }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 490a0046304402201594f71c3457cd1aa379086c0031343e6df8db5842382518293c4fda4f53574f022051429ceed09b8fc79e3faef520ad101ee69c2beb6da97dbb76935ac83d48b187:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-unrestricted-rpc-access-check-for-unrestricted-rpc-access.yaml`](../../pocs/2025/2025_gcloud-unrestricted-rpc-access-check-for-unrestricted-rpc-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-rpc-access.yaml
- https://cloud-kb.sentinelone.com/migration/open-rpc
- https://cve.imfht.com/poc_detail/0e2410521b24cd6017f05119dac55e1bd4092587
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudVPC/unrestricted-smtp-access.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-smtp-access.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-outbound-access.yaml
