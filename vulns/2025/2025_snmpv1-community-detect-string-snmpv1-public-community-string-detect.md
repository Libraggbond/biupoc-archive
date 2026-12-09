---
title: 'snmpv1-community-detect-string: SNMPv1 Public Community String - Detect'
cve: ''
severity: 高危
type: ''
vendor: ''
product: SNMPv1
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/udp/misconfiguration/snmpv1-community-detect-string.yaml
biupoc_url: https://poc.biu.life/ti/j1eNDFnaRL77O3spnvvTykXjebqsQ0YsyM5uHMlDSK15h5kc8dhQoH5ZKijNSetDa5gWhcEoVYKhr6mJReSHfiFCfMAbNe7C2fsRFu1h5fKIzIA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/udp/misconfiguration/snmpv1-community-detect-string.yaml
- https://cve.imfht.com/poc_detail/e13b365bfdb55e66fdf453e683dd58b52478271e
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.9
- https://github.com/7r1UMPHK/7r1UMPHK.github.io/issues/269
---

# snmpv1-community-detect-string: SNMPv1 Public Community String - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/j1eNDFnaRL77O3spnvvTykXjebqsQ0YsyM5uHMlDSK15h5kc8dhQoH5ZKijNSetDa5gWhcEoVYKhr6mJReSHfiFCfMAbNe7C2fsRFu1h5fKIzIA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：SNMPv1
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SNMPv1 was configured with the default public community string, which allows unauthorized users to query system information. This may expose sensitive details such as network configuration, running processes, and device information.

## PoC

```yaml
id: snmpv1-community-detect-string

info:
  name: SNMPv1 Public Community String - Detect
  author: matejsmycka
  severity: high
  description: |
    SNMPv1 was configured with the default public community string, which allows unauthorized users to query system information. This may expose sensitive details such as network configuration, running processes, and device information.
  reference:
    - https://hackers-arise.com/exploiting-snmpv1-for-reconnaissance/
    - https://hacktricks.boitatech.com.br/pentesting/pentesting-snmp
    - https://www.tenable.com/plugins/nnm/1344
    - https://linux.die.net/man/1/snmpwalk
  metadata:
    verified: true
    max-request: 1
    shodan-query: product:"SNMP"
  tags: js,udp,network,snmp,vuln

javascript:
  - pre-condition: |
      isUDPPortOpen(Host, Port);

    code: |
      const c = require("nuclei/net");
      const conn = c.Open('udp', `${Host}:${Port}`, `${Timeout}`);
      let community_string =  bytes.NewBuffer();
      community_string.WriteString(Community);
      let payload = "30290201010406";
      payload += community_string.Hex();
      payload += "a01c02040eb376f4020100020100"
      payload += "300e300c06082b060102010105000500" // VarBind list for sysName.0
      conn.SendHex(payload);
      let resp = conn.RecvFull(64);
      resp;

    args:
      Host: "{{Host}}"
      Port: 161
      Timeout: 2
      Community: "{{community_string}}"

    attack: clusterbomb

    payloads:
      community_string:
        - public

    matchers:
      - type: binary
        binary:
          - "0201010406"

    extractors:
      - type: regex
        group: 1
        regex:
          - "public.*\x00\x04.(.*)"
# digest: 4a0a00473045022025ba13e97437a09d2aa612adf6a95225bf1cb7792fa9f06254ec7fd1d4c7b1100221009c30846f7c8928da30c7ac65aa232b3fe4c445fca490d368c1a99cb45cb06ac2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_snmpv1-community-detect-string-snmpv1-public-community-string-detect.yaml`](../../pocs/2025/2025_snmpv1-community-detect-string-snmpv1-public-community-string-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/udp/misconfiguration/snmpv1-community-detect-string.yaml
- https://cve.imfht.com/poc_detail/e13b365bfdb55e66fdf453e683dd58b52478271e
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.9
- https://github.com/7r1UMPHK/7r1UMPHK.github.io/issues/269
