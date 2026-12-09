---
title: 'gcloud-unrestricted-outbound-access: Check for Unrestricted Outbound Access on All Ports'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-outbound-access.yaml
biupoc_url: https://poc.biu.life/ti/npKAxz5rHpV7RAh_4t6Ksbr7WqEz8TbC5ZkmoX3DzFghWE5_iNRw4uCPTQk1kkudMNZWPNND2_imeSZTZGyMmrGzT27d_PA_m5LgzSwAdy7_Ui_lkMlGTzbny2e6SYU
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-outbound-access.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudVPC/unrestricted-outbound-access.html
- https://paladincloud.io/docs/gcp-policy/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/
---

# gcloud-unrestricted-outbound-access: Check for Unrestricted Outbound Access on All Ports

> 数据来源：[BiuPoC](https://poc.biu.life/ti/npKAxz5rHpV7RAh_4t6Ksbr7WqEz8TbC5ZkmoX3DzFghWE5_iNRw4uCPTQk1kkudMNZWPNND2_imeSZTZGyMmrGzT27d_PA_m5LgzSwAdy7_Ui_lkMlGTzbny2e6SYU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Check your Google Cloud VPC network firewall for any egress rules that allow unrestricted access (0.0.0.0/0) to any TCP/UDP ports. Restrict outbound traffic to only those IP addresses and/or IP ranges that require it in order to implement the principle of least privilege and reduce the attack surface.

## PoC

```yaml
id: gcloud-unrestricted-outbound-access

info:
  name: Check for Unrestricted Outbound Access on All Ports
  author: princechaddha
  severity: high
  description: |
    Check your Google Cloud VPC network firewall for any egress rules that allow unrestricted access (0.0.0.0/0) to any TCP/UDP ports. Restrict outbound traffic to only those IP addresses and/or IP ranges that require it in order to implement the principle of least privilege and reduce the attack surface.
  impact: |
    Allowing unrestricted outbound access on all ports increases the risk of data exfiltration and potential exploitation of cloud resources.
  remediation: |
    Update your VPC firewall rules to restrict outbound traffic to trusted IP addresses and ports only.
  reference:
    - https://cloud.google.com/vpc/docs/firewalls
  tags: cloud,devops,gcp,gcloud,vpc,firewall,security,networking,gcp-cloud-config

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
      gcloud compute firewall-rules list --filter network=$networkName --sort-by priority --format="json(name,disabled,direction,destinationRanges,allowed[].ports)"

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
          rule.direction === "EGRESS" &&
          Array.isArray(rule.destinationRanges) && rule.destinationRanges.includes("0.0.0.0/0") &&
          Array.isArray(rule.allowed) &&
          rule.allowed.some(allowed =>
            Array.isArray(allowed.ports) &&
            (allowed.ports.includes("0-65535") || allowed.ports.some(port => port.startsWith("tcp:0-") || port.startsWith("udp:0-")))
          )
        ) {
          insecureRules.push(rule.name);
        }
      }

      if (insecureRules.length > 0) {
        Export(`The firewall rules in network ${template.networkName} of project ${template.projectId} allow unrestricted outbound access on all ports: ${insecureRules.join(", ")}`);
      }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a0047304502205b6b56ab0cfddd7d7dd5709871ffbd78482b86a25fc097fab7999d4f5e4556050221009c663a2a02fe85a229371fe8c536dd5157538a5cfc5ea7c86541db7108c13625:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-unrestricted-outbound-access-check-for-unrestricted-outbound-access-on-all-ports.yaml`](../../pocs/2025/2025_gcloud-unrestricted-outbound-access-check-for-unrestricted-outbound-access-on-all-ports.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/vpc/gcloud-unrestricted-outbound-access.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudVPC/unrestricted-outbound-access.html
- https://paladincloud.io/docs/gcp-policy/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/
