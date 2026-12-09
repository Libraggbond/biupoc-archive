---
title: 'jira-service-desk-signup: Jira Service Desk Signup'
cve: ''
severity: 中危
type: ''
vendor: atlassian
product: jira service desk signup
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/unauthorized/jira-service-desk-signup.yaml
biupoc_url: https://poc.biu.life/ti/m8Vrx5Q0fiI9fjIGtZv3TMX-e75XYe1ftG9KH7R8yVw3iKjps9rBgg14EjfvzXb0k67eUIiaBXgr0Usq4ZMHJw
references:
- https://www.atlassian.com/software/jira/service-management/features/service-desk
- https://www.atlassian.com/try/cloud/signup?bundle=service-collection&edition=premium
- https://support.atlassian.com/jira-service-management-cloud/docs/sign-up-for-a-jira-service-management-site/
- https://www.atlassian.com/software/jira/service-desk/try
- https://id.atlassian.com/signup
- https://jira.atlassian.com/browse/JSDCLOUD-1605
- https://www.atlassian.com/software/jira/free
- https://confluence.atlassian.com/spaces/SECURITY/pages/1402421185/Enabling+public+signup+and+CAPTCHA+in+Jira+Service+Management
- https://github.com/ping-0day/templates/blob/main/jira-service-desk-signup.yaml
- https://bugology.intigriti.io/misconfig-mapper-docs/services/atlassian-jira/atlassian-jira-service-desk-open-signups
---

# jira-service-desk-signup: Jira Service Desk Signup

> 数据来源：[BiuPoC](https://poc.biu.life/ti/m8Vrx5Q0fiI9fjIGtZv3TMX-e75XYe1ftG9KH7R8yVw3iKjps9rBgg14EjfvzXb0k67eUIiaBXgr0Usq4ZMHJw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：jira service desk signup
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Jira Service Desk Signup

## PoC

```yaml
id: jira-service-desk-signup

info:
  name: Jira Service Desk Signup
  author: TechbrunchFR
  severity: medium
  verified: false
  description: |-
    Jira Service Desk Signup
  tags: jira,servicedesk,signup,unauth
  created: 2023/07/07

rules:
  r0:
    request:
      method: POST
      path: /servicedesk/customer/user/signup
      headers:
        Content-Type: application/json
      body: '{"email":"invalid","signUpContext":{},"secondaryEmail":"","usingNewUi":true}'
    expression: response.status == 400 && response.body.bcontains(b'signup.validation.errors')
expression: r0()
```

独立文件：[`pocs/2025/2025_jira-service-desk-signup-jira-service-desk-signup.yaml`](../../pocs/2025/2025_jira-service-desk-signup-jira-service-desk-signup.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/unauthorized/jira-service-desk-signup.yaml
- https://www.atlassian.com/software/jira/service-management/features/service-desk
- https://www.atlassian.com/try/cloud/signup?bundle=service-collection&edition=premium
- https://support.atlassian.com/jira-service-management-cloud/docs/sign-up-for-a-jira-service-management-site/
- https://www.atlassian.com/software/jira/service-desk/try
- https://id.atlassian.com/signup
- https://jira.atlassian.com/browse/JSDCLOUD-1605
- https://www.atlassian.com/software/jira/free
- https://confluence.atlassian.com/spaces/SECURITY/pages/1402421185/Enabling+public+signup+and+CAPTCHA+in+Jira+Service+Management
- https://github.com/ping-0day/templates/blob/main/jira-service-desk-signup.yaml
- https://bugology.intigriti.io/misconfig-mapper-docs/services/atlassian-jira/atlassian-jira-service-desk-open-signups
