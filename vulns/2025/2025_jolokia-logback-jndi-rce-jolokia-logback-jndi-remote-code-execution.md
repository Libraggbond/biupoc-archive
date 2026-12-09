---
title: 'jolokia-logback-jndi-rce: Jolokia Logback JNDI - Remote Code Execution'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Jolokia Logback
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/spring/jolokia-logback-jndi-rce.yaml
biupoc_url: https://poc.biu.life/ti/S1eKAJzFKPatBsf1mVFNOnD0v8DjGZF3KxAp__13hXWlDtGYKRJC-NtUT4PlqZbqRrqxfbVJRz9cxckoIPWH5wSR_ULfVAqGx5ZgjUTBafQS-i8J1A
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/spring/jolokia-logback-jndi-rce.yaml
- https://github.com/mpgn/Spring-Boot-Actuator-Exploit
- https://github.com/LandGrey/SpringBootVulExploit#0x04jolokia-logback-jndi-rce
- https://0xn3va.gitbook.io/cheat-sheets/framework/spring/spring-boot-actuators#logback-jndi-rce
- https://www.cnblogs.com/zpchcbd/p/15542705.html
- https://s4e.io/tools/jolokia-logback-remote-code-execution
- https://github.com/zhaoyumi/jolokia_Realm_JNDI_RCE_Check
- https://github.com/laluka/jolokia-exploitation-toolkit
- https://r0yanx.com/2021/04/29/Spring-Boot-Vulnerability-Exploit-Check-List/
- https://bbs.kanxue.com/article-19778.htm
---

# jolokia-logback-jndi-rce: Jolokia Logback JNDI - Remote Code Execution

> 数据来源：[BiuPoC](https://poc.biu.life/ti/S1eKAJzFKPatBsf1mVFNOnD0v8DjGZF3KxAp__13hXWlDtGYKRJC-NtUT4PlqZbqRrqxfbVJRz9cxckoIPWH5wSR_ULfVAqGx5ZgjUTBafQS-i8J1A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Jolokia Logback
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Jolokia Logback is vulnerable to RCE.

## PoC

```yaml
id: jolokia-logback-jndi-rce

info:
  name: Jolokia Logback JNDI - Remote Code Execution
  author: SleepingBag945
  severity: high
  description: Jolokia Logback is vulnerable to RCE.
  reference:
    - https://thinkloveshare.com/hacking/ssrf_to_rce_with_jolokia_and_mbeans/
    - https://github.com/laluka/jolokia-exploitation-toolkit
    - https://github.com/LandGrey/SpringBootVulExploit#0x04jolokia-logback-jndi-rce
  metadata:
    max-request: 2
  tags: jolokia,springboot,tomcat,rce,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/jolokia/list"
      - "{{BaseURL}}/actuator/jolokia/list"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'ch.qos.logback.classic.jmx.JMXConfigurator'
          - 'reloadByURL'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100e671049eba029e2e7d73f239c7e2015aa88131844ede02a9e4ceb866af780968022047219ce25addc1da0ab1fa6c4704004aca02751af8bbafb58a28da271a88c3f7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jolokia-logback-jndi-rce-jolokia-logback-jndi-remote-code-execution.yaml`](../../pocs/2025/2025_jolokia-logback-jndi-rce-jolokia-logback-jndi-remote-code-execution.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/spring/jolokia-logback-jndi-rce.yaml
- https://github.com/mpgn/Spring-Boot-Actuator-Exploit
- https://github.com/LandGrey/SpringBootVulExploit#0x04jolokia-logback-jndi-rce
- https://0xn3va.gitbook.io/cheat-sheets/framework/spring/spring-boot-actuators#logback-jndi-rce
- https://www.cnblogs.com/zpchcbd/p/15542705.html
- https://s4e.io/tools/jolokia-logback-remote-code-execution
- https://github.com/zhaoyumi/jolokia_Realm_JNDI_RCE_Check
- https://github.com/laluka/jolokia-exploitation-toolkit
- https://r0yanx.com/2021/04/29/Spring-Boot-Vulnerability-Exploit-Check-List/
- https://bbs.kanxue.com/article-19778.htm
