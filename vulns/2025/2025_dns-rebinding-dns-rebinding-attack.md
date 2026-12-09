---
title: 'dns-rebinding: DNS Rebinding Attack'
cve: ''
severity: ''
type: ''
vendor: ''
product: DNS Rebinding
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/dns/dns-rebinding.yaml
biupoc_url: https://poc.biu.life/ti/qjJ-m0X2wGi9C4mxBl8JuLeY9iE2QxPhj0u3blkqytw_7yxMamDutsNy-8oSHzyHsljEzg
references:
- https://en.wikipedia.org/wiki/DNS_rebinding
- https://www.paloaltonetworks.com/cyberpedia/what-is-dns-rebinding
- https://www.akamai.com/glossary/what-is-dns-rebinding
- https://github.blog/security/application-security/dns-rebinding-attacks-explained-the-lookup-is-coming-from-inside-the-house/
- https://medium.com/@brannondorsey/attacking-private-networks-from-the-internet-with-dns-rebinding-ea7098a2d325
- https://docs.netgate.com/pfsense/en/latest/services/dns/rebinding.html
- https://www.sonicwall.com/support/technical-documentation/docs/sonicos-7-0-0-0-dns/Content/Settings/dns-ipv4-rebindingattackprevention.htm
- https://payatu.com/blog/dns-rebinding/
- https://www.intruder.io/research/we-hacked-ourselves-with-dns-rebinding
- https://controld.com/blog/what-is-dns-rebinding-and-why-should-you-care/
- https://web.eecs.umich.edu/~aprakash/eecs588/handouts/dns-rebinding.pdf
- https://capec.mitre.org/data/definitions/275.html
- https://forum.gl-inet.com/t/what-is-dns-rebinding/38845
---

# dns-rebinding: DNS Rebinding Attack

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qjJ-m0X2wGi9C4mxBl8JuLeY9iE2QxPhj0u3blkqytw_7yxMamDutsNy-8oSHzyHsljEzg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：DNS Rebinding
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects DNS Rebinding attacks by checking if the DNS response contains a private IPv4 or IPv6 address.

## PoC

```yaml
id: dns-rebinding
info:
  name: DNS Rebinding Attack
  author: ricardomaia
  severity: unknown
  description: |
    Detects DNS Rebinding attacks by checking if the DNS response contains a private IPv4 or IPv6 address.
  reference:
    - https://capec.mitre.org/data/definitions/275.html
    - https://payatu.com/blog/dns-rebinding/
    - https://heimdalsecurity.com/blog/dns-rebinding/
  metadata:
    max-request: 2
  tags: redirect,dns,network,discovery

dns:
  - name: "{{FQDN}}"
    type: A
    matchers:
      # IPv4
      - type: regex
        part: answer
        regex:
          - 'IN\s+A\s+(127\.0\.0\.1|10\.\d{1,3}\.\d{1,3}\.\d{1,3}|172\.(1[6-9]|2\d|3[0-1])\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3})$'

    extractors:
      - type: regex
        part: answer
        name: IPv4
        group: 1
        regex:
          - 'IN\s+A\s+(127\.0\.0\.1|10\.\d{1,3}\.\d{1,3}\.\d{1,3}|172\.(1[6-9]|2\d|3[0-1])\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3})'

  - name: "{{FQDN}}"
    type: AAAA
    matchers:
      # IPv6 Compressed and Full
      - type: regex
        part: answer
        regex:
          - "IN\\s+AAAA\\s+(fd[0-9a-fA-F]{2}(:[0-9a-fA-F]{0,4}){0,7})"

    extractors:
      - type: regex
        part: answer
        name: IPv6_ULA
        group: 1
        regex:
          - "IN\\s+AAAA\\s+(fd[0-9a-fA-F]{2}(:[0-9a-fA-F]{0,4}){0,7})"
# digest: 4a0a00473045022100ac451bbde4048889b3f7dc0bec3cbb9c9abb869124583b1cd69761fe53addaf00220510640413804275277c5a3671c53aed13cc418afc28837ae3994e644aa6fa904:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dns-rebinding-dns-rebinding-attack.yaml`](../../pocs/2025/2025_dns-rebinding-dns-rebinding-attack.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/dns/dns-rebinding.yaml
- https://en.wikipedia.org/wiki/DNS_rebinding
- https://www.paloaltonetworks.com/cyberpedia/what-is-dns-rebinding
- https://www.akamai.com/glossary/what-is-dns-rebinding
- https://github.blog/security/application-security/dns-rebinding-attacks-explained-the-lookup-is-coming-from-inside-the-house/
- https://medium.com/@brannondorsey/attacking-private-networks-from-the-internet-with-dns-rebinding-ea7098a2d325
- https://docs.netgate.com/pfsense/en/latest/services/dns/rebinding.html
- https://www.sonicwall.com/support/technical-documentation/docs/sonicos-7-0-0-0-dns/Content/Settings/dns-ipv4-rebindingattackprevention.htm
- https://payatu.com/blog/dns-rebinding/
- https://www.intruder.io/research/we-hacked-ourselves-with-dns-rebinding
- https://controld.com/blog/what-is-dns-rebinding-and-why-should-you-care/
- https://web.eecs.umich.edu/~aprakash/eecs588/handouts/dns-rebinding.pdf
- https://capec.mitre.org/data/definitions/275.html
- https://forum.gl-inet.com/t/what-is-dns-rebinding/38845
