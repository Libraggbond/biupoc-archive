---
title: 'hashicorp-consul-unauth: Hashicorp Consul API Unauthenticated'
cve: ''
severity: 中危
type: ''
vendor: hashicorp
product: Hashicorp Consul
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/hashicorp-consul-unauth.yaml
biupoc_url: https://poc.biu.life/ti/lYaZnFekfVI7JTYdrpjHL_mAWvNxa-Fo4Ga_-eaLZBLJ5R_FVfSA2qTATGUmb-zdfsSXmqTESxE5YDj4RdraF1BSYbKPDRgq
references:
- https://pentest-tools.com/vulnerabilities-exploits/hashicorp-consul-api-unauthenticated_26934
- https://www.acunetix.com/vulnerabilities/web/hashicorp-consul-api-is-accessible-without-authentication/
- https://support.hashicorp.com/hc/en-us/articles/22467862184211-Consul-Web-UI-and-API-is-Accessible-Remotely-if-not-Configured-Properly
- https://github.com/projectdiscovery/nuclei-templates/issues/11852
- https://www.tenable.com/plugins/nessus/111351
- https://github.com/owalid/consul-rce
- https://blog.pentesteracademy.com/hashicorp-consul-remote-command-execution-via-services-api-d709f8ac3960
---

# hashicorp-consul-unauth: Hashicorp Consul API Unauthenticated

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lYaZnFekfVI7JTYdrpjHL_mAWvNxa-Fo4Ga_-eaLZBLJ5R_FVfSA2qTATGUmb-zdfsSXmqTESxE5YDj4RdraF1BSYbKPDRgq) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Hashicorp Consul
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

In HashiCorp Consul's API without authentication arises when Consul is improperly secured, exposing its endpoints to unauthorized access.

## PoC

```yaml
id: hashicorp-consul-unauth
info:
  name: Hashicorp Consul API Unauthenticated
  author: pussycat0x
  severity: medium
  description: |
    In HashiCorp Consul's API without authentication arises when Consul is improperly secured, exposing its endpoints to unauthorized access.
  reference:
    - https://www.acunetix.com/vulnerabilities/web/hashicorp-consul-api-is-accessible-without-authentication/
  metadata:
    verified: true
    max-request: 1
    shodan-query: product:"Consul"
  tags: hashicorp,consul,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/v1/health/service/consul"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Node"
          - "Service"
          - "consul-network-segment"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100c4c57faf6b8b19423490d9cec2f89c48adccbce0561dbf6bdb7c1c094f3c781f02206c98e37f5cde8cffa9f24f4f8aebcfe5d019eb36a24bf4b14384beade4b15859:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_hashicorp-consul-unauth-hashicorp-consul-api-unauthenticated.yaml`](../../pocs/2025/2025_hashicorp-consul-unauth-hashicorp-consul-api-unauthenticated.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/hashicorp-consul-unauth.yaml
- https://pentest-tools.com/vulnerabilities-exploits/hashicorp-consul-api-unauthenticated_26934
- https://www.acunetix.com/vulnerabilities/web/hashicorp-consul-api-is-accessible-without-authentication/
- https://support.hashicorp.com/hc/en-us/articles/22467862184211-Consul-Web-UI-and-API-is-Accessible-Remotely-if-not-Configured-Properly
- https://github.com/projectdiscovery/nuclei-templates/issues/11852
- https://www.tenable.com/plugins/nessus/111351
- https://github.com/owalid/consul-rce
- https://blog.pentesteracademy.com/hashicorp-consul-remote-command-execution-via-services-api-d709f8ac3960
