---
title: 'cgi-printenv: Test CGI Script - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: cgi-printenv
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/cgi-printenv.yaml
biupoc_url: https://poc.biu.life/ti/9CqiP5pA-5vlPv1odBmPEclflUBWCx_fqEV9beQXi0mq5GroT3tjcI2lUFEDbf9TDL2TS9c9uc55ROEjuXQ
references:
- https://medium.com/@anshubind89/the-cgi-script-that-should-have-stayed-hidden-how-a-forgotten-diagnostic-file-exposed-an-46e9215743cd
- https://s4e.io/tools/test-cgi-script-exposure-detection-scanner
- https://insecure.org/sploits/test-cgi.server_protocol.html
- https://www.acunetix.com/vulnerabilities/web/test-cgi-script-leaking-environment-variables/
- https://github.com/Cappricio-Securities/cgi-printenv
- https://uit.stanford.edu/service/cgi/scripts
- https://blogs.cappriciosec.com/cve/188/cgi-printenv%20-%20%20Exploration%20of%20a%20Legacy%20Script%20and%20its%20Enduring%20Security%20Implications
- https://www.askapache.com/shellscript/apache-printenv-improvement/
- https://www.herongyang.com/Perl/Apache-Test-Perl-CGI-Environment.html
- https://github.com/apache/httpd/blob/trunk/docs/cgi-examples/printenv
---

# cgi-printenv: Test CGI Script - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9CqiP5pA-5vlPv1odBmPEclflUBWCx_fqEV9beQXi0mq5GroT3tjcI2lUFEDbf9TDL2TS9c9uc55ROEjuXQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：cgi-printenv
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Test CGI script was detected. Response page returned by this CGI script exposes a list of server environment variables.

## PoC

```yaml
id: cgi-printenv

info:
  name: Test CGI Script - Detect
  author: emadshanab
  severity: medium
  description: Test CGI script was detected. Response page returned by this CGI script exposes a list of server environment variables.
  reference:
    - https://www.acunetix.com/vulnerabilities/web/test-cgi-script-leaking-environment-variables/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: exposure,cgi,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/cgi-bin/printenv.pl"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'MYSQL_HOME'
          - 'OPENSSL_CONF'
          - 'REMOTE_ADDR'
          - 'SERVER_ADMIN'
          - 'Environment Variables:'
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100f315d16391cfa47f213aed1e6a74a2b46f735d5b4dc966da1f6e5dda16940e45022069b5e306a5dc7b7d93303cadc469d7655172b641e9f702b80fbe4783c852cf7c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cgi-printenv-test-cgi-script-detect.yaml`](../../pocs/2025/2025_cgi-printenv-test-cgi-script-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/cgi-printenv.yaml
- https://medium.com/@anshubind89/the-cgi-script-that-should-have-stayed-hidden-how-a-forgotten-diagnostic-file-exposed-an-46e9215743cd
- https://s4e.io/tools/test-cgi-script-exposure-detection-scanner
- https://insecure.org/sploits/test-cgi.server_protocol.html
- https://www.acunetix.com/vulnerabilities/web/test-cgi-script-leaking-environment-variables/
- https://github.com/Cappricio-Securities/cgi-printenv
- https://uit.stanford.edu/service/cgi/scripts
- https://blogs.cappriciosec.com/cve/188/cgi-printenv%20-%20%20Exploration%20of%20a%20Legacy%20Script%20and%20its%20Enduring%20Security%20Implications
- https://www.askapache.com/shellscript/apache-printenv-improvement/
- https://www.herongyang.com/Perl/Apache-Test-Perl-CGI-Environment.html
- https://github.com/apache/httpd/blob/trunk/docs/cgi-examples/printenv
