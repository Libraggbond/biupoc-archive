---
title: 'vpn-tunnel-down: AWS VPN Tunnel Down'
cve: ''
severity: 高危
type: ''
vendor: ''
product: AWS VPN Tunnel Down
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/vpc/vpn-tunnel-down.yaml
biupoc_url: https://poc.biu.life/ti/e9jjRhtsj9RwFpSvpJ7Uh9qBYmuGenu_A1bQANCnCYfVx1Rt9qGt7ZD3UsRl4SrMHLzwWijM3w
references:
- https://repost.aws/knowledge-center/aws-site-to-site-vpn-down
- https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/VPNTunnelConnectivityTroubleshooting.html
- https://repost.aws/knowledge-center/vpn-down-ipsec-up
- https://docs.aws.amazon.com/vpn/latest/s2svpn/Troubleshooting.html
- https://oneuptime.com/blog/post/2026-02-12-troubleshoot-site-to-site-vpn-connectivity/view
- https://docs.aws.amazon.com/vpn/latest/s2svpn/Generic_Troubleshooting_noBGP.html
- https://repost.aws/knowledge-center/vpn-logs-tunnel-connection
- https://repost.aws/knowledge-center/check-vpn-tunnel-status
- https://docs.aws.amazon.com/vpn/latest/s2svpn/VPNTunnels.html
- https://serverfault.com/questions/554877/aws-vpn-tunnel-going-down-without-traffic
- https://docs.aws.amazon.com/vpn/latest/s2svpn/monitoring-cloudwatch-vpn.html
- https://docs.aws.amazon.com/vpn/latest/s2svpn/creating-alarms-vpn.html
---

# vpn-tunnel-down: AWS VPN Tunnel Down

> 数据来源：[BiuPoC](https://poc.biu.life/ti/e9jjRhtsj9RwFpSvpJ7Uh9qBYmuGenu_A1bQANCnCYfVx1Rt9qGt7ZD3UsRl4SrMHLzwWijM3w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：AWS VPN Tunnel Down
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensures AWS VPN tunnels are in an UP state, facilitating uninterrupted network traffic through the Virtual Private Network.

## PoC

```yaml
id: vpn-tunnel-down
info:
  name: AWS VPN Tunnel Down
  author: princechaddha
  severity: high
  description: |
    Ensures AWS VPN tunnels are in an UP state, facilitating uninterrupted network traffic through the Virtual Private Network.
  impact: |
    If a VPN tunnel is DOWN, it could disrupt network connectivity and access to resources in your VPC, impacting business operations.
  remediation: |
    Monitor VPN tunnel status via the AWS Management Console or CLI. If a tunnel is DOWN, troubleshoot according to AWS documentation and ensure redundancy by configuring multiple tunnels.
  reference:
    - https://docs.aws.amazon.com/vpn/latest/s2svpn/VPNConnections.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,vpn,aws-cloud-config
variables:
  region: "us-east-1"

flow: |
  code(1)
  for(let VpnConnectionIds of iterate(template.vpnconnactions)){
    set("vpnid", VpnConnectionIds)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws ec2 describe-vpn-connections --region $region --filters "Name=state,Values=available" --query 'VpnConnections[*].VpnConnectionId' --output json

    extractors:
      - type: json
        name: vpnconnactions
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
         aws ec2 describe-vpn-connections --region $region --vpn-connection-ids $vpnid --query 'VpnConnections[*].VgwTelemetry[*].Status[]'

    matchers:
      - type: word
        words:
          - "DOWN"

    extractors:
      - type: dsl
        dsl:
          - 'vpnid + " VPN tunnel is down"'
# digest: 490a0046304402205e94efebf0467b3bfb7a7aecf9fdad9b2951ebcee018f10d63cb117c4a91617902202504d982be5f870195bf3c5a8ace855d2c26eca25ea383c1a22d9e5fc63784cf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_vpn-tunnel-down-aws-vpn-tunnel-down.yaml`](../../pocs/2025/2025_vpn-tunnel-down-aws-vpn-tunnel-down.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/vpc/vpn-tunnel-down.yaml
- https://repost.aws/knowledge-center/aws-site-to-site-vpn-down
- https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/VPNTunnelConnectivityTroubleshooting.html
- https://repost.aws/knowledge-center/vpn-down-ipsec-up
- https://docs.aws.amazon.com/vpn/latest/s2svpn/Troubleshooting.html
- https://oneuptime.com/blog/post/2026-02-12-troubleshoot-site-to-site-vpn-connectivity/view
- https://docs.aws.amazon.com/vpn/latest/s2svpn/Generic_Troubleshooting_noBGP.html
- https://repost.aws/knowledge-center/vpn-logs-tunnel-connection
- https://repost.aws/knowledge-center/check-vpn-tunnel-status
- https://docs.aws.amazon.com/vpn/latest/s2svpn/VPNTunnels.html
- https://serverfault.com/questions/554877/aws-vpn-tunnel-going-down-without-traffic
- https://docs.aws.amazon.com/vpn/latest/s2svpn/monitoring-cloudwatch-vpn.html
- https://docs.aws.amazon.com/vpn/latest/s2svpn/creating-alarms-vpn.html
