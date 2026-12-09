---
title: Redmine /login 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: redmine
product: Redmine
published: '2026-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MELHCpIAgrw8HTJihEOpxv9JDU9H3wcvhx6Ro3kkabG3RIXh8-EKXFHn6vkg3e_qyVsK2T1_qh0lmV6Q
references:
- https://pentest-tools.com/vulnerabilities-exploits/redmine-default-admin-credentials_29074
- https://www.simplified.guide/redmine/default-password
- https://www.redmine.org/projects/redmine/wiki/RedmineInstall
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/redmine-default-login.yaml
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2014-049873
- https://www.ddpoc.com/DVB-2021-516.html
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2016-0168046
- https://www.cnblogs.com/chinasoft/p/16258607.html
- https://www.redmineup.com/pages/help/redmine/first-login-to-redmine
- https://attie.co.uk/wiki/redmine/setup/
---

# Redmine /login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MELHCpIAgrw8HTJihEOpxv9JDU9H3wcvhx6Ro3kkabG3RIXh8-EKXFHn6vkg3e_qyVsK2T1_qh0lmV6Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Redmine
- **收录日期**：2026-04-03
- **PoC 状态**：Not yet public

## 描述

Redmine是一款开源的项目管理和问题跟踪系统，由Jean-Philippe Lang开发，基于Ruby on Rails框架构建。该系统支持多项目管理、问题跟踪、甘特图、日历、Wiki、论坛、文档管理等功能，提供灵活的角色权限管理和自定义工作流配置，广泛应用于软件开发团队的项目管理和协作场景，支持多种数据库（MySQL、PostgreSQL、SQLite）和多种操作系统部署。Redmine默认管理员账户（admin:admin）未修改时，攻击者可直接使用默认凭据登录系统，获取管理员权限，控制所有项目和用户数据，篡改系统配置，造成严重安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/redmine-default-admin-credentials_29074
- https://www.simplified.guide/redmine/default-password
- https://www.redmine.org/projects/redmine/wiki/RedmineInstall
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/redmine-default-login.yaml
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2014-049873
- https://www.ddpoc.com/DVB-2021-516.html
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2016-0168046
- https://www.cnblogs.com/chinasoft/p/16258607.html
- https://www.redmineup.com/pages/help/redmine/first-login-to-redmine
- https://attie.co.uk/wiki/redmine/setup/
