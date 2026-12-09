---
title: 'jboss-web-service: JBoss Web Service Console - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: JBoss Web Service Console
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jboss-web-service.yaml
biupoc_url: https://poc.biu.life/ti/nbGyIltZHGdhJXmHrEOPMWS0Iq6ETr5V5zTGj02dSuXhRaE2cAjD50-RwBhbxELu9g8jrYRGnac4hf7Fd8VkciA8t-a-tGc
references:
- https://www.acunetix.com/vulnerabilities/web/jboss-web-service-console/
- https://docs.jboss.org/jbossas/6/WebServices_Guide/en-US/html_single/index.html
- https://jbossws.github.io/documentation/6.1.0.Final/JBossWS-CXF/
- https://docs.redhat.com/en/documentation/red_hat_jboss_enterprise_application_platform/8.0/html/configuration_guide/web-services-configuration-in-jboss-eap_jakarta-connectors-management
- https://www.scribd.com/document/750003702/nykaa
- https://research.splunk.com/web/104658f4-afdc-499e-9719-17243f982681/
- https://docs.redhat.com/en/documentation/red_hat_jboss_enterprise_application_platform/7.0/html/configuration_guide/configuring_web_services_subsystem
- https://developer.jboss.org/thread/275843
---

# jboss-web-service: JBoss Web Service Console - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nbGyIltZHGdhJXmHrEOPMWS0Iq6ETr5V5zTGj02dSuXhRaE2cAjD50-RwBhbxELu9g8jrYRGnac4hf7Fd8VkciA8t-a-tGc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：JBoss Web Service Console
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The JBoss Web Service console discloses the details of the remote system, The console displays all the web services and exposed by the system leading to a potential information disclosure.

## PoC

```yaml
id: jboss-web-service

info:
  name: JBoss Web Service Console - Detect
  author: DhiyaneshDK
  severity: low
  description: |
    The JBoss Web Service console discloses the details of the remote system, The console displays all the web services and exposed by the system leading to a potential information disclosure.
  remediation: Restrict access to the ws service
  reference:
    - https://github.com/PortSwigger/j2ee-scan/blob/master/src/main/java/burp/j2ee/issues/impl/JBossWS.java
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"JBossWS"
  tags: jboss,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/jbossws/services'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'JBossWS/Services</div>'
        case-insensitive: true

      - type: word
        part: body
        words:
          - 'no endpoints deployed'
        negative: true

      - type: status
        status:
          - 200
# digest: 490a004630440220336389f1e2293b8a77f0fde92209d8b288654ce855c494ed95bf06ac26ea26f702203f65c4797a59cfe6ed91ec7fbae6fadd7fd098dc2eba678c22b0faadc0e6e938:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jboss-web-service-jboss-web-service-console-detect.yaml`](../../pocs/2025/2025_jboss-web-service-jboss-web-service-console-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jboss-web-service.yaml
- https://www.acunetix.com/vulnerabilities/web/jboss-web-service-console/
- https://docs.jboss.org/jbossas/6/WebServices_Guide/en-US/html_single/index.html
- https://jbossws.github.io/documentation/6.1.0.Final/JBossWS-CXF/
- https://docs.redhat.com/en/documentation/red_hat_jboss_enterprise_application_platform/8.0/html/configuration_guide/web-services-configuration-in-jboss-eap_jakarta-connectors-management
- https://www.scribd.com/document/750003702/nykaa
- https://research.splunk.com/web/104658f4-afdc-499e-9719-17243f982681/
- https://docs.redhat.com/en/documentation/red_hat_jboss_enterprise_application_platform/7.0/html/configuration_guide/configuring_web_services_subsystem
- https://developer.jboss.org/thread/275843
