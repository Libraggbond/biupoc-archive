---
title: 'jenkins-script: Jenkins - Remote Code Execution'
cve: ''
severity: 高危
type: ''
vendor: jenkins
product: Jenkins
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/jenkins/jenkins-script.yaml
biupoc_url: https://poc.biu.life/ti/VcPmlmNsZNGNe0ADjzW7MNmMR_qFbbwTaeUz6IH7PEwcyrJfHxpBaVwC1FVQ-VpGatj8bXeTFHdANhK_FCYFFC_t
references:
- https://www.jenkins.io/doc/book/managing/script-console/
- https://medium.com/@awezkagdi.ak/remote-code-execution-a-story-of-simple-rce-on-jenkins-instance-4f01ea098269
- https://www.jenkins.io/blog/2015/11/06/mitigating-unauthenticated-remote-code-execution-0-day-in-jenkins-cli/
- https://medium.com/@vificatem/abusing-templating-engines-remote-code-execution-on-jenkins-workflow-script-811f3b083851
- https://www.cobalt.io/vulnerability-wiki/inf1/network-jenkins-script-console-access
- https://blog.pentesteracademy.com/abusing-jenkins-groovy-script-console-to-get-shell-98b951fa64a6
- https://www.exploit-db.com/exploits/46453
- https://krevetk0.medium.com/jenkins-rce-poc-or-simple-pre-auth-remote-code-execution-on-the-server-d18b868a77cb
- https://medium.com/@dextor928/enabled-sign-up-on-jenkins-leading-to-groovy-script-remote-code-execution-vulnerability-6d345f5dba0d
- https://www.scribd.com/document/750003702/nykaa
---

# jenkins-script: Jenkins - Remote Code Execution

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VcPmlmNsZNGNe0ADjzW7MNmMR_qFbbwTaeUz6IH7PEwcyrJfHxpBaVwC1FVQ-VpGatj8bXeTFHdANhK_FCYFFC_t) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Jenkins
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Jenkins is susceptible to a remote code execution vulnerability due to accessible script functionality.

## PoC

```yaml
id: jenkins-script

info:
  name: Jenkins - Remote Code Execution
  author: philippedelteil,DhiyaneshDK
  severity: critical
  description: |
    Jenkins is susceptible to a remote code execution vulnerability due to accessible script functionality.
  reference:
    - https://hackerone.com/reports/403402
    - https://medium.com/@gokulsspace/the-30000-bounty-affair-3f025ee6b834
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H
    cvss-score: 10
    cwe-id: CWE-78,CWE-94
  metadata:
    max-request: 2
  tags: devops,hackerone,jenkins,rce,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/script/"
      - "{{BaseURL}}/jenkins/script"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "println(Jenkins.instance.pluginManager.plugins)"

      - type: word
        part: body
        words:
          - "Script Console"
          - "Scriptconsole"
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a004730450220393f9cdae9cabc567b9f77921e5ed7531e65dc4b5cb2e1a5f1fe6fbe7b9a3450022100e76e55079bae3ffec341d57c24ccfbd2a65d82277a311f801cf50d995d27ebb3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jenkins-script-jenkins-remote-code-execution.yaml`](../../pocs/2025/2025_jenkins-script-jenkins-remote-code-execution.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/jenkins/jenkins-script.yaml
- https://www.jenkins.io/doc/book/managing/script-console/
- https://medium.com/@awezkagdi.ak/remote-code-execution-a-story-of-simple-rce-on-jenkins-instance-4f01ea098269
- https://www.jenkins.io/blog/2015/11/06/mitigating-unauthenticated-remote-code-execution-0-day-in-jenkins-cli/
- https://medium.com/@vificatem/abusing-templating-engines-remote-code-execution-on-jenkins-workflow-script-811f3b083851
- https://www.cobalt.io/vulnerability-wiki/inf1/network-jenkins-script-console-access
- https://blog.pentesteracademy.com/abusing-jenkins-groovy-script-console-to-get-shell-98b951fa64a6
- https://www.exploit-db.com/exploits/46453
- https://krevetk0.medium.com/jenkins-rce-poc-or-simple-pre-auth-remote-code-execution-on-the-server-d18b868a77cb
- https://medium.com/@dextor928/enabled-sign-up-on-jenkins-leading-to-groovy-script-remote-code-execution-vulnerability-6d345f5dba0d
- https://www.scribd.com/document/750003702/nykaa
