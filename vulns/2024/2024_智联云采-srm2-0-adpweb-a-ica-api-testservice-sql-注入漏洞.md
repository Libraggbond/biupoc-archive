---
title: 智联云采 SRM2.0 /adpweb/a/ica/api/testService SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 智联云采
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wjpVBHw4Q_v_wfLLjWiQINE7YrcEhISg8hqYcznk6ecLDUzs-HD2u9UrlyWWHQJbnVn_WS-xtUPC01wxjy2Mkabv49p7CBfRIQKkKZa7c1V0RgL4wkXUCLI7Wxgj
references: []
---

# 智联云采 SRM2.0 /adpweb/a/ica/api/testService SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wjpVBHw4Q_v_wfLLjWiQINE7YrcEhISg8hqYcznk6ecLDUzs-HD2u9UrlyWWHQJbnVn_WS-xtUPC01wxjy2Mkabv49p7CBfRIQKkKZa7c1V0RgL4wkXUCLI7Wxgj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：智联云采
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

智联云采 SRM2.0是一款针对企业供应链采购管理难题及数字化转型需求，智联云采依托人工智能、物联网、大数据、云等前沿技术，沉淀产品系统化方案，帮助企业实现战略寻源更具预测性，供应商管理更具前瞻性，采购执行更具自动性，进而让企业采购高效执行，缩短供应周期及提高周转频次；维护良好的供应关系获取更高性价比的货源，构建利益共同体。&nbsp;&nbsp;攻击者未经授权可以访问数据库中的数据，盗取用户的隐私以及个人信息，造成用户的信息泄露。可以对数据库的数据进行增加或删除操作，例如私自添加或删除管理员账号。如果网站目录存在写入权限，可以写入网页木马。攻击者进而可以对网页进行篡改，发布一些违法信息等。 经过提权等步骤，服务器最高权限被攻击者获取。攻击者可以远程控制服务器，安装后门，得以修改或控制操作系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
