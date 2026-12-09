---
title: JeecgBoot积木报表getDataSourceByPage接口存在敏感信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄漏
vendor: jeecg
product: JeecgBoot积木报表
published: '2026-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TGe1QBKdIlYRgcjKYsQGE7m5R4QQa-SKCFAEoOflevwQe1fjdd9iDhpk-1W2qf02CXkBRO8A-QuKaDch9rRoCycgCyu9uEwB8bB2v4ZyEA8G_Wtt0K0OsEx2PKi-Bi_DbqbomG_Gdg
references:
- https://github.com/jeecgboot/jimureport/issues/4482
- http://cn-sec.com/archives/tag/jeecgboot
- https://cn-sec.com/archives/tag/jeecg
- https://www.ddpoc.com/DVB-2025-8814.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.tutusec.com/author/3?orderby=sales_volume&tab=post&status=forum_post
---

# JeecgBoot积木报表getDataSourceByPage接口存在敏感信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TGe1QBKdIlYRgcjKYsQGE7m5R4QQa-SKCFAEoOflevwQe1fjdd9iDhpk-1W2qf02CXkBRO8A-QuKaDch9rRoCycgCyu9uEwB8bB2v4ZyEA8G_Wtt0K0OsEx2PKi-Bi_DbqbomG_Gdg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄漏
- **影响产品**：JeecgBoot积木报表
- **收录日期**：2026-01-09
- **PoC 状态**：Not yet public

## 描述

JeecgBoot 积木报表getDataSourceByPage接口存在信息泄露漏洞，未经身份验证的远程攻击者可利用此漏洞获取网站数据库用户密码等敏感信息，从而登录网站数据库，使网站处于极不安全的状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/jeecgboot/jimureport/issues/4482
- http://cn-sec.com/archives/tag/jeecgboot
- https://cn-sec.com/archives/tag/jeecg
- https://www.ddpoc.com/DVB-2025-8814.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.tutusec.com/author/3?orderby=sales_volume&tab=post&status=forum_post
