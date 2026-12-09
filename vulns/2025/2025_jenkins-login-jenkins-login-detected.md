---
title: 'jenkins-login: Jenkins Login Detected'
cve: ''
severity: 低危
type: ''
vendor: jenkins
product: jenkins login
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/jenkins-login.yaml
biupoc_url: https://poc.biu.life/ti/W0ja7dQnH46gPC5VskR8iNrWp3xl7zSBPgs9V_2qTUN2hCpJwlSk2sG5naoRHaaS8zzBOXQE
references:
- https://www.scribd.com/document/750003702/nykaa
- https://community.jenkins.io/t/login-issue-in-jenkins/8075
- https://stackoverflow.com/questions/24312010/jenkins-security-unable-to-login
- https://www.jenkins.io/doc/book/system-administration/admin-password-reset-instructions/
- https://github.com/jenkins-infra/jenkins.io/issues/4490
- https://defion.security/en/research-labs/jenkins-authentication-bypass/
- https://www.edureka.co/community/8435/unable-to-login-to-jenkins-even-if-i-enter-valid-credentials
- https://serverfault.com/questions/789420/jenkins-login-using-github-authentication-failed-being-administrator
---

# jenkins-login: Jenkins Login Detected

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W0ja7dQnH46gPC5VskR8iNrWp3xl7zSBPgs9V_2qTUN2hCpJwlSk2sG5naoRHaaS8zzBOXQE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：jenkins login
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Jenkins is an open source automation server.

## PoC

```yaml
id: jenkins-login

info:
  name: Jenkins Login Detected
  author: pdteam
  severity: info
  verified: true
  description: |-
    Jenkins is an open source automation server.
  reference:
    - https://www.jenkins.io/doc/book/security/
  tags: jenkins,login,panel,default,admin,credentials
  created: 2023/06/17

rules:
  r0:
    request:
      method: GET
      path: /login
    expression: |
      response.status == 200 && 
      (response.body.ibcontains(b'Sign in [Jenkins]') ||
      response.body.ibcontains(b'<title>登录 [Jenkins]</title>'))
expression: r0()
```

独立文件：[`pocs/2025/2025_jenkins-login-jenkins-login-detected.yaml`](../../pocs/2025/2025_jenkins-login-jenkins-login-detected.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/jenkins-login.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://community.jenkins.io/t/login-issue-in-jenkins/8075
- https://stackoverflow.com/questions/24312010/jenkins-security-unable-to-login
- https://www.jenkins.io/doc/book/system-administration/admin-password-reset-instructions/
- https://github.com/jenkins-infra/jenkins.io/issues/4490
- https://defion.security/en/research-labs/jenkins-authentication-bypass/
- https://www.edureka.co/community/8435/unable-to-login-to-jenkins-even-if-i-enter-valid-credentials
- https://serverfault.com/questions/789420/jenkins-login-using-github-authentication-failed-being-administrator
