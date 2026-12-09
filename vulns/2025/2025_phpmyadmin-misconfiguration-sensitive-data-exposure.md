---
title: 'phpmyadmin-misconfiguration: Sensitive data exposure'
cve: ''
severity: 高危
type: ''
vendor: phpmyadmin
product: phpmyadmin
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/phpmyadmin-misconfiguration.yaml
biupoc_url: https://poc.biu.life/ti/dl3NAqG5I93nurppq6_cxqS-OyFplZhpx5NP4d-PiyXBWh8nZFfh8BDRN5QYi9H9wYt6uiF1yqhZBwsr1NsEeSu2ybFYTIPMgVlFSg
references:
- https://www.invicti.com/web-application-vulnerabilities/phpmyadmin-exposure-of-sensitive-information-to-an-unauthorized-actor-vulnerability-cve-2018-19968
- https://medium.com/meetcyber/when-phpmyadmin-isnt-hidden-anymore-an-exposed-database-panel-a48c85ad8188
- https://valencynetworks.com/kb/how-to-protect-from-phpmyadmin-exposure-attack.html
- https://www.acunetix.com/vulnerabilities/web/phpmyadmin-exposure-of-sensitive-information-to-an-unauthorized-actor-vulnerability-cve-2016-9848/
- https://security.snyk.io/vuln/SNYK-PHP-PHPMYADMINPHPMYADMIN-72684
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/phpmyadmin/phpmyadmin-misconfiguration.yaml
- https://nvd.nist.gov/vuln/detail/CVE-2018-19968
- https://www.sentinelone.com/vulnerability-database/cve-2022-0813/
- https://medium.com/@Alwaleed9/from-a-misconfigured-phpmyadmin-to-full-system-access-via-rdp-in-a-simulated-environment-96f6ed8bd120
- https://www.invicti.com/web-application-vulnerabilities/phpmyadmin-exposure-of-sensitive-information-to-an-unauthorized-actor-vulnerability-cve-2016-6627
---

# phpmyadmin-misconfiguration: Sensitive data exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dl3NAqG5I93nurppq6_cxqS-OyFplZhpx5NP4d-PiyXBWh8nZFfh8BDRN5QYi9H9wYt6uiF1yqhZBwsr1NsEeSu2ybFYTIPMgVlFSg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：phpmyadmin
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Unauthenticated phpmyadmin leads to exposure of sensitive information

## PoC

```yaml
id: phpmyadmin-misconfiguration

info:
  name: Sensitive data exposure
  author: pussycat0x
  severity: high
  description: |-
    Unauthenticated phpmyadmin leads to exposure of sensitive information
  reference:
    - https://www.exploit-db.com/ghdb/6997
  tags: phpmyadmin,misconfiguration
  created: 2023/10/13

rules:
  r0:
    request:
      method: GET
      path: /phpmyadmin/index.php?db=information_schema
    expression: |
      response.status == 200 && response.body.bcontains(b"var db    = 'information_schema';") && response.body.bcontains(b"var opendb_url = 'db_structure.php';")
  r1:
    request:
      method: GET
      path: /phpMyAdmin/index.php?db=information_schema
    expression: |
      response.status == 200 && response.body.bcontains(b"var db    = 'information_schema';") && response.body.bcontains(b"var opendb_url = 'db_structure.php';")
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_phpmyadmin-misconfiguration-sensitive-data-exposure.yaml`](../../pocs/2025/2025_phpmyadmin-misconfiguration-sensitive-data-exposure.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/phpmyadmin-misconfiguration.yaml
- https://www.invicti.com/web-application-vulnerabilities/phpmyadmin-exposure-of-sensitive-information-to-an-unauthorized-actor-vulnerability-cve-2018-19968
- https://medium.com/meetcyber/when-phpmyadmin-isnt-hidden-anymore-an-exposed-database-panel-a48c85ad8188
- https://valencynetworks.com/kb/how-to-protect-from-phpmyadmin-exposure-attack.html
- https://www.acunetix.com/vulnerabilities/web/phpmyadmin-exposure-of-sensitive-information-to-an-unauthorized-actor-vulnerability-cve-2016-9848/
- https://security.snyk.io/vuln/SNYK-PHP-PHPMYADMINPHPMYADMIN-72684
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/phpmyadmin/phpmyadmin-misconfiguration.yaml
- https://nvd.nist.gov/vuln/detail/CVE-2018-19968
- https://www.sentinelone.com/vulnerability-database/cve-2022-0813/
- https://medium.com/@Alwaleed9/from-a-misconfigured-phpmyadmin-to-full-system-access-via-rdp-in-a-simulated-environment-96f6ed8bd120
- https://www.invicti.com/web-application-vulnerabilities/phpmyadmin-exposure-of-sensitive-information-to-an-unauthorized-actor-vulnerability-cve-2016-6627
