---
title: 用友U8 CRM /ajax/getufnumber.php GetDefContactByAccount SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,AI
vendor: 用友
product: 用友U8 CRM
published: '2025-04-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8H43nR6cP9YZPVgrPVCbBB3OupJhUG1-TbyyStU7TEnxm5sZqiLZsFTMX_4jsrLllRNuc5qAa_gsW_OaR3w4PuJPsxp5yikr-U68_q7DYhevExRfDExLSnPObgVVw4XGEapV
references:
- https://ddpoc.com/DVB-2025-9366.html
---

# 用友U8 CRM /ajax/getufnumber.php GetDefContactByAccount SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8H43nR6cP9YZPVgrPVCbBB3OupJhUG1-TbyyStU7TEnxm5sZqiLZsFTMX_4jsrLllRNuc5qAa_gsW_OaR3w4PuJPsxp5yikr-U68_q7DYhevExRfDExLSnPObgVVw4XGEapV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,AI
- **影响产品**：用友U8 CRM
- **收录日期**：2025-04-01
- **PoC 状态**：Not yet public

## 描述

用友U8 CRM是一款企业级客户关系管理系统，旨在帮助企业高效管理客户关系、提升销售业绩和提供优质的客户服务。该漏洞存在于用友U8 CRM系统的/ajax/getufnumber.php文件的GetDefContactByAccount方法中，未经身份验证的攻击者可以通过漏洞执行任意SQL语句。攻击者可以利用该漏洞获取数据库中的敏感信息（如管理员后台密码、用户个人信息），甚至在高权限情况下向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-9366.html
