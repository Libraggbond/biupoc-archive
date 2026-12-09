---
title: Alfresco Content Services /alfresco/service/api/login 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: ''
product: Alfresco Content Services
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/D4vvqf1Dg4AO-dfps1qRz2TU62bYH-1J1y7PGwAqL_mUxjKSWN9rKyTFxI1tbXehA8SNN3zjzhDrqd6VzTFARyfnEW2KSNKEVymu_plLVafUqMhzA-_9Qw
references:
- https://s4e.io/tools/alfresco-default-admin-credentials-8340
- https://connect.hyland.com/t5/alfresco-forum/cannot-login-anymore-on-alfresco/m-p/105552/highlight/true
- https://connect.hyland.com/t5/alfresco-archive/unable-to-login-as-default-admin-password/td-p/260141
- https://docs.alfresco.com/content-services/7.4/admin/securing-install/
- https://docs.alfresco.com/content-services/5.2/admin/security/
---

# Alfresco Content Services /alfresco/service/api/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/D4vvqf1Dg4AO-dfps1qRz2TU62bYH-1J1y7PGwAqL_mUxjKSWN9rKyTFxI1tbXehA8SNN3zjzhDrqd6VzTFARyfnEW2KSNKEVymu_plLVafUqMhzA-_9Qw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：Alfresco Content Services
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

Alfresco Content Services 是一款企业级内容管理与协作平台。该平台在安装后默认使用“admin:admin”作为管理员账户的凭据，且部分用户未在部署后及时修改。攻击者可以利用此默认凭据直接登录系统，获取对内容、用户及整个仓库配置的完全管理权限。该漏洞利用门槛极低、危害极大，攻击者可轻易接管核心内容管理系统，建议企业立即对所有Alfresco实例进行默认口令排查与修复。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://s4e.io/tools/alfresco-default-admin-credentials-8340
- https://connect.hyland.com/t5/alfresco-forum/cannot-login-anymore-on-alfresco/m-p/105552/highlight/true
- https://connect.hyland.com/t5/alfresco-archive/unable-to-login-as-default-admin-password/td-p/260141
- https://docs.alfresco.com/content-services/7.4/admin/securing-install/
- https://docs.alfresco.com/content-services/5.2/admin/security/
