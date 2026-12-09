---
title: PublicCMS sysUserTokenList 权限绕过漏洞
cve: ''
severity: 严重
type: 权限绕过,代码执行
vendor: ''
product: PublicCMS
published: '2026-05-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8SGZrxNoKT9dscE6aYFOtn3JWZ6yjYAH2losyu1_XFnFShvo4N7GAlKbPRpAUgAGEiQCQQzQWf1Hbf_rLa4yLlHhGG3Tw4A7
references:
- https://www.publiccms.com/upload/PublicCMS%20Directive%20and%20Method%20Manual.html
- https://www.publiccms.com/upload/api/com/publiccms/common/base/class-use/AbstractTemplateDirective.html
- https://github.com/sanluan/PublicCMS
- https://github.com/sanluan/PublicCMS/issues/101
- https://github.com/advisories/GHSA-jc5v-5hw6-43xg
- https://www.publiccms.com/upload/api/com/publiccms/entities/sys/SysUserToken.html
- https://github.com/sanluan/PublicCMS/issues
---

# PublicCMS sysUserTokenList 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8SGZrxNoKT9dscE6aYFOtn3JWZ6yjYAH2losyu1_XFnFShvo4N7GAlKbPRpAUgAGEiQCQQzQWf1Hbf_rLa4yLlHhGG3Tw4A7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：权限绕过,代码执行
- **影响产品**：PublicCMS
- **收录日期**：2026-05-09
- **PoC 状态**：Not yet public

## 描述

PublicCMS是由北京公司推出的一款开源Java内容管理系统，采用Spring MVC+Hibernate+Freemarker技术架构，提供内容管理、模板管理、用户管理、权限管理等核心功能，广泛应用于政府、企业、媒体等机构的网站建设。该系统在用户注册后获取的凭证存在权限校验缺陷，普通用户可以通过注册接口获取的身份凭证访问系统级用户令牌列表接口，获取其他用户的登录令牌信息，造成权限绕过风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.publiccms.com/upload/PublicCMS%20Directive%20and%20Method%20Manual.html
- https://www.publiccms.com/upload/api/com/publiccms/common/base/class-use/AbstractTemplateDirective.html
- https://github.com/sanluan/PublicCMS
- https://github.com/sanluan/PublicCMS/issues/101
- https://github.com/advisories/GHSA-jc5v-5hw6-43xg
- https://www.publiccms.com/upload/api/com/publiccms/entities/sys/SysUserToken.html
- https://github.com/sanluan/PublicCMS/issues
