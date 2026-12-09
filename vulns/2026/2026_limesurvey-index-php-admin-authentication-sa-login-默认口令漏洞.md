---
title: LimeSurvey /index.php/admin/authentication/sa/login 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: limesurvey
product: LimeSurvey
published: '2026-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dGFBu6amgvpEkhjwCVqEFhR31WIsDUW8mKA9tzbPCL_GL6No7KQbs4ASGv5pWkZAcrFGgMkZSB5FVtAqrLU3TEsMp3xcQqc67ZW1x3ym6_hqk5zqY7olTvzvQZ170xDotg
references:
- https://pentest-tools.com/vulnerabilities-exploits/limesurvey-default-admin-credentials_29060
- https://forums.limesurvey.org/forum/installation-a-update-issues/97899-admin-password
- https://github.com/LimeSurvey/LimeSurvey/blob/master/application/config/config-defaults.php
- https://www.limesurvey.org/manual/Optional_settings
- https://forums.limesurvey.org/forum/installation-a-update-issues/119315-how-to-login-to-admin-with-a-unconfigured-system
- https://www.limesurvey.org/manual/Manage_users
- https://0xdf.gitlab.io/2025/09/16/htb-forgotten.html
---

# LimeSurvey /index.php/admin/authentication/sa/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dGFBu6amgvpEkhjwCVqEFhR31WIsDUW8mKA9tzbPCL_GL6No7KQbs4ASGv5pWkZAcrFGgMkZSB5FVtAqrLU3TEsMp3xcQqc67ZW1x3ym6_hqk5zqY7olTvzvQZ170xDotg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：LimeSurvey
- **收录日期**：2026-04-03
- **PoC 状态**：Not yet public

## 描述

LimeSurvey 是一款开源的在线问卷调查管理系统，由 LimeSurvey 团队开发和维护，广泛应用于学术研究、市场调研、社会调查和企业管理等领域，支持多语言、多用户协作和丰富的问卷设计功能。该系统默认使用管理员账号 admin 密码 password 进行登录认证，攻击者可直接利用默认凭据登录管理后台，获取完整的管理权限，包括创建、修改和删除问卷，查看和管理调查响应数据，管理用户账户等，严重威胁系统安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/limesurvey-default-admin-credentials_29060
- https://forums.limesurvey.org/forum/installation-a-update-issues/97899-admin-password
- https://github.com/LimeSurvey/LimeSurvey/blob/master/application/config/config-defaults.php
- https://www.limesurvey.org/manual/Optional_settings
- https://forums.limesurvey.org/forum/installation-a-update-issues/119315-how-to-login-to-admin-with-a-unconfigured-system
- https://www.limesurvey.org/manual/Manage_users
- https://0xdf.gitlab.io/2025/09/16/htb-forgotten.html
