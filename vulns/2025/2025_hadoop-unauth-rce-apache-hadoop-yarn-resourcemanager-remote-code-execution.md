---
title: 'hadoop-unauth-rce: Apache Hadoop YARN ResourceManager - Remote Code Execution'
cve: ''
severity: 高危
type: ''
vendor: apache
product: Apache Hadoop YARN ResourceManager
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/hadoop-unauth-rce.yaml
biupoc_url: https://poc.biu.life/ti/7x1nTlNRkJeSM5Mzn2ymstJE1rPzBEwwhW1yv1gClJ3UHVEaKmOjYcKRNYr8iY18wda_tIvFL_wZIDnRUyS4fMBeJbhVkNMM8VQc8RSf-UFIAXZyxyA-eW0jWWH75N4
references:
- https://github.com/Al1ex/Hadoop-Yarn-ResourceManager-RCE
- https://www.rapid7.com/db/modules/exploit/linux/http/hadoop_unauth_exec/
- https://www.tenable.com/plugins/nessus/117615
- https://www.exploit-db.com/exploits/45025
- https://www.trendmicro.com/en_us/research/21/g/threat-actors-exploit-misconfigured-apache-hadoop-yarn.html
- https://www.alibabacloud.com/blog/zero-day-attack-analysis-and-dissemination-method-disclosure-for-hadoop-yarn-rpc_598248
- https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/linux/http/hadoop_unauth_exec.rb
- https://vulners.com/nessus/HADOOP_RESOURCEMANAGER_UNAUTH_EXEC.NASL
- https://ta0ing.github.io/article/e8c0069d.html
- https://eviladan0s.github.io/2021/11/16/hadoop-unauth-rce/
---

# hadoop-unauth-rce: Apache Hadoop YARN ResourceManager - Remote Code Execution

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7x1nTlNRkJeSM5Mzn2ymstJE1rPzBEwwhW1yv1gClJ3UHVEaKmOjYcKRNYr8iY18wda_tIvFL_wZIDnRUyS4fMBeJbhVkNMM8VQc8RSf-UFIAXZyxyA-eW0jWWH75N4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Apache Hadoop YARN ResourceManager
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache Hadoop YARN ResourceManager is susceptible to remote code execution. An attacker can execute malware, obtain sensitive information, modify data, and/or gain full control over a compromised system without entering necessary credentials.

## PoC

```yaml
id: hadoop-unauth-rce

info:
  name: Apache Hadoop YARN ResourceManager - Remote Code Execution
  author: pdteam,Couskito
  severity: critical
  description: |
    Apache Hadoop YARN ResourceManager is susceptible to remote code execution. An attacker can execute malware, obtain sensitive information, modify data, and/or gain full control over a compromised system without entering necessary credentials.
  reference:
    - http://archive.hack.lu/2016/Wavestone%20-%20Hack.lu%202016%20-%20Hadoop%20safari%20-%20Hunting%20for%20vulnerabilities%20-%20v1.0.pdf
    - https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/linux/http/hadoop_unauth_exec.rb
    - https://github.com/vulhub/vulhub/tree/master/hadoop/unauthorized-yarn
    - https://github.com/Al1ex/Hadoop-Yarn-ResourceManager-RCE
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H
    cvss-score: 9.8
    cwe-id: CWE-306
  metadata:
    max-request: 1
  tags: vulhub,apache,hadoop,unauth,rce,msf,misconfig,vuln

http:
  - method: POST
    path:
      - "{{BaseURL}}/ws/v1/cluster/apps/new-application"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"application-id"'

      - type: status
        status:
          - 200
# digest: 490a00463044022069069341408d15589a860bc8087f275db76637b090a02717f3ad0c9ef4479025022066f53828a314263eb23dc1dbbe9b592e242d184693e135f3dd53ff9fbcf764e1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_hadoop-unauth-rce-apache-hadoop-yarn-resourcemanager-remote-code-execution.yaml`](../../pocs/2025/2025_hadoop-unauth-rce-apache-hadoop-yarn-resourcemanager-remote-code-execution.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/hadoop-unauth-rce.yaml
- https://github.com/Al1ex/Hadoop-Yarn-ResourceManager-RCE
- https://www.rapid7.com/db/modules/exploit/linux/http/hadoop_unauth_exec/
- https://www.tenable.com/plugins/nessus/117615
- https://www.exploit-db.com/exploits/45025
- https://www.trendmicro.com/en_us/research/21/g/threat-actors-exploit-misconfigured-apache-hadoop-yarn.html
- https://www.alibabacloud.com/blog/zero-day-attack-analysis-and-dissemination-method-disclosure-for-hadoop-yarn-rpc_598248
- https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/linux/http/hadoop_unauth_exec.rb
- https://vulners.com/nessus/HADOOP_RESOURCEMANAGER_UNAUTH_EXEC.NASL
- https://ta0ing.github.io/article/e8c0069d.html
- https://eviladan0s.github.io/2021/11/16/hadoop-unauth-rce/
