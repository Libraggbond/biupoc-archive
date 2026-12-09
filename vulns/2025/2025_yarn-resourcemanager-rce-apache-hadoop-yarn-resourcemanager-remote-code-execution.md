---
title: 'yarn-resourcemanager-rce: Apache Hadoop YARN ResourceManager - Remote Code Execution'
cve: ''
severity: 低危
type: ''
vendor: apache
product: Apache Hadoop YARN ResourceManager
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/yarn-resourcemanager-rce.yaml
biupoc_url: https://poc.biu.life/ti/raD4jPaGR4LN99q_KCEkC4Gj31TqhdL3RHFBJ5hJ6GSvaWDkhew9OEOTMuz6b37sWYPiU2nuCodNzpk7OOIRXpFgqIx3AwISy6iZhDsT9-3hE3Bjz9pjyEw5RvfUO-XF
references:
- https://github.com/Al1ex/Hadoop-Yarn-ResourceManager-RCE
- https://www.rapid7.com/db/modules/exploit/linux/http/hadoop_unauth_exec/
- https://www.trendmicro.com/en_us/research/21/g/threat-actors-exploit-misconfigured-apache-hadoop-yarn.html
- https://www.tenable.com/plugins/nessus/117615
- https://www.exploit-db.com/exploits/45025
- https://www.alibabacloud.com/blog/zero-day-attack-analysis-and-dissemination-method-disclosure-for-hadoop-yarn-rpc_598248
- https://hadoop.apache.org/cve_list.html
- https://www.rapid7.com/db/vulnerabilities/http-hadoop-yarn-resourcemanager/
- https://s4e.io/tools/apache-hadoop-yarn-resourcemanager-remote-code-execution
- https://support.alertlogic.com/hc/en-us/articles/360018778412-Metasploit-Hadoop-YARN-ResourceManager-Unauthenticated-Command-Execution
---

# yarn-resourcemanager-rce: Apache Hadoop YARN ResourceManager - Remote Code Execution

> 数据来源：[BiuPoC](https://poc.biu.life/ti/raD4jPaGR4LN99q_KCEkC4Gj31TqhdL3RHFBJ5hJ6GSvaWDkhew9OEOTMuz6b37sWYPiU2nuCodNzpk7OOIRXpFgqIx3AwISy6iZhDsT9-3hE3Bjz9pjyEw5RvfUO-XF) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Apache Hadoop YARN ResourceManager
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache Hadoop YARN ResourceManager is susceptible to remote code execution. An attacker can execute malware, obtain sensitive information, modify data, and/or gain full control over a compromised system without entering necessary credentials.

## PoC

```yaml
id: yarn-resourcemanager-rce

info:
  name: Apache Hadoop YARN ResourceManager - Remote Code Execution
  author: pdteam
  severity: low
  description: Apache Hadoop YARN ResourceManager is susceptible to remote code execution. An attacker can execute malware, obtain sensitive information, modify data, and/or gain full control over a compromised system without entering necessary credentials.
  reference:
    - https://neerajsabharwal.medium.com/hadoop-yarn-hack-9a72cc1328b6
    - https://www.infosecmatter.com/nessus-plugin-library/?id=117615
  metadata:
    max-request: 1
  tags: apache,rce,vuln

http:
  - method: POST
    path:
      - '{{BaseURL}}/ws/v1/cluster/apps/new-application'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - application-id
          - maximum-resource-capability
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402205a7b9869aae4ef6ab593f70cf1cc23c4079e1c00f2b9f2fe1d819e65922433e602202450d79baec5a4b35cef7062330d5cde285de39a03638312002772ca9ee0522d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_yarn-resourcemanager-rce-apache-hadoop-yarn-resourcemanager-remote-code-execution.yaml`](../../pocs/2025/2025_yarn-resourcemanager-rce-apache-hadoop-yarn-resourcemanager-remote-code-execution.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/yarn-resourcemanager-rce.yaml
- https://github.com/Al1ex/Hadoop-Yarn-ResourceManager-RCE
- https://www.rapid7.com/db/modules/exploit/linux/http/hadoop_unauth_exec/
- https://www.trendmicro.com/en_us/research/21/g/threat-actors-exploit-misconfigured-apache-hadoop-yarn.html
- https://www.tenable.com/plugins/nessus/117615
- https://www.exploit-db.com/exploits/45025
- https://www.alibabacloud.com/blog/zero-day-attack-analysis-and-dissemination-method-disclosure-for-hadoop-yarn-rpc_598248
- https://hadoop.apache.org/cve_list.html
- https://www.rapid7.com/db/vulnerabilities/http-hadoop-yarn-resourcemanager/
- https://s4e.io/tools/apache-hadoop-yarn-resourcemanager-remote-code-execution
- https://support.alertlogic.com/hc/en-us/articles/360018778412-Metasploit-Hadoop-YARN-ResourceManager-Unauthenticated-Command-Execution
