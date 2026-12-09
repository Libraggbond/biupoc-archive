---
title: 天地伟业Easy7综合管理平台druid未授权访问
cve: ''
severity: 中危
type: 认证绕过/未认证
vendor: apache
product: 天地伟业Easy7
published: '2025-09-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4l9_7aY_1tawitsghKSRMB2sBpU6nI9o7mTmHZg3AS3M3jXkNiYaEqjRJcxvUz2Wn67nbg8KosnkLiY9mYZL6Slgzfuz6EtXCC8COh-eQ9ojEg
references:
- https://mrxn.net/jswz/JeeWMS-druid-unauth-accept.html
- https://zhuanlan.zhihu.com/p/673523895
- https://www.cnblogs.com/macter/p/16182880.html
- https://szczecin.github.io/2023/10/06/Druid-Session/
- https://blog.csdn.net/hawinlolo/article/details/125481204
- https://blog.csdn.net/qq_50854662/article/details/130677150
- https://cn-sec.com/archives/2852105.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-39060
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://mrxn.net/tag/%E6%9C%AA%E6%8E%88%E6%9D%83
---

# 天地伟业Easy7综合管理平台druid未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4l9_7aY_1tawitsghKSRMB2sBpU6nI9o7mTmHZg3AS3M3jXkNiYaEqjRJcxvUz2Wn67nbg8KosnkLiY9mYZL6Slgzfuz6EtXCC8COh-eQ9ojEg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：天地伟业Easy7
- **收录日期**：2025-09-23
- **PoC 状态**：Not yet public

## 描述

天地伟业的Easy7综合管理平台存在Druid监控组件的未授权访问漏洞，该漏洞允许攻击者在没有身份验证的情况下访问Druid的监控接口。这可能导致敏感信息泄露，包括系统性能数据、数据库查询信息等，进而增加被恶意利用的风险。为了保障平台的安全性，建议及时修补该漏洞，完善访问控制措施，并定期进行安全审计，以保护用户数据和系统的完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/JeeWMS-druid-unauth-accept.html
- https://zhuanlan.zhihu.com/p/673523895
- https://www.cnblogs.com/macter/p/16182880.html
- https://szczecin.github.io/2023/10/06/Druid-Session/
- https://blog.csdn.net/hawinlolo/article/details/125481204
- https://blog.csdn.net/qq_50854662/article/details/130677150
- https://cn-sec.com/archives/2852105.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-39060
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://mrxn.net/tag/%E6%9C%AA%E6%8E%88%E6%9D%83
