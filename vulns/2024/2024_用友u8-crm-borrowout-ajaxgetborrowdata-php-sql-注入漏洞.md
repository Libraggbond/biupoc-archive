---
title: 用友U8 CRM /borrowout/ajaxgetborrowdata.php SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8 CRM
published: '2024-11-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AKZ3QF_TTgYBsvE134cgvEZx0T1HimLn486BPS4Yr7Q9Iewju8_9g9RR3Y4sEpG28E8WxTuqfPjZ_5l-XCLZySDOpUAh6KwzKeqzsi1K4wJ9tx4
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Fajaxgetborrowdata.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyon-u8crm-borrowout-ajaxgetborrowdata-sqli.html
- https://cn-sec.com/archives/3491696.html
- https://www.yingjikeji.cn/sys-nd/707.html
- https://ddpoc.com/DVB-2024-8509.html
- https://cn-sec.com/archives/3495762.html
- https://cn-sec.com/archives/3492087.html
- https://avd.aliyun.com/detail?id=AVD-2024-1751194
---

# 用友U8 CRM /borrowout/ajaxgetborrowdata.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AKZ3QF_TTgYBsvE134cgvEZx0T1HimLn486BPS4Yr7Q9Iewju8_9g9RR3Y4sEpG28E8WxTuqfPjZ_5l-XCLZySDOpUAh6KwzKeqzsi1K4wJ9tx4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 CRM
- **收录日期**：2024-11-29
- **PoC 状态**：Not yet public

## 描述

用友U8 CRM 客户关系管理系统是一款专业的企业级CRM软件，旨在帮助企业高效管理客户关系、提升销售业绩和提供优质的客户服务。用友 U8 CRM客户关系管理系统 /borrowout/ajaxgetborrowdata.php 文件存在SQL注入漏洞，未经身份验证的攻击者通过漏洞执行任意SQL语句，攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Fajaxgetborrowdata.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyon-u8crm-borrowout-ajaxgetborrowdata-sqli.html
- https://cn-sec.com/archives/3491696.html
- https://www.yingjikeji.cn/sys-nd/707.html
- https://ddpoc.com/DVB-2024-8509.html
- https://cn-sec.com/archives/3495762.html
- https://cn-sec.com/archives/3492087.html
- https://avd.aliyun.com/detail?id=AVD-2024-1751194
