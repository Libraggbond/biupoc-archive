---
title: 九块九付费进群系统 /group/index/wxselect SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 九块九付费进群系统
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ATAIlKGz37yS4DGRO8EPRJLHOSDjWEXUZgFJkNIBRUNE-NiXDwESfNn_C1yX8Vfs0qON0OlhPSTld1y-Pt-4CvWvoq_otHBd1n1Ou7OLl76a2FzKKtlkHpNcW2Zw
references: []
---

# 九块九付费进群系统 /group/index/wxselect SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ATAIlKGz37yS4DGRO8EPRJLHOSDjWEXUZgFJkNIBRUNE-NiXDwESfNn_C1yX8Vfs0qON0OlhPSTld1y-Pt-4CvWvoq_otHBd1n1Ou7OLl76a2FzKKtlkHpNcW2Zw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：九块九付费进群系统
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

九块九付费进群系统是一种新的社群管理方式，用户通过支付9.9元人民币即可加入特定的微信群，享受群内提供的服务或资源。这种模式通常用于知识分享、资源下载、专业交流等社群，通过设置门槛来筛选成员，提高群组的专业性和互动质量。九块九付费进群系统 wxselect 接口存在 SQL注入漏洞Q，未经身份验证的远程攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息(例如，管理员后台密码、站点的用户个人信息)之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
