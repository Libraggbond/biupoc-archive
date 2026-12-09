---
title: 'jenkins-stack-trace: Detect Jenkins in Debug Mode with Stack Traces Enabled'
cve: ''
severity: 低危
type: ''
vendor: jenkins
product: jenkins
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/jenkins/jenkins-stack-trace.yaml
biupoc_url: https://poc.biu.life/ti/Tcv6bDfxEvXxBNwDhvGYan4jrIrZqddko9s1-z7grnMDiJmSbMwNPmckGX3Ohz2X7PqrKDYkjloPBeAKAkJb7rZxllnXbWFtYTeMvM9OrXYyGVdZVoKX_WE
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jenkins-stack-trace.yaml
- https://hackerone.com/reports/221833
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v7.3.5
- https://mob1us86.medium.com/pwntilldawn-juniordev-medium-writeup-1a2636cc1525
- https://github.com/sobinge/nuclei-templates/blob/main/http/misconfiguration/jenkins/jenkins-stack-trace.yaml
- https://github.com/P001water/P1soda/blob/master/P1soda%20-%20Poc%E6%96%87%E6%A1%A3.md
---

# jenkins-stack-trace: Detect Jenkins in Debug Mode with Stack Traces Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Tcv6bDfxEvXxBNwDhvGYan4jrIrZqddko9s1-z7grnMDiJmSbMwNPmckGX3Ohz2X7PqrKDYkjloPBeAKAkJb7rZxllnXbWFtYTeMvM9OrXYyGVdZVoKX_WE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：jenkins
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Module identified that the affected host is running an instance of Jenkins in debug mode, as a result stack traces are enabled.

## PoC

```yaml
id: jenkins-stack-trace

info:
  name: Detect Jenkins in Debug Mode with Stack Traces Enabled
  author: Dheerajmadhukar
  severity: low
  description: Module identified that the affected host is running an instance of Jenkins in debug mode, as a result stack traces are enabled.
  reference:
    - https://hackerone.com/reports/221833
  metadata:
    max-request: 1
  tags: jenkins,hackerone,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/adjuncts/3a890183/"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "java.lang.StringIndexOutOfBoundsException"
          - "String index out of range"
        part: body
        condition: and

      - type: status
        status:
          - 500
# digest: 4b0a00483046022100f36f88d61b122cc775dbe091e1881b3de455112ed9927cc65347d7553d4daf8e022100935d0793bc7f69a1dbee4da4bacff75915c6cbd89a53013ef0fa9defbbac460f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jenkins-stack-trace-detect-jenkins-in-debug-mode-with-stack-traces-enabled.yaml`](../../pocs/2025/2025_jenkins-stack-trace-detect-jenkins-in-debug-mode-with-stack-traces-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/jenkins/jenkins-stack-trace.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jenkins-stack-trace.yaml
- https://hackerone.com/reports/221833
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v7.3.5
- https://mob1us86.medium.com/pwntilldawn-juniordev-medium-writeup-1a2636cc1525
- https://github.com/sobinge/nuclei-templates/blob/main/http/misconfiguration/jenkins/jenkins-stack-trace.yaml
- https://github.com/P001water/P1soda/blob/master/P1soda%20-%20Poc%E6%96%87%E6%A1%A3.md
