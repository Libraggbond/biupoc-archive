---
title: 'perl-status: Apache Mod_perl Status Page - Detect'
cve: ''
severity: 中危
type: ''
vendor: apache
product: Apache
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/perl-status.yaml
biupoc_url: https://poc.biu.life/ti/rFykTKvfgVh6efR10EE_qQhUmi05qMktXT08mnv00b2f3oxdkRW20zKVxMnz_lpHj5OMhW2aCg2_dLiI-0rscFC15k4
references:
- https://perl.apache.org/docs/2.0/api/Apache2/Status.html
- https://perl.apache.org/docs/1.0/api/Apache/Status.html
- https://beaglesecurity.com/blog/vulnerability/apache-mod-perl-status-page-exposure.html
- https://pentest-tools.com/vulnerabilities-exploits/apache-mod-perl-status-page_25843
- https://server.ccl.net/cca/software/PERL/mod_perl/
- https://github.com/ping-0day/templates/blob/main/perl-status-page.yaml
- https://perl.apache.org/docs/1.0/guide/debug.html
- https://cloud.rapplex.com/vulnerabilities?q=Apache%20perl-status%20Enabled
---

# perl-status: Apache Mod_perl Status Page - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rFykTKvfgVh6efR10EE_qQhUmi05qMktXT08mnv00b2f3oxdkRW20zKVxMnz_lpHj5OMhW2aCg2_dLiI-0rscFC15k4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Apache
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache mod_perl status page was detected.

## PoC

```yaml
id: perl-status

info:
  name: Apache Mod_perl Status Page - Detect
  author: pdteam
  severity: medium
  description: Apache mod_perl status page was detected.
  reference:
    - https://perl.apache.org/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: config,exposure,apache,status,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/perl-status'

    matchers:
      - type: word
        words:
          - "<title>Apache2::Status"
          - "Perl version"
        condition: and
# digest: 490a0046304402200fc2076809f5655f2915368947fdb284e1a42d1db8d741d784a69485c2c890330220430144bbdc59066ceb81ce54ef759c5c3d0837678587c739206bba81f2fe7426:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_perl-status-apache-mod-perl-status-page-detect.yaml`](../../pocs/2025/2025_perl-status-apache-mod-perl-status-page-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/perl-status.yaml
- https://perl.apache.org/docs/2.0/api/Apache2/Status.html
- https://perl.apache.org/docs/1.0/api/Apache/Status.html
- https://beaglesecurity.com/blog/vulnerability/apache-mod-perl-status-page-exposure.html
- https://pentest-tools.com/vulnerabilities-exploits/apache-mod-perl-status-page_25843
- https://server.ccl.net/cca/software/PERL/mod_perl/
- https://github.com/ping-0day/templates/blob/main/perl-status-page.yaml
- https://perl.apache.org/docs/1.0/guide/debug.html
- https://cloud.rapplex.com/vulnerabilities?q=Apache%20perl-status%20Enabled
