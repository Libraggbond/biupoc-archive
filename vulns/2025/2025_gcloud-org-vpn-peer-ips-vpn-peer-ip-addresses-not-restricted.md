---
title: 'gcloud-org-vpn-peer-ips: VPN Peer IP Addresses Not Restricted'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-org-vpn-peer-ips
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-vpn-peer-ips.yaml
biupoc_url: https://poc.biu.life/ti/82wG_jtv4kdoYerK3yZJIppqHTp7nsMR-VC7_F5XXcPe2D8hmbnsB0gXo72sMQFgHVEEvOSACw3n3RPEqpS25pTUxob8KixBusgghGQEXYB7HO0
references:
- https://cloud.google.com/network-connectivity/docs/vpn/how-to/restrict-peer-ip-addresses
- https://cloud.google.com/blog/topics/developers-practitioners/limiting-public-ips-google-cloud
- https://www.binadox.com/blog/binadox-article-restrict-vpn-peer-ips/
- https://docs.cloud.google.com/network-connectivity/docs/vpn/concepts/overview
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/13018474480
---

# gcloud-org-vpn-peer-ips: VPN Peer IP Addresses Not Restricted

> 数据来源：[BiuPoC](https://poc.biu.life/ti/82wG_jtv4kdoYerK3yZJIppqHTp7nsMR-VC7_F5XXcPe2D8hmbnsB0gXo72sMQFgHVEEvOSACw3n3RPEqpS25pTUxob8KixBusgghGQEXYB7HO0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-org-vpn-peer-ips
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that only trusted IPv4 addresses can be configured as VPN peer IPs within your Google Cloud organization. By enforcing the "Restrict VPN Peer IPs" constraint policy, you can control the IP addresses that can be configured as VPN peer IPs within your Google Cloud organization in order to meet security and compliance requirements.

## PoC

```yaml
id: gcloud-org-vpn-peer-ips

info:
  name: VPN Peer IP Addresses Not Restricted
  author: princechaddha
  severity: medium
  description: |
    Ensure that only trusted IPv4 addresses can be configured as VPN peer IPs within your Google Cloud organization. By enforcing the "Restrict VPN Peer IPs" constraint policy, you can control the IP addresses that can be configured as VPN peer IPs within your Google Cloud organization in order to meet security and compliance requirements.
  impact: |
    By default, any IP address can be a VPN peer IP for a Virtual Private Cloud (VPC) network. Without restrictions, this could allow unauthorized or malicious networks to establish VPN connections with your VPC.
  remediation: |
    Configure the "Restrict VPN Peer IPs" policy at the organization level to explicitly specify which IPv4 addresses can be configured as VPN peer IPs. Use space-separated IP addresses in the policy configuration.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ResourceManager/restrict-vpn-peer-ips.html
    - https://cloud.google.com/vpc/docs/using-vpn
  tags: cloud,devops,gcp,gcloud,resourcemanager,security,networking,vpn,gcp-cloud-config

flow: |
  code(1)
  for(let orgId of iterate(template.orgIds)){
    set("orgId", orgId)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      gcloud organizations list --format="json(name)"

    extractors:
      - type: json
        name: orgIds
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud alpha resource-manager org-policies describe compute.restrictVpnPeerIPs --organization=$orgId --effective --format="json(listPolicy.allValues)"

    matchers:
      - type: word
        words:
          - "ALLOW"

    extractors:
      - type: dsl
        dsl:
          - '"Organization " + orgId + " has not restricted VPN peer IP addresses, allowing any IP to be configured as a VPN peer"'
# digest: 4a0a004730450220760c65072a3b56239cad505050dab2d14e235acfd25afad31ee03cfbe7be2747022100ceb3ce394ae0c2de1dc76a84edaa0a8ec9d6a304606712cdd0e6507bb66b9dfa:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-org-vpn-peer-ips-vpn-peer-ip-addresses-not-restricted.yaml`](../../pocs/2025/2025_gcloud-org-vpn-peer-ips-vpn-peer-ip-addresses-not-restricted.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-vpn-peer-ips.yaml
- https://cloud.google.com/network-connectivity/docs/vpn/how-to/restrict-peer-ip-addresses
- https://cloud.google.com/blog/topics/developers-practitioners/limiting-public-ips-google-cloud
- https://www.binadox.com/blog/binadox-article-restrict-vpn-peer-ips/
- https://docs.cloud.google.com/network-connectivity/docs/vpn/concepts/overview
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/13018474480
