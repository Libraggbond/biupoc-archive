---
title: funadmin任意文件读取
cve: ''
severity: 高危
type: 本地文件包含
vendor: ''
product: FunAdmin
published: '2023-09-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ByE9wEfQNJ9BTigUzCJ-z0DtVDN-Drm7fjxqMq3QNFAuoI_pEjV5Fp3geYNHLfKAWaLC
references:
- https://www.ddpoc.com/DVB-2023-5183.html
---

# funadmin任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ByE9wEfQNJ9BTigUzCJ-z0DtVDN-Drm7fjxqMq3QNFAuoI_pEjV5Fp3geYNHLfKAWaLC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：本地文件包含
- **影响产品**：FunAdmin
- **收录日期**：2023-09-27
- **PoC 状态**：Not yet public

## 描述

FunAdmin 基于thinkphp8.X+Layui2.8.*+requirejs开发权限(RBAC)管理框架，框架中集成了权限管理、模块管理、插件管理、后台支持多主题切换、配置管理、会员管理等常用功能模块，以方便开发者快速构建自己的应用。框架专注于为中小企业提供最佳的行业基础后台框架解决方案，执行效率、扩展性、稳定性值得信赖，操作体验流畅，使用非常优化，欢迎大家使用及进行二次开发

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5183.html
