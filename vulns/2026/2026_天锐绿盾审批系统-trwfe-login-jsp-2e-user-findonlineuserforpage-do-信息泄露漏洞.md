---
title: 天锐绿盾审批系统 /trwfe/login.jsp/.%2e/user/findOnlineUserForPage.do 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: 天锐绿盾
product: 天锐绿盾
published: '2026-03-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Cxc815PAusq-rUQX2DaxAHm2Mo35HUTwbZy6-XY3BAr6sa4jgEAL68BULaOwAeExTwFMtTTAb6-Qvtz437NrlP2NCEGybFcUXeTsbd053FWh2oovWUZxBtRI1GwScqQ-jlvBWeXduWoqEvfnbXk6VvXn9KWbw2DNuhk
references:
- https://mrxn.net/jswz/trwfe-data-leak.html
- https://www.gm7.org/archives/30547
- https://cn-sec.com/archives/5083500.html
- https://security.zone.ci/secarticles/wx/486257.html
- https://avd.aliyun.com/detail?id=AVD-2024-1731013
---

# 天锐绿盾审批系统 /trwfe/login.jsp/.%2e/user/findOnlineUserForPage.do 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Cxc815PAusq-rUQX2DaxAHm2Mo35HUTwbZy6-XY3BAr6sa4jgEAL68BULaOwAeExTwFMtTTAb6-Qvtz437NrlP2NCEGybFcUXeTsbd053FWh2oovWUZxBtRI1GwScqQ-jlvBWeXduWoqEvfnbXk6VvXn9KWbw2DNuhk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：天锐绿盾
- **收录日期**：2026-03-27
- **PoC 状态**：Not yet public

## 描述

天锐绿盾审批系统的&nbsp;/trwfe/login.jsp/.%2e/user/findOnlineUserForPage.do&nbsp;接口存在严重的信息泄露漏洞。攻击者可通过路径遍历方式（/.%2e/）绕过权限验证，未授权访问在线用户查询接口。根据响应内容，该接口未进行任何身份校验，直接返回了当前系统全部在线用户的详细信息，包括用户唯一标识、登录IP地址、登录时间、最后访问时间以及完整的用户个人信息（姓名、邮箱等）。返回数据总量达数百条，涵盖了系统中所有活跃用户的敏感信息，导致用户行为轨迹和身份信息完全暴露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/trwfe-data-leak.html
- https://www.gm7.org/archives/30547
- https://cn-sec.com/archives/5083500.html
- https://security.zone.ci/secarticles/wx/486257.html
- https://avd.aliyun.com/detail?id=AVD-2024-1731013
