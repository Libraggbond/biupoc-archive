---
title: Orangehrm SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: OrangeHRM
published: '2021-01-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Sn0N9tcNbpSu9atGhcX6lT8tetah-fbrPYymKj5_BxQAHA2Kt5BY_AT-Ix1VIUNwhtw
references: []
---

# Orangehrm SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Sn0N9tcNbpSu9atGhcX6lT8tetah-fbrPYymKj5_BxQAHA2Kt5BY_AT-Ix1VIUNwhtw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：OrangeHRM
- **收录日期**：2021-01-06
- **PoC 状态**：Not yet public

## 描述

Orangehrm是美国Orangehrm公司的一套人力资源管理系统（HRM）。该系统支持人事信息管理、休假管理、考勤管理和招聘管理等功能。 OrangeHRM 版本 4.6 存在SQL注入漏洞，该漏洞允许远程身份验证的攻击者通过orangehrmBuzzPlugin/lib/dao/BuzzDao.php loadMorePostsForm[profileUserId]参数执行任意SQL命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
