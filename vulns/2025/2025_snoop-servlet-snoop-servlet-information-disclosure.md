---
title: 'snoop-servlet: Snoop Servlet - Information Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Snoop Servlet
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/snoop-servlet-exposure.yaml
biupoc_url: https://poc.biu.life/ti/CWLS-IYsLnrKtRXR76w1CQWNyAKHCdoOLz8civdYIPEQKwrOc2Vv00RxPZnfnpZKa0cKLhJQw4wlokUv0QtgU1rzLajeHA
references:
- https://www.exploit-db.com/exploits/20132
- https://www.acunetix.com/vulnerabilities/web/snoop-servlet-information-disclosure/
- https://www.tenable.com/plugins/nessus/10478
- https://www.invicti.com/web-application-vulnerabilities/snoop-servlet-information-disclosure
- https://nvd.nist.gov/vuln/detail/CVE-2000-0760
- https://security.snyk.io/vuln/SNYK-UNMANAGED-TOMCAT-2382391
- https://github.com/advisories/GHSA-qqr5-q566-72w2
- https://nvd.nist.gov/vuln/detail/CVE-2012-2170
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/version-disclosure-java-servlet
---

# snoop-servlet: Snoop Servlet - Information Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CWLS-IYsLnrKtRXR76w1CQWNyAKHCdoOLz8civdYIPEQKwrOc2Vv00RxPZnfnpZKa0cKLhJQw4wlokUv0QtgU1rzLajeHA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Snoop Servlet
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Snoop Servlet returns information about the HTTP request itself and sometimes. It could help an attacker to prepare more advanced attacks.

## PoC

```yaml
id: snoop-servlet

info:
  name: Snoop Servlet - Information Disclosure
  author: omranisecurity
  severity: low
  description: |
    The Snoop Servlet returns information about the HTTP request itself and sometimes. It could help an attacker to prepare more advanced attacks.
  reference:
    - https://www.acunetix.com/vulnerabilities/web/snoop-servlet-information-disclosure/
  metadata:
    max-request: 1
    shodan-query: title:"Snoop Servlet"
    fofa-query: title="Snoop Servlet"
  tags: config,exposure,snoop,snoop-servlet,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/snoop"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(body, "Snoop Servlet - Request/Client Information")'
        condition: and
# digest: 4a0a004730450220229af87d2d4d51ed9a221b1868c5733c5afc9fabfe2236c9675438a26be4598c022100d6bddf98eaf62adb19ea2ebb01e7eab0f52ba7872835acbb9056157cf0f14488:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_snoop-servlet-snoop-servlet-information-disclosure.yaml`](../../pocs/2025/2025_snoop-servlet-snoop-servlet-information-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/snoop-servlet-exposure.yaml
- https://www.exploit-db.com/exploits/20132
- https://www.acunetix.com/vulnerabilities/web/snoop-servlet-information-disclosure/
- https://www.tenable.com/plugins/nessus/10478
- https://www.invicti.com/web-application-vulnerabilities/snoop-servlet-information-disclosure
- https://nvd.nist.gov/vuln/detail/CVE-2000-0760
- https://security.snyk.io/vuln/SNYK-UNMANAGED-TOMCAT-2382391
- https://github.com/advisories/GHSA-qqr5-q566-72w2
- https://nvd.nist.gov/vuln/detail/CVE-2012-2170
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/version-disclosure-java-servlet
