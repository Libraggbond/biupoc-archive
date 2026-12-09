---
title: 'ioncube-loader-wizard: ioncube Loader Wizard Disclosure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ioncube loader wizard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/ioncube-loader-wizard.yaml
biupoc_url: https://poc.biu.life/ti/q9V8atkQXx6icXNOqJE6pWaGOZ_u-XCG44k0YkQNUet9rpEbGnyIiAzXr_BTvPi2BygKfmyWBhXJbgqInKhJu28vjGw
references:
- https://www.tenable.com/plugins/nessus/73331
- https://firefart.at/post/multiple-vulnerabilities-in-ioncube-loader-wizard/
- https://seclists.org/fulldisclosure/2014/Mar/419
- https://vulners.com/nessus/IONCUBE_LOADER_WIZARD_INFO_DISCLOSURE.NASL
- https://www.acunetix.com/vulnerabilities/web/multiple-vulnerabilities-in-ioncube-loader-wizard-php/
- https://get-loader.ioncube.com/
- https://github.com/engineyard/php-ioncube-loader/blob/master/ioncube/loader-wizard.php
---

# ioncube-loader-wizard: ioncube Loader Wizard Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/q9V8atkQXx6icXNOqJE6pWaGOZ_u-XCG44k0YkQNUet9rpEbGnyIiAzXr_BTvPi2BygKfmyWBhXJbgqInKhJu28vjGw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ioncube loader wizard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

An ioncube Loader Wizard was discovered.

## PoC

```yaml
id: ioncube-loader-wizard

info:
  name: ioncube Loader Wizard Disclosure
  author: Mubassirpatel
  severity: medium
  description: An ioncube Loader Wizard was discovered.
  reference:
    - https://firefart.at/post/multiple-vulnerabilities-in-ioncube-loader-wizard/
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 2
  tags: ioncube,disclosure,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/ioncube/loader-wizard.php"
      - "{{BaseURL}}/loader-wizard.php"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "ionCube Loader Wizard"
        part: body

      - type: status
        status:
          - 200
# digest: 4a0a004730450220189e3f582b1ba009f07da7c342c4101262d34a08e06abd79360f3c88c643d2d1022100d49aec845ff991723c71bb0c88f128a79cdabf8eda47ab90b727c44a7884b54e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ioncube-loader-wizard-ioncube-loader-wizard-disclosure.yaml`](../../pocs/2025/2025_ioncube-loader-wizard-ioncube-loader-wizard-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/ioncube-loader-wizard.yaml
- https://www.tenable.com/plugins/nessus/73331
- https://firefart.at/post/multiple-vulnerabilities-in-ioncube-loader-wizard/
- https://seclists.org/fulldisclosure/2014/Mar/419
- https://vulners.com/nessus/IONCUBE_LOADER_WIZARD_INFO_DISCLOSURE.NASL
- https://www.acunetix.com/vulnerabilities/web/multiple-vulnerabilities-in-ioncube-loader-wizard-php/
- https://get-loader.ioncube.com/
- https://github.com/engineyard/php-ioncube-loader/blob/master/ioncube/loader-wizard.php
