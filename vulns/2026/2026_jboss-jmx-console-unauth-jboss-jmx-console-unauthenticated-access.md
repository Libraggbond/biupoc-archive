---
title: 'jboss-jmx-console-unauth: JBoss JMX Console - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: redhat
product: JBoss JMX Console
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jboss-jmx-console-unauth.yaml
biupoc_url: https://poc.biu.life/ti/10kIX9ALxytFeUxcAl58kHZ-Tl2F3xmL3QHUdMKpJNxPHVQIveUn1cbfXEQhWKFZpuf9lBqoVj5FYu6ULnDT7K2IYW9z6ttHoDzb9uBN_fNxwog
references:
- https://pentest-tools.com/vulnerabilities-exploits/jboss-jmx-console-unauthenticated-access_28477
- https://www.invicti.com/web-application-vulnerabilities/jboss-jmx-console-unrestricted-access
- https://www.tenable.com/plugins/nessus/23842
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jboss-jmx-console-unauth.yaml
- https://stackoverflow.com/questions/35649848/jboss-jmx-console-and-web-console-vulnerabilities
- https://developer.jboss.org/wiki/SecureTheJmxConsole
- https://nvd.nist.gov/vuln/detail/CVE-2010-0738
- https://medium.com/yohan-liyanage/jboss-jmx-console-vulnerability-standard-security-is-not-enough-af04c3f9d960
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.APP:JBOSS-JMX-AUTH-BYPASS.html
- https://vulners.com/nessus/JBOSS_JMX_CONSOLE_ACCESSIBLE.NASL
---

# jboss-jmx-console-unauth: JBoss JMX Console - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/10kIX9ALxytFeUxcAl58kHZ-Tl2F3xmL3QHUdMKpJNxPHVQIveUn1cbfXEQhWKFZpuf9lBqoVj5FYu6ULnDT7K2IYW9z6ttHoDzb9uBN_fNxwog) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：JBoss JMX Console
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detected JBoss JMX Console was accessible without authentication. The exposed console provided complete access to all MBeans, including MainDeployer, which enabled arbitrary WAR file deployment, leading to remote code execution. Attackers could view the entire MBean tree, deploy malicious applications, and invoke administrative operations without valid credentials.

## PoC

```yaml
id: jboss-jmx-console-unauth

info:
  name: JBoss JMX Console - Unauthenticated Access
  author: 0x_Akoko
  severity: high
  description: |
    Detected JBoss JMX Console was accessible without authentication. The exposed console provided complete access to all MBeans, including MainDeployer, which enabled arbitrary WAR file deployment, leading to remote code execution. Attackers could view the entire MBean tree, deploy malicious applications, and invoke administrative operations without valid credentials.
  reference:
    - https://developer.jboss.org/wiki/SecureTheJmxConsole
    - https://www.invicti.com/web-application-vulnerabilities/jboss-jmx-console-unrestricted-access
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H
    cvss-score: 9.0
    cwe-id: CWE-306
    cpe: cpe:2.3:a:redhat:jboss_application_server:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
  tags: jboss,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/jmx-console/HtmlAdaptor?action=displayMBeans"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "JMX Agent View", "ObjectName Filter", "service=MainDeployer")'
          - 'contains_any(body, "jboss.deployment", "jboss.system")'
          - '!contains_any(body, "j_security_check", "j_username", "j_password")'
        condition: and
# digest: 4a0a0047304502207e9536dc0222356fb10bb3743dcac8457a06c99daa350831222c32d777cb07a0022100a27616a38e9d5b04da8e60bda82cc0c56ed16059bfecee37d7a0dc2fdd3dbb62:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_jboss-jmx-console-unauth-jboss-jmx-console-unauthenticated-access.yaml`](../../pocs/2026/2026_jboss-jmx-console-unauth-jboss-jmx-console-unauthenticated-access.yaml)


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/jboss-jmx-console-unauthenticated-access_28477
- https://www.invicti.com/web-application-vulnerabilities/jboss-jmx-console-unrestricted-access
- https://www.tenable.com/plugins/nessus/23842
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jboss-jmx-console-unauth.yaml
- https://stackoverflow.com/questions/35649848/jboss-jmx-console-and-web-console-vulnerabilities
- https://developer.jboss.org/wiki/SecureTheJmxConsole
- https://nvd.nist.gov/vuln/detail/CVE-2010-0738
- https://medium.com/yohan-liyanage/jboss-jmx-console-vulnerability-standard-security-is-not-enough-af04c3f9d960
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.APP:JBOSS-JMX-AUTH-BYPASS.html
- https://vulners.com/nessus/JBOSS_JMX_CONSOLE_ACCESSIBLE.NASL
