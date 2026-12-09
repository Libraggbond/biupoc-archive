---
title: 'unauthenticated-jenkins: Jenkins Dashboard - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: jenkins
product: jenkins
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/jenkins/unauthenticated-jenkins.yaml
biupoc_url: https://poc.biu.life/ti/VRUwsKYuHRcS0b_O8o266mnv2WBMfThBEAkEGdIspd1maRmBTfHOuu1Zu2Hyn2OIpoAsmQZQ-uT33yIJX1kTCIzZiN2xBdzUpKtV
references:
- https://blog.cyberadvisors.com/technical-blog/blog/unauthenticated-jenkins-edition
- https://beaglesecurity.com/blog/vulnerability/unauthenticated-jenkin-dashboard.html
- https://www.cloudsek.com/blog/how-an-exposed-jenkins-instance-led-to-a-full-scale-infrastructure-compromise
- https://www.acunetix.com/vulnerabilities/web/jenkins-dashboard/
- https://hackerone.com/reports/2178941
- https://www.crowdstrike.com/en-us/blog/your-jenkins-belongs-to-us-now-abusing-continuous-integration-systems/
- https://www.th3r3p0.com/vulns/jenkins/jenkinsVuln.html
- https://github.com/daffainfo/AllAboutBugBounty/blob/master/Technologies/Jenkins.md
- https://hackviser.com/tactics/pentesting/services/jenkins
- https://www.jenkins.io/doc/book/security/access-control/disable/
---

# unauthenticated-jenkins: Jenkins Dashboard - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VRUwsKYuHRcS0b_O8o266mnv2WBMfThBEAkEGdIspd1maRmBTfHOuu1Zu2Hyn2OIpoAsmQZQ-uT33yIJX1kTCIzZiN2xBdzUpKtV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：jenkins
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Jenkins Dashboard is exposed to external users.

## PoC

```yaml
id: unauthenticated-jenkins

info:
  name: Jenkins Dashboard - Unauthenticated Access
  author: dhiyaneshDK
  severity: high
  description: Jenkins Dashboard is exposed to external users.
  metadata:
    max-request: 2
  tags: jenkins,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/jenkins/"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        words:
          - Dashboard [Jenkins]
          - Dashboard - Jenkins
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100e64a2a17dba56cc34880fa5cc27d4b79c95ca290a381b793e09cbc41ff159161022008df8a52719d22b7d8fe18428e7c9586ca0918901b620d6b0b3da72596de0fd7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauthenticated-jenkins-jenkins-dashboard-unauthenticated-access.yaml`](../../pocs/2025/2025_unauthenticated-jenkins-jenkins-dashboard-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/jenkins/unauthenticated-jenkins.yaml
- https://blog.cyberadvisors.com/technical-blog/blog/unauthenticated-jenkins-edition
- https://beaglesecurity.com/blog/vulnerability/unauthenticated-jenkin-dashboard.html
- https://www.cloudsek.com/blog/how-an-exposed-jenkins-instance-led-to-a-full-scale-infrastructure-compromise
- https://www.acunetix.com/vulnerabilities/web/jenkins-dashboard/
- https://hackerone.com/reports/2178941
- https://www.crowdstrike.com/en-us/blog/your-jenkins-belongs-to-us-now-abusing-continuous-integration-systems/
- https://www.th3r3p0.com/vulns/jenkins/jenkinsVuln.html
- https://github.com/daffainfo/AllAboutBugBounty/blob/master/Technologies/Jenkins.md
- https://hackviser.com/tactics/pentesting/services/jenkins
- https://www.jenkins.io/doc/book/security/access-control/disable/
