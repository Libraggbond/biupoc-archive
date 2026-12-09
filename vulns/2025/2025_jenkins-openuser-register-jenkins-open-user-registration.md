---
title: 'jenkins-openuser-register: Jenkins Open User registration'
cve: ''
severity: 中危
type: ''
vendor: jenkins
product: jenkins-openuser-register
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jenkins/jenkins-openuser-register.yaml
biupoc_url: https://poc.biu.life/ti/p0062SQii6UsrhokRTd7VqbtxUPfR3Tiq_ySkVeUvYphvTWBdyQASLdB1OOENm3P2MqiyMqaaMqDlqzRlCPMSxt88vjSYw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jenkins/jenkins-openuser-register.yaml
- https://www.acunetix.com/vulnerabilities/web/jenkins-open-user-registration/
- https://plugins.jenkins.io/
- https://www.jenkins.io/doc/book/managing/users/
- https://stackoverflow.com/questions/40877243/how-to-create-a-user-in-jenkins
- https://www.youtube.com/watch?v=7QphRgdVKsM
- https://medium.com/@dextor928/enabled-sign-up-on-jenkins-leading-to-groovy-script-remote-code-execution-vulnerability-6d345f5dba0d
- https://github.com/projectdiscovery/nuclei-templates
- https://www.jenkins.io/doc/book/security/access-control/permissions/
---

# jenkins-openuser-register: Jenkins Open User registration

> 数据来源：[BiuPoC](https://poc.biu.life/ti/p0062SQii6UsrhokRTd7VqbtxUPfR3Tiq_ySkVeUvYphvTWBdyQASLdB1OOENm3P2MqiyMqaaMqDlqzRlCPMSxt88vjSYw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：jenkins-openuser-register
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Jenkins allows registering a new user and accessing the dashboard.

## PoC

```yaml
id: jenkins-openuser-register

info:
  name: Jenkins Open User registration
  author: DhiyaneshDk
  severity: medium
  description: The Jenkins allows registering a new user and accessing the dashboard.
  remediation: Its recommended to turn off user registration.
  reference:
    - https://www.acunetix.com/vulnerabilities/web/jenkins-open-user-registration/
  classification:
    cpe: cpe:2.3:a:jenkins:jenkins:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: jenkins
    product: jenkins
    shodan-query: "X-Jenkins"
  tags: misconfig,jenkins,apache,tomcat,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/signup"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Create an account! [Jenkins]"
          - "Register [Jenkins]"
          - "Register - Jenkins"

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100d4796fa4f89a727de8b124cf9bdde231647e219aee0ecac55ec5402cc0cac75b02205d70567068aabbb0a670b96dc14e652555b1e4233c275c9c396de153e21691bc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jenkins-openuser-register-jenkins-open-user-registration.yaml`](../../pocs/2025/2025_jenkins-openuser-register-jenkins-open-user-registration.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jenkins/jenkins-openuser-register.yaml
- https://www.acunetix.com/vulnerabilities/web/jenkins-open-user-registration/
- https://plugins.jenkins.io/
- https://www.jenkins.io/doc/book/managing/users/
- https://stackoverflow.com/questions/40877243/how-to-create-a-user-in-jenkins
- https://www.youtube.com/watch?v=7QphRgdVKsM
- https://medium.com/@dextor928/enabled-sign-up-on-jenkins-leading-to-groovy-script-remote-code-execution-vulnerability-6d345f5dba0d
- https://github.com/projectdiscovery/nuclei-templates
- https://www.jenkins.io/doc/book/security/access-control/permissions/
