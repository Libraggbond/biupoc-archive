---
title: Rundeck /j_security_check 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: pagerduty
product: Rundeck
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-m0w4Wu-Pv1hl8EB21TqpPssg_bV3hiB8RywQZ8SJoh8q5c_AbTdkx-KvFspeqkJ2ZVzMMDoaWM_1TvKHx8Ndd1wqyY
references:
- https://github.com/rundeck/rundeck/issues/4442
- https://groups.google.com/g/rundeck-discuss/c/R_mNhOTl-Js
- https://docs.rundeck.com/docs/administration/security/authentication.html
- https://stackoverflow.com/questions/76149481/how-to-fix-authentication-interuption-in-community-rundeck-v4-12-0
- https://docs.escape.tech/documentation/platform/vulnerabilities/rundeck_default_login/
- https://stackoverflow.com/questions/77874698/unable-to-login-to-rundeck-after-successful-website-load
- https://docs.rundeck.com/docs/administration/security/
- https://cve.imfht.com/vendor/rundeck?lang=en
- https://stackoverflow.com/questions/73462738/unable-to-login-to-rundeck-with-default-credentials
- https://github.com/rundeck/docs/issues/217
---

# Rundeck /j_security_check 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-m0w4Wu-Pv1hl8EB21TqpPssg_bV3hiB8RywQZ8SJoh8q5c_AbTdkx-KvFspeqkJ2ZVzMMDoaWM_1TvKHx8Ndd1wqyY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Rundeck
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

Rundeck是PagerDuty公司开发的开源自动化运维平台，为企业提供任务调度、工作流编排和运维自动化等核心功能。该产品支持多节点分布式执行、ACL访问控制和插件扩展，广泛应用于DevOps自动化部署、定时任务管理和基础设施运维等场景。Rundeck的 /j_security_check 接口存在默认口令漏洞，攻击者可利用预设的管理员账号和密码直接登录系统，获取系统管理权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/rundeck/rundeck/issues/4442
- https://groups.google.com/g/rundeck-discuss/c/R_mNhOTl-Js
- https://docs.rundeck.com/docs/administration/security/authentication.html
- https://stackoverflow.com/questions/76149481/how-to-fix-authentication-interuption-in-community-rundeck-v4-12-0
- https://docs.escape.tech/documentation/platform/vulnerabilities/rundeck_default_login/
- https://stackoverflow.com/questions/77874698/unable-to-login-to-rundeck-after-successful-website-load
- https://docs.rundeck.com/docs/administration/security/
- https://cve.imfht.com/vendor/rundeck?lang=en
- https://stackoverflow.com/questions/73462738/unable-to-login-to-rundeck-with-default-credentials
- https://github.com/rundeck/docs/issues/217
