---
title: 'ldap-anonymous-login-detect: LDAP Anonymous Login - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ldap anonymous login detect
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/ldap/ldap-anonymous-login-detect.yaml
biupoc_url: https://poc.biu.life/ti/cbHgfmCItsReLHW_5SN0Zh3RVOcjh5EAVvjQ9HrdrDzTtZsgumylvRM73ljcsDc5B8AQ5XApJDCxsgb9qjYFSXrO08fToQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/ldap-anonymous-login-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/14736
- https://tamimhasan404.medium.com/ldap-anonymous-login-story-of-my-3-simple-p3-findings-d5b4a991b345
- https://hackerone.com/reports/2081332
- https://github.com/doosec101/LDAP-Anonymous
- https://pentest-tools.com/vulnerabilities-exploits/ldap-anonymous-login_26984
- https://www.cobalt.io/blog/pentester-guide-ldap-bind-method-vulnerabilities
- https://hacktricks.wiki/en/network-services-pentesting/pentesting-ldap.html
- https://medium.com/@vinayas23913/ldap-anonymous-bind-9c023c6f9b04
- https://osamaa.gitbook.io/osama_homepage/cybersecurity-soc-analyst-labs/active-directory-attack-lab-recon-to-root/reconnaissance-phase/4.-ldap-anonymous-bind-check
---

# ldap-anonymous-login-detect: LDAP Anonymous Login - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cbHgfmCItsReLHW_5SN0Zh3RVOcjh5EAVvjQ9HrdrDzTtZsgumylvRM73ljcsDc5B8AQ5XApJDCxsgb9qjYFSXrO08fToQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ldap anonymous login detect
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects whether an LDAP server allows anonymous bind (login without credentials).Anonymous access can expose sensitive directory information and should be restrictedunless explicitly intended.

## PoC

```yaml
id: ldap-anonymous-login-detect

info:
  name: LDAP Anonymous Login - Detect
  author: pussycat0x,s0obi
  severity: medium
  description: |
    Detects whether an LDAP server allows anonymous bind (login without credentials).Anonymous access can expose sensitive directory information and should be restricted
    unless explicitly intended.
  reference:
    - https://ldap.com/ldapv3-wire-protocol-reference-bind/#anonymous
    - https://docs.projectdiscovery.io/templates/protocols/javascript/modules/ldap.Client#getadgroups
  metadata:
    max-request: 1
    shodan-query: ldap
    verified: true
  tags: js,network,ldap,enum,vuln

javascript:
  - code: |
      let ldap = require('nuclei/ldap');
      let cfg = ldap.Config();
      cfg.Upgrade = true;
      let client = ldap.Client(Host, Port, cfg);
      let result = client.Authenticate('', '');
      let metadata = client.CollectMetadata();
      Export(metadata);

    args:
      Host: "ldap://{{Host}}"
      Port: 389

    matchers:
      - type: dsl
        dsl:
          - "success == true"
# digest: 4a0a0047304502200d97a1da36ebd37f8565b06571bbc4c981e2bd0feaca3dfbf58fcbc16fe92560022100a2acf40f456c88741b6a0447dc1951b0a1e6ae7ff83f0b20a26bcd81b252d507:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ldap-anonymous-login-detect-ldap-anonymous-login-detect.yaml`](../../pocs/2025/2025_ldap-anonymous-login-detect-ldap-anonymous-login-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/javascript/misconfiguration/ldap/ldap-anonymous-login-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/ldap-anonymous-login-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/14736
- https://tamimhasan404.medium.com/ldap-anonymous-login-story-of-my-3-simple-p3-findings-d5b4a991b345
- https://hackerone.com/reports/2081332
- https://github.com/doosec101/LDAP-Anonymous
- https://pentest-tools.com/vulnerabilities-exploits/ldap-anonymous-login_26984
- https://www.cobalt.io/blog/pentester-guide-ldap-bind-method-vulnerabilities
- https://hacktricks.wiki/en/network-services-pentesting/pentesting-ldap.html
- https://medium.com/@vinayas23913/ldap-anonymous-bind-9c023c6f9b04
- https://osamaa.gitbook.io/osama_homepage/cybersecurity-soc-analyst-labs/active-directory-attack-lab-recon-to-root/reconnaissance-phase/4.-ldap-anonymous-bind-check
