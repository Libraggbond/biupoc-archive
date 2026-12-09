---
title: 'joe-deadjoe-file-exposure: Joe Editor DEADJOE File - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Joe Editor
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/joe-deadjoe-file-exposure.yaml
biupoc_url: https://poc.biu.life/ti/2CMnN-_loslNeDQagxljK0DiShPyOHKtYMBiDS1uzm7CqYKT5Vl0LyFYF4xzWfX_k56CIB3rfaCCfzHYTEc-185AJINmxnJcVWowF4A
references:
- https://www.acunetix.com/vulnerabilities/web/joe-editor-deadjoe-file/
- https://pentest-tools.com/vulnerabilities-exploits/joe-editor-deadjoe-file-exposure_28571
- https://github.com/advisories/GHSA-r44p-pj93-6hhq
- https://exchange.xforce.ibmcloud.com/vulnerabilities/5546
- https://www.northit.co.uk/cve/2000/1178
- https://ekiwi.de/en/index.php/5003/deadjoe-file-on-the-server-virus-malware/
- https://sourceforge.net/p/joe-editor/bugs/203/
- https://joe-editor.sourceforge.io/NEWS.html
- https://linux.die.net/man/1/joe
---

# joe-deadjoe-file-exposure: Joe Editor DEADJOE File - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2CMnN-_loslNeDQagxljK0DiShPyOHKtYMBiDS1uzm7CqYKT5Vl0LyFYF4xzWfX_k56CIB3rfaCCfzHYTEc-185AJINmxnJcVWowF4A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Joe Editor
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Detected Deadjoe file,this file was created by Joe's Own Editor when a session terminated abnormally. It contained the full contents of the file being edited at the time of the crash, potentially exposing sensitive information such as passwords, configuration files, or credentials.

## PoC

```yaml
id: joe-deadjoe-file-exposure

info:
  name: Joe Editor DEADJOE File - Exposure
  author: 0x_Akoko
  severity: low
  description: |
    Detected Deadjoe file,this file was created by Joe's Own Editor when a session terminated abnormally. It contained the full contents of the file being edited at the time of the crash, potentially exposing sensitive information such as passwords, configuration files, or credentials.
  reference:
    - https://www.acunetix.com/vulnerabilities/web/joe-editor-deadjoe-file/
    - https://www.invicti.com/web-application-vulnerabilities/joe-editor-deadjoe-file
    - https://www.freebsd.org/security/advisories/FreeBSD-SA-01:04.joe.asc
  classification:
    cwe-id: CWE-538
  metadata:
    verified: true
    max-request: 1
  tags: exposure,deadjoe,misconfig,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/DEADJOE"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_any(body, "JOE was aborted", "modified files were found in JOE", "JOE when it aborted")'
          - 'contains_all(body, "***", "JOE")'
        condition: and
# digest: 490a0046304402201874d876868a6a1f8b8cd37e8bc8da2f92371fe40d2f264bbceccc05aa4243e702205db61208fc8bb4e717b83a3ed1c87dfaf86c0f45aaf7692a01e9b754c9535976:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_joe-deadjoe-file-exposure-joe-editor-deadjoe-file-exposure.yaml`](../../pocs/2026/2026_joe-deadjoe-file-exposure-joe-editor-deadjoe-file-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/joe-deadjoe-file-exposure.yaml
- https://www.acunetix.com/vulnerabilities/web/joe-editor-deadjoe-file/
- https://pentest-tools.com/vulnerabilities-exploits/joe-editor-deadjoe-file-exposure_28571
- https://github.com/advisories/GHSA-r44p-pj93-6hhq
- https://exchange.xforce.ibmcloud.com/vulnerabilities/5546
- https://www.northit.co.uk/cve/2000/1178
- https://ekiwi.de/en/index.php/5003/deadjoe-file-on-the-server-virus-malware/
- https://sourceforge.net/p/joe-editor/bugs/203/
- https://joe-editor.sourceforge.io/NEWS.html
- https://linux.die.net/man/1/joe
